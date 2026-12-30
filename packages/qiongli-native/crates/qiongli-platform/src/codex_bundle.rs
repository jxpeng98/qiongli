use std::collections::{BTreeMap, BTreeSet};
use std::fmt::{self, Debug, Display, Formatter};
#[cfg(unix)]
use std::fs::OpenOptions;
use std::fs::{self, File, Metadata};
use std::io::{self, Read, Write};
use std::path::{Component, Path, PathBuf};
use std::sync::atomic::{AtomicU64, Ordering};

use qiongli_content::{
    LoadedResourcePack, LogicalMode, MaterializationAuthorization, MaterializationTarget,
    ProfileId, WorkflowOverrides, approve_materialization_target,
};
use same_file::Handle;
use semver::Version;
use serde::{Deserialize, Serialize};
use serde_json::Value;
use sha2::{Digest, Sha256};

use crate::{
    Architecture, ArtifactIdentityV1, CapabilityProfile, GrantMode, InstallerKind,
    IntegrationScope, OperatingSystem, ProductId, VerifiedLaunchGrant,
};

// Antigravity reuses the receipt-bound transaction and projection owner. Signed
// Codex packages retain their existing layout, receipts and grant scope.
pub(crate) mod antigravity;
pub(crate) mod pi;

pub const CODEX_PLUGIN_BUNDLE_RECEIPT_SCHEMA_VERSION: u32 = 4;
pub const CODEX_PLUGIN_BUNDLE_RECEIPT_FILE: &str = ".qiongli-codex-plugin-bundle.json";

const SOURCE_PLUGIN_NAME: &str = "qiongli";
const LEGACY_PLUGIN_NAME: &str = "qiongli-next";
const PLUGIN_MANIFEST_PATH: &str = ".codex-plugin/plugin.json";
const OTHER_PLUGIN_MANIFEST_PATH: &str = ".claude-plugin/plugin.json";
const MCP_MANIFEST_PATH: &str = ".mcp.json";
const LOCAL_MARKETPLACE_PATH: &str = ".agents/plugins/marketplace.json";
const CONFIG_HOME_ENV: &str = "QIONGLI_CONFIG_HOME";
const SKILL_ROOT: &str = "skills/qiongli-workflow";
const SKILL_MANIFEST_PATH: &str = "skills/qiongli-workflow/SKILL.md";
const MAX_RECEIPT_BYTES: u64 = 4 * 1024 * 1024;
const MAX_MANIFEST_BYTES: u64 = 256 * 1024;
const MAX_BINARY_BYTES: u64 = 128 * 1024 * 1024;
const MAX_ENTRY_BYTES: u64 = 128 * 1024 * 1024;
const MAX_TOTAL_BYTES: u64 = 256 * 1024 * 1024;
const MAX_ENTRIES: usize = 4_096;
const MAX_PATH_DEPTH: usize = 40;
const CONTENT_ROOT_DOMAIN: &[u8] = b"qiongli-codex-plugin-bundle-content-root-v1\0";
static NEXT_TRANSACTION_ID: AtomicU64 = AtomicU64::new(0);

#[derive(Clone, Copy, Eq, PartialEq)]
enum LocalBundleHost {
    Codex,
    Antigravity,
    Pi,
}

#[derive(Clone)]
pub struct CodexPluginBundleTarget {
    inner: MaterializationTarget,
    host: LocalBundleHost,
}

impl CodexPluginBundleTarget {
    #[must_use]
    pub fn path(&self) -> &Path {
        self.inner.path()
    }

    #[must_use]
    pub fn authorization(&self) -> MaterializationAuthorization {
        self.inner.authorization()
    }
}

impl Debug for CodexPluginBundleTarget {
    fn fmt(&self, formatter: &mut Formatter<'_>) -> fmt::Result {
        formatter
            .debug_struct("CodexPluginBundleTarget")
            .field("path", &"<approved-codex-plugin-bundle>")
            .field("authorization", &self.authorization())
            .finish()
    }
}

#[derive(Clone, Copy, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(rename_all = "kebab-case")]
pub enum CodexPluginBundleKind {
    NativeMarketplaceLite,
    NativeHostFullMcp,
    UserLocalHostFullMcp,
    UserLocalAntigravityFullMcp,
    UserLocalPiFullMcp,
}

impl CodexPluginBundleKind {
    fn is_local(self) -> bool {
        matches!(
            self,
            Self::UserLocalHostFullMcp
                | Self::UserLocalAntigravityFullMcp
                | Self::UserLocalPiFullMcp
        )
    }

    fn receipt_file(self) -> &'static str {
        match self {
            Self::UserLocalAntigravityFullMcp => antigravity::RECEIPT_FILE,
            Self::UserLocalPiFullMcp => pi::RECEIPT_FILE,
            _ => CODEX_PLUGIN_BUNDLE_RECEIPT_FILE,
        }
    }

    fn manifest_path(self) -> &'static str {
        match self {
            Self::UserLocalAntigravityFullMcp => "plugin.json",
            Self::UserLocalPiFullMcp => "package.json",
            _ => PLUGIN_MANIFEST_PATH,
        }
    }

    fn mcp_path(self) -> &'static str {
        match self {
            Self::UserLocalAntigravityFullMcp => "mcp_config.json",
            Self::UserLocalPiFullMcp => pi::EXTENSION_PATH,
            _ => MCP_MANIFEST_PATH,
        }
    }
}

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
pub struct CodexPluginBundleEntryV1 {
    pub path: String,
    pub mode: LogicalMode,
    pub size_bytes: u64,
    pub sha256: String,
}

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
pub struct CodexPluginBundleReceiptV1 {
    pub schema_version: u32,
    pub package_kind: CodexPluginBundleKind,
    pub artifact: ArtifactIdentityV1,
    pub signed_grant_payload_sha256: String,
    pub pack_id: String,
    pub content_version: String,
    pub source_commit: String,
    pub profile: ProfileId,
    pub mcp_profile: ProfileId,
    pub resource_pack_sha256: String,
    pub resource_content_root_sha256: String,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub workflow_variant_sha256: Option<String>,
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub context_hooks: bool,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub skill_language: Option<String>,
    pub package_content_root_sha256: String,
    pub binary_path: String,
    pub binary_sha256: String,
    pub manifest_sha256: String,
    pub mcp_sha256: String,
    pub entries: Vec<CodexPluginBundleEntryV1>,
}

impl CodexPluginBundleReceiptV1 {
    #[must_use]
    pub fn plugin_name(&self) -> &'static str {
        if self.schema_version < 4 || self.package_kind == CodexPluginBundleKind::NativeHostFullMcp
        {
            LEGACY_PLUGIN_NAME
        } else {
            self.artifact.channel.plugin_name()
        }
    }
}

#[derive(Clone, Debug, Eq, PartialEq)]
pub struct VerifiedCodexPluginBundle {
    receipt: CodexPluginBundleReceiptV1,
    receipt_sha256: String,
}

impl VerifiedCodexPluginBundle {
    #[must_use]
    pub const fn receipt(&self) -> &CodexPluginBundleReceiptV1 {
        &self.receipt
    }

    #[must_use]
    pub fn receipt_sha256(&self) -> &str {
        &self.receipt_sha256
    }
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum CodexPluginBundleError {
    UnsupportedPlatform,
    InvalidTarget,
    UnsafeTarget,
    TargetExists,
    TargetBusy,
    SourceBinaryInvalid,
    SourceBinaryTooLarge,
    BinaryDigestMismatch,
    GrantMismatch,
    ResourcePackMismatch,
    ManifestInvalid,
    ProjectionInvalid,
    ReceiptMissing,
    ReceiptInvalid,
    BundleDrift,
    PersistenceFailed(io::ErrorKind),
    CommitFailed(io::ErrorKind),
    CommittedPersistenceFailed(io::ErrorKind),
    CommittedVerificationFailed,
}

impl CodexPluginBundleError {
    #[must_use]
    pub const fn reason_code(self) -> &'static str {
        match self {
            Self::UnsupportedPlatform => "codex-plugin-bundle-platform-unsupported",
            Self::InvalidTarget => "codex-plugin-bundle-target-invalid",
            Self::UnsafeTarget => "codex-plugin-bundle-target-unsafe",
            Self::TargetExists => "codex-plugin-bundle-target-exists",
            Self::TargetBusy => "codex-plugin-bundle-target-busy",
            Self::SourceBinaryInvalid => "codex-plugin-bundle-binary-invalid",
            Self::SourceBinaryTooLarge => "codex-plugin-bundle-binary-too-large",
            Self::BinaryDigestMismatch => "codex-plugin-bundle-binary-digest-mismatch",
            Self::GrantMismatch => "codex-plugin-bundle-grant-mismatch",
            Self::ResourcePackMismatch => "codex-plugin-bundle-pack-mismatch",
            Self::ManifestInvalid => "codex-plugin-bundle-manifest-invalid",
            Self::ProjectionInvalid => "codex-plugin-bundle-projection-invalid",
            Self::ReceiptMissing => "codex-plugin-bundle-receipt-missing",
            Self::ReceiptInvalid => "codex-plugin-bundle-receipt-invalid",
            Self::BundleDrift => "codex-plugin-bundle-drift",
            Self::PersistenceFailed(_) => "codex-plugin-bundle-persistence-failed",
            Self::CommitFailed(_) => "codex-plugin-bundle-commit-failed",
            Self::CommittedPersistenceFailed(_) => {
                "codex-plugin-bundle-committed-persistence-failed"
            }
            Self::CommittedVerificationFailed => {
                "codex-plugin-bundle-committed-verification-failed"
            }
        }
    }
}

impl Display for CodexPluginBundleError {
    fn fmt(&self, formatter: &mut Formatter<'_>) -> fmt::Result {
        formatter.write_str(self.reason_code())?;
        match self {
            Self::PersistenceFailed(kind)
            | Self::CommitFailed(kind)
            | Self::CommittedPersistenceFailed(kind) => {
                write!(formatter, " ({kind:?})")
            }
            _ => Ok(()),
        }
    }
}

impl std::error::Error for CodexPluginBundleError {}

#[derive(Clone)]
struct BundleFile {
    mode: LogicalMode,
    bytes: Vec<u8>,
}

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
struct CodexMcpManifest {
    #[serde(rename = "mcpServers")]
    mcp_servers: BTreeMap<String, CodexMcpServer>,
}

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
struct CodexMcpServer {
    command: String,
    args: Vec<String>,
    cwd: String,
    env_vars: Vec<String>,
    startup_timeout_sec: u64,
    tool_timeout_sec: u64,
}

/// Approves a caller-selected output at a trusted CLI, UI, installer, release, or test boundary.
///
/// Model-generated and MCP-provided paths must not be passed to this function.
pub fn approve_codex_plugin_bundle_target(
    path: impl AsRef<Path>,
) -> Result<CodexPluginBundleTarget, CodexPluginBundleError> {
    let path = path.as_ref();
    let inner =
        approve_materialization_target(path).map_err(|_| CodexPluginBundleError::UnsafeTarget)?;
    validate_target_parent_security(inner.path())?;
    Ok(CodexPluginBundleTarget {
        inner,
        host: LocalBundleHost::Codex,
    })
}

pub fn compose_codex_plugin_bundle(
    pack: &LoadedResourcePack<'_>,
    grant: &VerifiedLaunchGrant,
    source_binary: impl AsRef<Path>,
    target: &CodexPluginBundleTarget,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    compose_codex_plugin_bundle_with_overrides(pack, grant, source_binary, target, None)
}

pub fn compose_codex_plugin_bundle_with_overrides(
    pack: &LoadedResourcePack<'_>,
    grant: &VerifiedLaunchGrant,
    source_binary: impl AsRef<Path>,
    target: &CodexPluginBundleTarget,
    overrides: Option<&WorkflowOverrides>,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    compose_codex_plugin_bundle_internal(
        pack,
        Some(grant),
        &grant.grant().binary_sha256,
        source_binary.as_ref(),
        target,
        overrides,
        false,
        None,
        None,
        None,
    )
}

pub fn replace_codex_plugin_bundle_with_overrides(
    pack: &LoadedResourcePack<'_>,
    grant: &VerifiedLaunchGrant,
    source_binary: impl AsRef<Path>,
    target: &CodexPluginBundleTarget,
    overrides: Option<&WorkflowOverrides>,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    compose_codex_plugin_bundle_internal(
        pack,
        Some(grant),
        &grant.grant().binary_sha256,
        source_binary.as_ref(),
        target,
        overrides,
        true,
        None,
        None,
        None,
    )
}

/// Composes an explicitly approved local source, without release installation authority.
/// The caller must bind the binary digest and destination in its approval plan.
pub fn compose_local_codex_plugin_source(
    pack: &LoadedResourcePack<'_>,
    source_binary: &Path,
    expected_binary_sha256: &str,
    target: &CodexPluginBundleTarget,
    overrides: Option<&WorkflowOverrides>,
    expected_receipt_sha256: Option<&str>,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    compose_codex_plugin_bundle_internal(
        pack,
        None,
        expected_binary_sha256,
        source_binary,
        target,
        overrides,
        expected_receipt_sha256.is_some(),
        expected_receipt_sha256,
        None,
        None,
    )
}

/// As the local source composer, with an explicit, approval-bound Hook selection.
pub fn compose_local_codex_plugin_source_with_hooks(
    pack: &LoadedResourcePack<'_>,
    source_binary: &Path,
    expected_binary_sha256: &str,
    target: &CodexPluginBundleTarget,
    overrides: Option<&WorkflowOverrides>,
    expected_receipt_sha256: Option<&str>,
    context_hooks: bool,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    compose_codex_plugin_bundle_internal(
        pack,
        None,
        expected_binary_sha256,
        source_binary,
        target,
        overrides,
        expected_receipt_sha256.is_some(),
        expected_receipt_sha256,
        Some(context_hooks),
        None,
    )
}

/// Local metadata language is part of the approval and receipt-bound transaction.
#[allow(clippy::too_many_arguments)]
pub fn compose_local_codex_plugin_source_with_language(
    pack: &LoadedResourcePack<'_>,
    source_binary: &Path,
    expected_binary_sha256: &str,
    target: &CodexPluginBundleTarget,
    overrides: Option<&WorkflowOverrides>,
    expected_receipt_sha256: Option<&str>,
    context_hooks: bool,
    skill_language: Option<&str>,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    compose_codex_plugin_bundle_internal(
        pack,
        None,
        expected_binary_sha256,
        source_binary,
        target,
        overrides,
        expected_receipt_sha256.is_some(),
        expected_receipt_sha256,
        Some(context_hooks),
        skill_language,
    )
}

pub fn verify_local_codex_plugin_source(
    target: &CodexPluginBundleTarget,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    revalidate_target(target)?;
    let verified = verify_bundle_tree(target.path())?;
    if verified.receipt.package_kind != CodexPluginBundleKind::UserLocalHostFullMcp {
        return Err(CodexPluginBundleError::GrantMismatch);
    }
    Ok(verified)
}

pub fn remove_local_codex_plugin_source(
    target: &CodexPluginBundleTarget,
    expected_receipt_sha256: &str,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    remove_bundle(
        target,
        CodexPluginBundleKind::UserLocalHostFullMcp,
        Some(expected_receipt_sha256),
    )
}

#[allow(clippy::too_many_arguments)] // Preserve the shared signed/local transaction owner.
fn compose_codex_plugin_bundle_internal(
    pack: &LoadedResourcePack<'_>,
    grant: Option<&VerifiedLaunchGrant>,
    expected_binary_sha256: &str,
    source_binary: &Path,
    target: &CodexPluginBundleTarget,
    overrides: Option<&WorkflowOverrides>,
    replace: bool,
    expected_receipt_sha256: Option<&str>,
    context_hooks: Option<bool>,
    skill_language: Option<&str>,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    let (artifact, kind, signed_digest) = if let Some(grant) = grant {
        if target.host != LocalBundleHost::Codex {
            return Err(CodexPluginBundleError::GrantMismatch);
        }
        validate_composition_identity(pack, grant)?;
        (
            grant.grant().artifact.clone(),
            CodexPluginBundleKind::NativeHostFullMcp,
            grant.signed_payload_sha256(),
        )
    } else {
        let artifact = crate::identity::local_plugin_identity(&pack.manifest().content_version)
            .map_err(|_| CodexPluginBundleError::ResourcePackMismatch)?;
        let kind = match target.host {
            LocalBundleHost::Codex => CodexPluginBundleKind::UserLocalHostFullMcp,
            LocalBundleHost::Antigravity => CodexPluginBundleKind::UserLocalAntigravityFullMcp,
            LocalBundleHost::Pi => CodexPluginBundleKind::UserLocalPiFullMcp,
        };
        (artifact, kind, "")
    };
    let plugin_name = if kind.is_local() {
        artifact.channel.plugin_name()
    } else {
        LEGACY_PLUGIN_NAME
    };
    let leaf = target.path().file_name().and_then(|leaf| leaf.to_str());
    // Keep verified source directories reusable when switching release channels.
    if leaf != Some(plugin_name)
        && !(kind.is_local() && matches!(leaf, Some("qiongli" | "qiongli-next")))
        && !(kind == CodexPluginBundleKind::UserLocalHostFullMcp
            && matches!(leaf, Some("qiongli-codex" | "qiongli-next-codex")))
        && !(target.host == LocalBundleHost::Antigravity && leaf == Some("qiongli-antigravity"))
        && !(target.host == LocalBundleHost::Pi && leaf == Some("qiongli-pi"))
    {
        return Err(CodexPluginBundleError::InvalidTarget);
    }
    revalidate_target(target)?;
    let existing = if replace {
        let existing = verify_bundle_tree_for_target(target.path(), target)?;
        if existing.receipt.package_kind != kind
            || expected_receipt_sha256.is_some_and(|digest| digest != existing.receipt_sha256())
        {
            return Err(CodexPluginBundleError::GrantMismatch);
        }
        Some(existing)
    } else {
        if path_metadata(target.path())?.is_some() {
            return Err(CodexPluginBundleError::TargetExists);
        }
        None
    };

    let context_hooks = context_hooks.unwrap_or_else(|| {
        existing
            .as_ref()
            .is_some_and(|bundle| bundle.receipt.context_hooks)
    });
    if target.host != LocalBundleHost::Codex && context_hooks {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    let skill_language = skill_language.map(str::to_owned).or_else(|| {
        existing
            .as_ref()
            .and_then(|b| b.receipt.skill_language.clone())
    });
    if skill_language
        .as_deref()
        .is_some_and(|s| !qiongli_content::skill_language_valid(s))
    {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }
    let binary_bytes = read_source_binary(source_binary)?;
    let binary_sha256 = sha256_hex(&binary_bytes);
    if binary_sha256 != expected_binary_sha256 {
        return Err(CodexPluginBundleError::BinaryDigestMismatch);
    }

    let binary_path = binary_relative_path(artifact.os).to_string();
    let mut files = if target.host == LocalBundleHost::Pi {
        pi::project(
            pack,
            &artifact,
            &target.path().join(&binary_path),
            overrides,
            skill_language.as_deref(),
        )?
    } else if target.host == LocalBundleHost::Antigravity {
        antigravity::project(
            pack,
            &artifact,
            &target.path().join(&binary_path),
            overrides,
            skill_language.as_deref(),
        )?
    } else {
        project_bundle_files(
            pack,
            &artifact,
            &binary_path,
            overrides,
            context_hooks,
            plugin_name,
            skill_language.as_deref(),
        )?
    };
    if files
        .insert(
            binary_path.clone(),
            BundleFile {
                mode: LogicalMode::Executable,
                bytes: binary_bytes,
            },
        )
        .is_some()
    {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }

    if kind == CodexPluginBundleKind::UserLocalHostFullMcp {
        files.insert(
            LOCAL_MARKETPLACE_PATH.to_string(),
            BundleFile {
                mode: LogicalMode::Regular,
                bytes: local_marketplace_manifest(&artifact, plugin_name)?,
            },
        );
    }
    let entries = bundle_entries(&files)?;
    let manifest_sha256 = entry_digest(&entries, kind.manifest_path())?;
    let mcp_sha256 = entry_digest(&entries, kind.mcp_path())?;
    let package_content_root_sha256 = package_content_root(&entries);
    let manifest = pack.manifest();
    let receipt = CodexPluginBundleReceiptV1 {
        schema_version: CODEX_PLUGIN_BUNDLE_RECEIPT_SCHEMA_VERSION,
        package_kind: kind,
        artifact,
        signed_grant_payload_sha256: signed_digest.to_string(),
        pack_id: manifest.pack_id.clone(),
        content_version: manifest.content_version.clone(),
        source_commit: manifest.source_commit.clone(),
        profile: ProfileId::MarketplaceLite,
        mcp_profile: ProfileId::Full,
        resource_pack_sha256: pack.pack_sha256().to_string(),
        resource_content_root_sha256: manifest.content_root_sha256.clone(),
        workflow_variant_sha256: overrides.map(|value| value.variant_sha256().to_owned()),
        context_hooks,
        skill_language,
        package_content_root_sha256,
        binary_path,
        binary_sha256,
        manifest_sha256,
        mcp_sha256,
        entries,
    };
    validate_receipt_shape(&receipt)?;
    let receipt_bytes = canonical_json(&receipt)?;
    if existing
        .as_ref()
        .is_some_and(|bundle| bundle.receipt == receipt)
    {
        return Ok(existing.expect("existing bundle checked above"));
    }

    let _lock = TargetLock::acquire(target)?;
    revalidate_target(target)?;
    if let Some(existing) = existing.as_ref() {
        if &verify_bundle_tree_for_target(target.path(), target)? != existing {
            return Err(CodexPluginBundleError::BundleDrift);
        }
    } else if path_metadata(target.path())?.is_some() {
        return Err(CodexPluginBundleError::TargetExists);
    }
    let parent = target
        .path()
        .parent()
        .ok_or(CodexPluginBundleError::InvalidTarget)?;
    let staging = create_staging_directory(parent)?;
    let cleanup = DirectoryCleanup::new(staging.clone());
    write_bundle_tree_with_receipt(&staging, &files, &receipt_bytes, kind.receipt_file())?;
    let staged = verify_bundle_tree_for_target(&staging, target)?;
    if staged.receipt != receipt {
        return Err(CodexPluginBundleError::BundleDrift);
    }

    revalidate_target(target)?;
    if let Some(existing) = existing.as_ref() {
        if &verify_bundle_tree_for_target(target.path(), target)? != existing {
            return Err(CodexPluginBundleError::BundleDrift);
        }
        let backup = create_removal_quarantine_path(parent)?;
        rename_no_replace(target.path(), &backup)?;
        if let Err(error) = rename_no_replace(&staging, target.path()) {
            let _ = rename_no_replace(&backup, target.path());
            return Err(error);
        }
        cleanup.disarm();
        sync_directory(parent).map_err(committed_persistence_error)?;
        let committed = verify_bundle_tree_for_target(target.path(), target)
            .map_err(|_| CodexPluginBundleError::CommittedVerificationFailed)?;
        if committed.receipt != receipt
            || verify_bundle_tree_for_target(&backup, target).ok().as_ref() != Some(existing)
        {
            return Err(CodexPluginBundleError::CommittedVerificationFailed);
        }
        fs::remove_dir_all(&backup)
            .map_err(|error| CodexPluginBundleError::CommittedPersistenceFailed(error.kind()))?;
        sync_directory(parent).map_err(committed_persistence_error)?;
        return Ok(committed);
    }
    if path_metadata(target.path())?.is_some() {
        return Err(CodexPluginBundleError::TargetExists);
    }
    rename_no_replace(&staging, target.path())?;
    cleanup.disarm();
    sync_directory(parent).map_err(|error| match error {
        CodexPluginBundleError::PersistenceFailed(kind) => {
            CodexPluginBundleError::CommittedPersistenceFailed(kind)
        }
        other => other,
    })?;

    verify_bundle_tree_for_target(target.path(), target)
        .map_err(|_| CodexPluginBundleError::CommittedVerificationFailed)
}

/// Verifies the complete plugin package without modifying it.
pub fn verify_codex_plugin_bundle(
    target: &CodexPluginBundleTarget,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    revalidate_target(target)?;
    let verified = verify_bundle_tree_for_target(target.path(), target)?;
    if verified.receipt.package_kind != CodexPluginBundleKind::NativeHostFullMcp {
        return Err(CodexPluginBundleError::GrantMismatch);
    }
    Ok(verified)
}

/// Removes only an exact receipt-verified Codex plugin bundle.
///
/// The target is moved to a transaction-owned sibling quarantine before it is
/// deleted. Drifted, linked, or unreceipted targets are preserved and rejected.
pub fn remove_codex_plugin_bundle(
    target: &CodexPluginBundleTarget,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    remove_bundle(target, CodexPluginBundleKind::NativeHostFullMcp, None)
}

fn remove_bundle(
    target: &CodexPluginBundleTarget,
    kind: CodexPluginBundleKind,
    expected_receipt_sha256: Option<&str>,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    revalidate_target(target)?;
    let initial = verify_bundle_tree_for_target(target.path(), target)?;
    if initial.receipt.package_kind != kind
        || expected_receipt_sha256.is_some_and(|digest| digest != initial.receipt_sha256())
    {
        return Err(CodexPluginBundleError::GrantMismatch);
    }
    let _lock = TargetLock::acquire(target)?;
    revalidate_target(target)?;
    let current = verify_bundle_tree_for_target(target.path(), target)?;
    if current != initial {
        return Err(CodexPluginBundleError::BundleDrift);
    }

    let parent = target
        .path()
        .parent()
        .ok_or(CodexPluginBundleError::InvalidTarget)?;
    let quarantine = create_removal_quarantine_path(parent)?;
    let before =
        Handle::from_path(target.path()).map_err(|_| CodexPluginBundleError::BundleDrift)?;
    let rechecked = verify_bundle_tree_for_target(target.path(), target)?;
    let after =
        Handle::from_path(target.path()).map_err(|_| CodexPluginBundleError::BundleDrift)?;
    if before != after || rechecked != initial {
        return Err(CodexPluginBundleError::BundleDrift);
    }

    rename_no_replace(target.path(), &quarantine)?;
    sync_directory(parent).map_err(committed_persistence_error)?;
    let quarantined = verify_bundle_tree_for_target(&quarantine, target)
        .map_err(|_| CodexPluginBundleError::CommittedVerificationFailed)?;
    if quarantined != initial {
        return Err(CodexPluginBundleError::CommittedVerificationFailed);
    }
    let quarantine_before = Handle::from_path(&quarantine)
        .map_err(|_| CodexPluginBundleError::CommittedVerificationFailed)?;
    let final_check = verify_bundle_tree_for_target(&quarantine, target)
        .map_err(|_| CodexPluginBundleError::CommittedVerificationFailed)?;
    let quarantine_after = Handle::from_path(&quarantine)
        .map_err(|_| CodexPluginBundleError::CommittedVerificationFailed)?;
    if quarantine_before != quarantine_after || final_check != initial {
        return Err(CodexPluginBundleError::CommittedVerificationFailed);
    }
    fs::remove_dir_all(&quarantine)
        .map_err(|error| CodexPluginBundleError::CommittedPersistenceFailed(error.kind()))?;
    sync_directory(parent).map_err(committed_persistence_error)?;
    Ok(initial)
}

fn committed_persistence_error(error: CodexPluginBundleError) -> CodexPluginBundleError {
    match error {
        CodexPluginBundleError::PersistenceFailed(kind) => {
            CodexPluginBundleError::CommittedPersistenceFailed(kind)
        }
        other => other,
    }
}

fn validate_composition_identity(
    pack: &LoadedResourcePack<'_>,
    grant: &VerifiedLaunchGrant,
) -> Result<(), CodexPluginBundleError> {
    let artifact = &grant.grant().artifact;
    artifact
        .validate()
        .map_err(|_| CodexPluginBundleError::GrantMismatch)?;
    let current_os =
        OperatingSystem::current().ok_or(CodexPluginBundleError::UnsupportedPlatform)?;
    let current_arch =
        Architecture::current().ok_or(CodexPluginBundleError::UnsupportedPlatform)?;
    if artifact.product != ProductId::Qiongli
        || artifact.profile != CapabilityProfile::Lite
        || artifact.installer_kind != InstallerKind::PluginBundle
        || artifact.os != current_os
        || artifact.arch != current_arch
        || grant.authorized_mode() != GrantMode::FullMcp
        || grant.authorized_scope() != IntegrationScope::CodexLocal
    {
        return Err(CodexPluginBundleError::GrantMismatch);
    }
    if grant.grant().resource_pack_sha256 != pack.pack_sha256() {
        return Err(CodexPluginBundleError::ResourcePackMismatch);
    }
    pack.manifest()
        .resolve_profile("marketplace-lite")
        .map_err(|_| CodexPluginBundleError::ResourcePackMismatch)?;
    pack.manifest()
        .resolve_profile("full")
        .map_err(|_| CodexPluginBundleError::ResourcePackMismatch)?;
    Ok(())
}

fn local_marketplace_manifest(
    artifact: &ArtifactIdentityV1,
    plugin_name: &str,
) -> Result<Vec<u8>, CodexPluginBundleError> {
    let marketplace = serde_json::json!({
        "name": "qiongli-cli-local",
        "owner": {"name": "Qiongli"},
        "plugins": [{"name": plugin_name, "version": artifact.version, "source": serde_json::json!({"source": "local", "path": "./"})}]
    });
    canonical_json(&marketplace)
}

fn project_bundle_files(
    pack: &LoadedResourcePack<'_>,
    artifact: &ArtifactIdentityV1,
    binary_path: &str,
    overrides: Option<&WorkflowOverrides>,
    context_hooks: bool,
    plugin_name: &str,
    skill_language: Option<&str>,
) -> Result<BTreeMap<String, BundleFile>, CodexPluginBundleError> {
    let resources = qiongli_content::project_profile_with_language(
        pack,
        "marketplace-lite",
        overrides,
        skill_language,
    )
    .map_err(|_| CodexPluginBundleError::ResourcePackMismatch)?;
    let metadata = |path: &str| {
        resources
            .iter()
            .find(|entry| entry.path() == path)
            .map(|entry| entry.bytes())
    };
    let description = metadata("distribution/native-plugin-description.txt")
        .map(std::str::from_utf8)
        .transpose()
        .map_err(|_| CodexPluginBundleError::ManifestInvalid)?;
    let guidance = |path: &str| {
        if description.is_some() {
            metadata(path)
                .filter(|bytes| !bytes.is_empty())
                .ok_or(CodexPluginBundleError::ProjectionInvalid)
        } else {
            // Synthetic fixtures and historical packs have no native templates.
            Ok(&[][..])
        }
    };
    let manifest_bytes = generate_plugin_manifest(
        metadata(PLUGIN_MANIFEST_PATH).ok_or(CodexPluginBundleError::ManifestInvalid)?,
        description,
        artifact,
        context_hooks,
        plugin_name,
    )?;
    let mcp_bytes = generate_mcp_manifest(binary_path, plugin_name)?;

    let mut files = BTreeMap::new();
    files.insert(
        PLUGIN_MANIFEST_PATH.to_string(),
        BundleFile {
            mode: LogicalMode::Regular,
            bytes: manifest_bytes,
        },
    );
    files.insert(
        MCP_MANIFEST_PATH.to_string(),
        BundleFile {
            mode: LogicalMode::Regular,
            bytes: mcp_bytes,
        },
    );
    for resource in &resources {
        if matches!(
            resource.path(),
            PLUGIN_MANIFEST_PATH | OTHER_PLUGIN_MANIFEST_PATH
        ) {
            continue;
        }
        let output_path = projected_resource_path(resource.path())?;
        validate_bundle_path(&output_path)?;
        let bytes = if output_path == SKILL_MANIFEST_PATH {
            generate_codex_skill(
                resource.bytes(),
                guidance("distribution/host-codex.md")?,
                guidance("distribution/host-tool-availability.md")?,
            )?
        } else {
            resource.bytes().to_vec()
        };
        if files
            .insert(
                output_path,
                BundleFile {
                    mode: resource.mode(),
                    bytes,
                },
            )
            .is_some()
        {
            return Err(CodexPluginBundleError::ProjectionInvalid);
        }
    }
    if !files.contains_key(SKILL_MANIFEST_PATH) {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    add_workflow_wrapper_skills(&mut files)?;
    Ok(files)
}

fn adapt_local_entry(
    files: &mut BTreeMap<String, BundleFile>,
    host: &str,
    id: &str,
    entry: &str,
) -> Result<(), CodexPluginBundleError> {
    files.retain(|path, _| {
        !path
            .strip_prefix("skills/qiongli-")
            .and_then(|path| {
                path.strip_suffix("/SKILL.md")
                    .or_else(|| path.strip_suffix("/agents/openai.yaml"))
            })
            .is_some_and(workflow_slug_is_valid)
    });
    let adapter = files
        .get(&format!("{SKILL_ROOT}/distribution/host-codex.md"))
        .map(|file| std::str::from_utf8(&file.bytes).map(str::to_owned))
        .transpose()
        .map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
    let skill = files
        .get_mut(SKILL_MANIFEST_PATH)
        .ok_or(CodexPluginBundleError::ProjectionInvalid)?;
    if let Some(adapter) = adapter.filter(|s| !s.is_empty()) {
        let text = std::str::from_utf8(&skill.bytes)
            .map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
        let guidance = adapter
            .replace("Codex", host)
            .replace(
                "one `codex` host descriptor",
                "one `other-local` host descriptor",
            )
            .replace("`codex`", id);
        skill.bytes = text.replace(adapter.as_str(), &guidance).into_bytes();
    }
    skill.bytes.extend_from_slice(entry.as_bytes());
    Ok(())
}

fn workflow_slug_is_valid(slug: &str) -> bool {
    slug.len() <= 56
        && !matches!(slug, "qiongli" | "workflow")
        && slug.split('-').all(|part| {
            !part.is_empty()
                && part
                    .bytes()
                    .all(|byte| byte.is_ascii_lowercase() || byte.is_ascii_digit())
        })
}

fn add_workflow_wrapper_skills(
    files: &mut BTreeMap<String, BundleFile>,
) -> Result<(), CodexPluginBundleError> {
    // Historical packs have no discovery policy and retain their exact projection.
    let implicit = files
        .get(&format!("{SKILL_ROOT}/references/implicit-workflows.json"))
        .map(|file| serde_json::from_slice::<[String; 2]>(&file.bytes))
        .transpose()
        .map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
    if let Some(slugs) = &implicit
        && (slugs[0] == slugs[1]
            || slugs.iter().any(|slug| {
                !workflow_slug_is_valid(slug)
                    || !files.contains_key(&format!("{SKILL_ROOT}/workflows/{slug}.md"))
            }))
    {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    let Some(template) = files.get(&format!(
        "{SKILL_ROOT}/references/codex-workflow-wrapper.md"
    )) else {
        // Older verified packs predate workflow entry generation.
        if implicit.is_some() {
            return Err(CodexPluginBundleError::ProjectionInvalid);
        }
        return Ok(());
    };
    let template = std::str::from_utf8(&template.bytes)
        .map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
    let mut wrappers = Vec::new();
    for (path, file) in files.iter() {
        let Some(slug) = path
            .strip_prefix(&format!("{SKILL_ROOT}/workflows/"))
            .and_then(|path| path.strip_suffix(".md"))
        else {
            continue;
        };
        if slug == "qiongli" || slug.contains('/') {
            continue;
        }
        if !workflow_slug_is_valid(slug) {
            return Err(CodexPluginBundleError::ProjectionInvalid);
        }
        let source = std::str::from_utf8(&file.bytes)
            .map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
        let (description, _) = source
            .strip_prefix("---\n")
            .and_then(|text| text.split_once("\n---\n"))
            .ok_or(CodexPluginBundleError::ProjectionInvalid)?;
        // Preserve the canonical single-line YAML description, including quoting.
        let value = description
            .strip_prefix("description: ")
            .filter(|value| {
                !value.trim().is_empty()
                    && !value.chars().any(char::is_control)
                    && !matches!(value.trim(), "|" | ">" | "|-" | ">-" | "|+" | ">+")
            })
            .ok_or(CodexPluginBundleError::ProjectionInvalid)?;
        let bytes = template
            .replace("{{workflow}}", slug)
            .replace("{{description}}", &format!("description: {value}"))
            .into_bytes();
        wrappers.push((
            format!("skills/qiongli-{slug}/SKILL.md"),
            BundleFile {
                mode: LogicalMode::Regular,
                bytes,
            },
        ));
        if implicit
            .as_ref()
            .is_some_and(|slugs| !slugs.iter().any(|s| s == slug))
        {
            wrappers.push((
                format!("skills/qiongli-{slug}/agents/openai.yaml"),
                BundleFile {
                    mode: LogicalMode::Regular,
                    bytes: b"policy:\n  allow_implicit_invocation: false\n".to_vec(),
                },
            ));
        }
    }
    for (path, wrapper) in wrappers {
        if files.insert(path, wrapper).is_some() {
            return Err(CodexPluginBundleError::ProjectionInvalid);
        }
    }
    Ok(())
}

fn generate_plugin_manifest(
    template: &[u8],
    description: Option<&str>,
    artifact: &ArtifactIdentityV1,
    context_hooks: bool,
    plugin_name: &str,
) -> Result<Vec<u8>, CodexPluginBundleError> {
    if template.len() as u64 > MAX_MANIFEST_BYTES {
        return Err(CodexPluginBundleError::ManifestInvalid);
    }
    let mut value: Value =
        serde_json::from_slice(template).map_err(|_| CodexPluginBundleError::ManifestInvalid)?;
    let object = value
        .as_object_mut()
        .ok_or(CodexPluginBundleError::ManifestInvalid)?;
    if object.get("name").and_then(Value::as_str) != Some(SOURCE_PLUGIN_NAME) {
        return Err(CodexPluginBundleError::ManifestInvalid);
    }
    if let Some(description) = description {
        object.insert(
            "description".into(),
            Value::String(description.trim().into()),
        );
    }
    object.insert("name".to_string(), Value::String(plugin_name.to_string()));
    object.insert(
        "version".to_string(),
        Value::String(artifact.version.clone()),
    );
    if let Some(interface) = object.get_mut("interface").and_then(Value::as_object_mut) {
        interface.insert(
            "displayName".into(),
            Value::String(
                if artifact.channel.plugin_name() == "qiongli" {
                    "Qiongli"
                } else {
                    "Qiongli Next"
                }
                .into(),
            ),
        );
    }
    object.insert("skills".to_string(), Value::String("./skills/".to_string()));
    object.insert(
        "mcpServers".to_string(),
        Value::String("./.mcp.json".to_string()),
    );
    object.remove("hooks");
    if context_hooks {
        object.insert(
            "hooks".to_string(),
            crate::plugin_context_hooks(crate::ClientKind::Codex, artifact.os),
        );
    }
    canonical_json(&value)
}

fn generate_codex_skill(
    template: &[u8],
    adapter: &[u8],
    availability: &[u8],
) -> Result<Vec<u8>, CodexPluginBundleError> {
    if template.len() as u64 > MAX_ENTRY_BYTES {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    let skill =
        std::str::from_utf8(template).map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
    if !skill.starts_with("---\nname: qiongli\n") || skill.contains("## Codex Native Host Adapter")
    {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    let projected_len = skill
        .len()
        .checked_add(adapter.len())
        .and_then(|len| len.checked_add(availability.len()))
        .ok_or(CodexPluginBundleError::ProjectionInvalid)?;
    if u64::try_from(projected_len).unwrap_or(u64::MAX) > MAX_ENTRY_BYTES {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    let mut projected = Vec::with_capacity(projected_len);
    projected.extend_from_slice(template);
    projected.extend_from_slice(adapter);
    projected.extend_from_slice(availability);
    Ok(projected)
}

fn generate_mcp_manifest(
    binary_path: &str,
    plugin_name: &str,
) -> Result<Vec<u8>, CodexPluginBundleError> {
    let server = CodexMcpServer {
        command: format!("./{binary_path}"),
        args: expected_mcp_args(),
        cwd: ".".to_string(),
        env_vars: vec![CONFIG_HOME_ENV.to_string()],
        startup_timeout_sec: 20,
        tool_timeout_sec: 60,
    };
    let manifest = CodexMcpManifest {
        mcp_servers: BTreeMap::from([(plugin_name.to_string(), server)]),
    };
    canonical_json(&manifest)
}

fn expected_mcp_args() -> Vec<String> {
    ["mcp", "serve", "--profile", "full", "--transport", "stdio"]
        .into_iter()
        .map(str::to_string)
        .collect()
}

fn projected_resource_path(source: &str) -> Result<String, CodexPluginBundleError> {
    let relative = source.strip_prefix("workflow/").unwrap_or(source);
    if matches!(
        source,
        "workflow/no-qiongli/SKILL.md" | "workflow/no-qiongli/agents/openai.yaml"
    ) {
        return Ok(format!("skills/{relative}"));
    }
    if relative.is_empty() || relative == CODEX_PLUGIN_BUNDLE_RECEIPT_FILE {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    Ok(format!("{SKILL_ROOT}/{relative}"))
}

fn bundle_entries(
    files: &BTreeMap<String, BundleFile>,
) -> Result<Vec<CodexPluginBundleEntryV1>, CodexPluginBundleError> {
    if files.len() > MAX_ENTRIES {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    let mut total = 0_u64;
    files
        .iter()
        .map(|(path, file)| {
            validate_bundle_path(path)?;
            let size_bytes = u64::try_from(file.bytes.len())
                .map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
            if size_bytes > MAX_ENTRY_BYTES {
                return Err(CodexPluginBundleError::ProjectionInvalid);
            }
            total = total
                .checked_add(size_bytes)
                .ok_or(CodexPluginBundleError::ProjectionInvalid)?;
            if total > MAX_TOTAL_BYTES {
                return Err(CodexPluginBundleError::ProjectionInvalid);
            }
            Ok(CodexPluginBundleEntryV1 {
                path: path.clone(),
                mode: file.mode,
                size_bytes,
                sha256: sha256_hex(&file.bytes),
            })
        })
        .collect()
}

fn entry_digest(
    entries: &[CodexPluginBundleEntryV1],
    path: &str,
) -> Result<String, CodexPluginBundleError> {
    entries
        .iter()
        .find(|entry| entry.path == path)
        .map(|entry| entry.sha256.clone())
        .ok_or(CodexPluginBundleError::ProjectionInvalid)
}

fn package_content_root(entries: &[CodexPluginBundleEntryV1]) -> String {
    let mut hasher = Sha256::new();
    hasher.update(CONTENT_ROOT_DOMAIN);
    for entry in entries {
        hash_field(&mut hasher, entry.path.as_bytes());
        hash_field(
            &mut hasher,
            match entry.mode {
                LogicalMode::Regular => b"0644",
                LogicalMode::Executable => b"0755",
            },
        );
        hasher.update(entry.size_bytes.to_be_bytes());
        hash_field(&mut hasher, entry.sha256.as_bytes());
    }
    encode_hex(&hasher.finalize())
}

fn hash_field(hasher: &mut Sha256, value: &[u8]) {
    hasher.update(u64::try_from(value.len()).unwrap_or(u64::MAX).to_be_bytes());
    hasher.update(value);
}

#[derive(Clone, Copy, Eq, PartialEq)]
enum BundleReadLayout {
    Codex,
    AntigravitySource,
    AntigravityCache,
    Pi,
}

impl BundleReadLayout {
    fn receipt_file(self) -> &'static str {
        match self {
            Self::Codex => CODEX_PLUGIN_BUNDLE_RECEIPT_FILE,
            Self::Pi => pi::RECEIPT_FILE,
            _ => antigravity::RECEIPT_FILE,
        }
    }
}

fn verify_bundle_tree(root: &Path) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    verify_bundle_tree_with_receipt(root, BundleReadLayout::Codex, root)
}

fn verify_bundle_tree_for_target(
    root: &Path,
    target: &CodexPluginBundleTarget,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    verify_bundle_tree_with_receipt(
        root,
        match target.host {
            LocalBundleHost::Codex => BundleReadLayout::Codex,
            LocalBundleHost::Antigravity => BundleReadLayout::AntigravitySource,
            LocalBundleHost::Pi => BundleReadLayout::Pi,
        },
        target.path(),
    )
}

fn verify_bundle_tree_with_receipt(
    root: &Path,
    layout: BundleReadLayout,
    source_root: &Path,
) -> Result<VerifiedCodexPluginBundle, CodexPluginBundleError> {
    verify_directory(root, layout)?;
    let antigravity = matches!(
        layout,
        BundleReadLayout::AntigravitySource | BundleReadLayout::AntigravityCache
    );
    let receipt_file = layout.receipt_file();
    let receipt_path = root.join(receipt_file);
    let receipt_bytes = read_bounded_managed_file(
        &receipt_path,
        MAX_RECEIPT_BYTES,
        LogicalMode::Regular,
        CodexPluginBundleError::ReceiptMissing,
    )?;
    let receipt: CodexPluginBundleReceiptV1 = serde_json::from_slice(&receipt_bytes)
        .map_err(|_| CodexPluginBundleError::ReceiptInvalid)?;
    if (receipt.package_kind == CodexPluginBundleKind::UserLocalAntigravityFullMcp) != antigravity
        || (receipt.package_kind == CodexPluginBundleKind::UserLocalPiFullMcp)
            != (layout == BundleReadLayout::Pi)
    {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }
    let canonical = canonical_json(&receipt)?;
    if canonical != receipt_bytes {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }
    validate_receipt_shape(&receipt)?;

    let expected_files = receipt
        .entries
        .iter()
        .map(|entry| (entry.path.clone(), entry))
        .collect::<BTreeMap<_, _>>();
    if expected_files.len() != receipt.entries.len() {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }
    let expected_directories = expected_directory_paths(&receipt.entries);
    let mut seen_files = BTreeSet::new();
    let mut seen_directories = BTreeSet::new();
    verify_tree_directory(
        root,
        root,
        &expected_files,
        &expected_directories,
        &mut seen_files,
        &mut seen_directories,
        layout,
    )?;
    if seen_files.len() != expected_files.len()
        || seen_directories.len() != expected_directories.len()
    {
        return Err(CodexPluginBundleError::BundleDrift);
    }

    if layout == BundleReadLayout::Pi {
        pi::verify_contract(root, &receipt, source_root)?;
    } else if antigravity {
        antigravity::verify_contract(root, &receipt)?;
    } else {
        verify_manifest_contract(root, &receipt)?;
        verify_mcp_contract(root, &receipt)?;
    }
    Ok(VerifiedCodexPluginBundle {
        receipt_sha256: sha256_hex(&receipt_bytes),
        receipt,
    })
}

fn validate_receipt_shape(
    receipt: &CodexPluginBundleReceiptV1,
) -> Result<(), CodexPluginBundleError> {
    if receipt
        .skill_language
        .as_deref()
        .is_some_and(|s| !qiongli_content::skill_language_valid(s))
    {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }

    if receipt.skill_language.is_some()
        && (receipt.schema_version != 4 || !receipt.package_kind.is_local())
    {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }

    receipt
        .artifact
        .validate()
        .map_err(|_| CodexPluginBundleError::ReceiptInvalid)?;
    let current_os =
        OperatingSystem::current().ok_or(CodexPluginBundleError::UnsupportedPlatform)?;
    let current_arch =
        Architecture::current().ok_or(CodexPluginBundleError::UnsupportedPlatform)?;
    if !matches!(
        receipt.schema_version,
        2 | 3 | CODEX_PLUGIN_BUNDLE_RECEIPT_SCHEMA_VERSION
    ) || (receipt.schema_version == 2
        && (receipt.workflow_variant_sha256.is_some() || receipt.context_hooks))
        || (receipt.context_hooks
            && receipt.package_kind != CodexPluginBundleKind::UserLocalHostFullMcp)
        || !matches!(
            receipt.package_kind,
            CodexPluginBundleKind::NativeHostFullMcp
                | CodexPluginBundleKind::UserLocalHostFullMcp
                | CodexPluginBundleKind::UserLocalAntigravityFullMcp
                | CodexPluginBundleKind::UserLocalPiFullMcp
        )
        || (matches!(
            receipt.package_kind,
            CodexPluginBundleKind::UserLocalAntigravityFullMcp
                | CodexPluginBundleKind::UserLocalPiFullMcp
        ) && receipt.schema_version != 4)
        || receipt.artifact.product != ProductId::Qiongli
        || receipt.artifact.profile != CapabilityProfile::Lite
        || receipt.artifact.installer_kind != InstallerKind::PluginBundle
        || receipt.artifact.os != current_os
        || receipt.artifact.arch != current_arch
        || receipt.profile != ProfileId::MarketplaceLite
        || receipt.mcp_profile != ProfileId::Full
        || receipt.binary_path != binary_relative_path(receipt.artifact.os)
        || receipt.pack_id.is_empty()
        || Version::parse(&receipt.content_version).is_err()
        || !is_lower_hex(&receipt.source_commit, 40)
        || match receipt.package_kind {
            CodexPluginBundleKind::UserLocalHostFullMcp
            | CodexPluginBundleKind::UserLocalAntigravityFullMcp
            | CodexPluginBundleKind::UserLocalPiFullMcp => {
                !receipt.signed_grant_payload_sha256.is_empty()
            }
            _ => !is_lower_hex(&receipt.signed_grant_payload_sha256, 64),
        }
        || !is_lower_hex(&receipt.resource_pack_sha256, 64)
        || !is_lower_hex(&receipt.resource_content_root_sha256, 64)
        || receipt
            .workflow_variant_sha256
            .as_deref()
            .is_some_and(|digest| !is_lower_hex(digest, 64))
        || !is_lower_hex(&receipt.package_content_root_sha256, 64)
        || !is_lower_hex(&receipt.binary_sha256, 64)
        || !is_lower_hex(&receipt.manifest_sha256, 64)
        || !is_lower_hex(&receipt.mcp_sha256, 64)
        || receipt.entries.is_empty()
        || receipt.entries.len() > MAX_ENTRIES
    {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }

    let marketplace = receipt
        .entries
        .iter()
        .find(|entry| entry.path == LOCAL_MARKETPLACE_PATH);
    if receipt.package_kind == CodexPluginBundleKind::UserLocalHostFullMcp {
        let bytes = local_marketplace_manifest(&receipt.artifact, receipt.plugin_name())?;
        if !marketplace.is_some_and(|entry| {
            entry.sha256 == sha256_hex(&bytes)
                && entry.size_bytes == bytes.len() as u64
                && entry.mode == LogicalMode::Regular
        }) {
            return Err(CodexPluginBundleError::ReceiptInvalid);
        }
    } else if marketplace.is_some() {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }

    let mut previous: Option<&str> = None;
    let mut total = 0_u64;
    for entry in &receipt.entries {
        validate_bundle_path(&entry.path).map_err(|_| CodexPluginBundleError::ReceiptInvalid)?;
        if previous.is_some_and(|candidate| candidate >= entry.path.as_str())
            || !is_lower_hex(&entry.sha256, 64)
            || entry.size_bytes > MAX_ENTRY_BYTES
        {
            return Err(CodexPluginBundleError::ReceiptInvalid);
        }
        total = total
            .checked_add(entry.size_bytes)
            .ok_or(CodexPluginBundleError::ReceiptInvalid)?;
        if total > MAX_TOTAL_BYTES {
            return Err(CodexPluginBundleError::ReceiptInvalid);
        }
        previous = Some(&entry.path);
    }
    if package_content_root(&receipt.entries) != receipt.package_content_root_sha256 {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }
    let binary = receipt
        .entries
        .iter()
        .find(|entry| entry.path == receipt.binary_path)
        .ok_or(CodexPluginBundleError::ReceiptInvalid)?;
    let manifest = receipt
        .entries
        .iter()
        .find(|entry| entry.path == receipt.package_kind.manifest_path())
        .ok_or(CodexPluginBundleError::ReceiptInvalid)?;
    let mcp = receipt
        .entries
        .iter()
        .find(|entry| entry.path == receipt.package_kind.mcp_path())
        .ok_or(CodexPluginBundleError::ReceiptInvalid)?;
    if binary.mode != LogicalMode::Executable
        || binary.sha256 != receipt.binary_sha256
        || manifest.mode != LogicalMode::Regular
        || manifest.sha256 != receipt.manifest_sha256
        || mcp.mode != LogicalMode::Regular
        || mcp.sha256 != receipt.mcp_sha256
        || !receipt
            .entries
            .iter()
            .any(|entry| entry.path == SKILL_MANIFEST_PATH)
    {
        return Err(CodexPluginBundleError::ReceiptInvalid);
    }
    Ok(())
}

fn verify_manifest_contract(
    root: &Path,
    receipt: &CodexPluginBundleReceiptV1,
) -> Result<(), CodexPluginBundleError> {
    let bytes = read_bounded_managed_file(
        &root.join(PLUGIN_MANIFEST_PATH),
        MAX_MANIFEST_BYTES,
        LogicalMode::Regular,
        CodexPluginBundleError::BundleDrift,
    )?;
    let value: Value =
        serde_json::from_slice(&bytes).map_err(|_| CodexPluginBundleError::ManifestInvalid)?;
    if value.get("name").and_then(Value::as_str) != Some(receipt.plugin_name())
        || value.get("version").and_then(Value::as_str) != Some(receipt.artifact.version.as_str())
        || value.get("skills").and_then(Value::as_str) != Some("./skills/")
        || value.get("mcpServers").and_then(Value::as_str) != Some("./.mcp.json")
        || value.get("hooks")
            != receipt
                .context_hooks
                .then(|| crate::plugin_context_hooks(crate::ClientKind::Codex, receipt.artifact.os))
                .as_ref()
    {
        return Err(CodexPluginBundleError::ManifestInvalid);
    }
    Ok(())
}

fn verify_mcp_contract(
    root: &Path,
    receipt: &CodexPluginBundleReceiptV1,
) -> Result<(), CodexPluginBundleError> {
    let bytes = read_bounded_managed_file(
        &root.join(MCP_MANIFEST_PATH),
        MAX_MANIFEST_BYTES,
        LogicalMode::Regular,
        CodexPluginBundleError::BundleDrift,
    )?;
    let manifest: CodexMcpManifest =
        serde_json::from_slice(&bytes).map_err(|_| CodexPluginBundleError::ManifestInvalid)?;
    let expected = CodexMcpManifest {
        mcp_servers: BTreeMap::from([(
            receipt.plugin_name().to_string(),
            CodexMcpServer {
                command: format!("./{}", receipt.binary_path),
                args: expected_mcp_args(),
                cwd: ".".to_string(),
                env_vars: vec![CONFIG_HOME_ENV.to_string()],
                startup_timeout_sec: 20,
                tool_timeout_sec: 60,
            },
        )]),
    };
    if manifest != expected {
        return Err(CodexPluginBundleError::ManifestInvalid);
    }
    Ok(())
}

fn verify_tree_directory(
    root: &Path,
    directory: &Path,
    expected_files: &BTreeMap<String, &CodexPluginBundleEntryV1>,
    expected_directories: &BTreeSet<String>,
    seen_files: &mut BTreeSet<String>,
    seen_directories: &mut BTreeSet<String>,
    layout: BundleReadLayout,
) -> Result<(), CodexPluginBundleError> {
    verify_directory(directory, layout)?;
    let entries = fs::read_dir(directory)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    for item in entries {
        let item = item.map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
        let path = item.path();
        let relative = portable_relative_path(root, &path)?;
        let metadata = fs::symlink_metadata(&path)
            .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
        if metadata.file_type().is_symlink() || is_reparse_point(&metadata) {
            return Err(CodexPluginBundleError::BundleDrift);
        }
        if metadata.is_dir() {
            if !expected_directories.contains(&relative) {
                return Err(CodexPluginBundleError::BundleDrift);
            }
            seen_directories.insert(relative);
            verify_tree_directory(
                root,
                &path,
                expected_files,
                expected_directories,
                seen_files,
                seen_directories,
                layout,
            )?;
        } else if metadata.is_file() {
            if relative == layout.receipt_file() {
                verify_managed_file(&path, LogicalMode::Regular)?;
                continue;
            }
            let expected = expected_files
                .get(&relative)
                .ok_or(CodexPluginBundleError::BundleDrift)?;
            verify_entry(&path, expected)?;
            seen_files.insert(relative);
        } else {
            return Err(CodexPluginBundleError::BundleDrift);
        }
    }
    Ok(())
}

fn verify_entry(
    path: &Path,
    expected: &CodexPluginBundleEntryV1,
) -> Result<(), CodexPluginBundleError> {
    let metadata = verify_managed_file(path, expected.mode)?;
    if metadata.len() != expected.size_bytes || hash_file(path)? != expected.sha256 {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(())
}

#[cfg(test)]
fn write_bundle_tree(
    root: &Path,
    files: &BTreeMap<String, BundleFile>,
    receipt_bytes: &[u8],
) -> Result<(), CodexPluginBundleError> {
    write_bundle_tree_with_receipt(root, files, receipt_bytes, CODEX_PLUGIN_BUNDLE_RECEIPT_FILE)
}

fn write_bundle_tree_with_receipt(
    root: &Path,
    files: &BTreeMap<String, BundleFile>,
    receipt_bytes: &[u8],
    receipt_file: &str,
) -> Result<(), CodexPluginBundleError> {
    let mut directories = vec![root.to_path_buf()];
    for (relative, file) in files {
        validate_bundle_path(relative)?;
        let destination = root.join(Path::new(relative));
        ensure_directories(root, destination.parent(), &mut directories)?;
        write_new_file(&destination, &file.bytes, file.mode)?;
    }
    write_new_file(
        &root.join(receipt_file),
        receipt_bytes,
        LogicalMode::Regular,
    )?;
    for directory in directories.iter().rev() {
        finalize_directory(directory)?;
        sync_directory(directory)?;
    }
    Ok(())
}

fn ensure_directories(
    root: &Path,
    parent: Option<&Path>,
    directories: &mut Vec<PathBuf>,
) -> Result<(), CodexPluginBundleError> {
    let parent = parent.ok_or(CodexPluginBundleError::ProjectionInvalid)?;
    let relative = parent
        .strip_prefix(root)
        .map_err(|_| CodexPluginBundleError::ProjectionInvalid)?;
    let mut current = root.to_path_buf();
    for component in relative.components() {
        let Component::Normal(component) = component else {
            return Err(CodexPluginBundleError::ProjectionInvalid);
        };
        current.push(component);
        match create_private_directory(&current) {
            Ok(()) => directories.push(current.clone()),
            Err(CodexPluginBundleError::PersistenceFailed(io::ErrorKind::AlreadyExists)) => {
                verify_staging_directory(&current)?;
            }
            Err(error) => return Err(error),
        }
    }
    Ok(())
}

fn expected_directory_paths(entries: &[CodexPluginBundleEntryV1]) -> BTreeSet<String> {
    let mut directories = BTreeSet::new();
    for entry in entries {
        let mut current = String::new();
        let mut components = entry.path.split('/').collect::<Vec<_>>();
        components.pop();
        for component in components {
            if !current.is_empty() {
                current.push('/');
            }
            current.push_str(component);
            directories.insert(current.clone());
        }
    }
    directories
}

fn validate_bundle_path(path: &str) -> Result<(), CodexPluginBundleError> {
    if path.is_empty()
        || path.starts_with('/')
        || path.contains('\\')
        || path == CODEX_PLUGIN_BUNDLE_RECEIPT_FILE
        || path
            .split('/')
            .any(|component| component.is_empty() || component == "." || component == "..")
        || path.split('/').count() > MAX_PATH_DEPTH
    {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    for component in path.split('/') {
        if component.ends_with('.')
            || component.ends_with(' ')
            || component.chars().any(|character| {
                character.is_control()
                    || matches!(character, ':' | '*' | '?' | '"' | '<' | '>' | '|')
            })
            || is_windows_device_name(component)
        {
            return Err(CodexPluginBundleError::ProjectionInvalid);
        }
    }
    let allowed = path == LOCAL_MARKETPLACE_PATH
        || path == "plugin.json"
        || path == "mcp_config.json"
        || path == "package.json"
        || path == pi::EXTENSION_PATH
        || path == PLUGIN_MANIFEST_PATH
        || path == MCP_MANIFEST_PATH
        || path == "bin/qiongli"
        || path == "bin/qiongli.exe"
        || path == "skills/no-qiongli/SKILL.md"
        || path == "skills/no-qiongli/agents/openai.yaml"
        || path.starts_with("skills/qiongli-workflow/")
        || path
            .strip_prefix("skills/qiongli-")
            .and_then(|path| {
                path.strip_suffix("/SKILL.md")
                    .or_else(|| path.strip_suffix("/agents/openai.yaml"))
            })
            .is_some_and(workflow_slug_is_valid);
    if !allowed {
        return Err(CodexPluginBundleError::ProjectionInvalid);
    }
    Ok(())
}

fn binary_relative_path(os: OperatingSystem) -> &'static str {
    if os == OperatingSystem::Windows {
        "bin/qiongli.exe"
    } else {
        "bin/qiongli"
    }
}

fn read_source_binary(path: &Path) -> Result<Vec<u8>, CodexPluginBundleError> {
    let metadata =
        fs::symlink_metadata(path).map_err(|_| CodexPluginBundleError::SourceBinaryInvalid)?;
    if metadata.file_type().is_symlink()
        || is_reparse_point(&metadata)
        || !metadata.is_file()
        || metadata.len() == 0
    {
        return Err(CodexPluginBundleError::SourceBinaryInvalid);
    }
    if metadata.len() > MAX_BINARY_BYTES {
        return Err(CodexPluginBundleError::SourceBinaryTooLarge);
    }
    verify_single_link(path, &metadata).map_err(|_| CodexPluginBundleError::SourceBinaryInvalid)?;
    validate_source_executable_mode(&metadata)?;
    let mut file = File::open(path).map_err(|_| CodexPluginBundleError::SourceBinaryInvalid)?;
    let mut bytes = Vec::with_capacity(
        usize::try_from(metadata.len())
            .map_err(|_| CodexPluginBundleError::SourceBinaryTooLarge)?,
    );
    file.read_to_end(&mut bytes)
        .map_err(|_| CodexPluginBundleError::SourceBinaryInvalid)?;
    if bytes.len() as u64 != metadata.len() {
        return Err(CodexPluginBundleError::SourceBinaryInvalid);
    }
    Ok(bytes)
}

#[cfg(unix)]
fn validate_source_executable_mode(metadata: &Metadata) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::{MetadataExt, PermissionsExt};
    if metadata.uid() != rustix::process::geteuid().as_raw()
        || metadata.permissions().mode() & 0o111 == 0
    {
        return Err(CodexPluginBundleError::SourceBinaryInvalid);
    }
    Ok(())
}

#[cfg(windows)]
fn validate_source_executable_mode(_metadata: &Metadata) -> Result<(), CodexPluginBundleError> {
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn validate_source_executable_mode(_metadata: &Metadata) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

fn read_bounded_managed_file(
    path: &Path,
    limit: u64,
    mode: LogicalMode,
    missing: CodexPluginBundleError,
) -> Result<Vec<u8>, CodexPluginBundleError> {
    let metadata = fs::symlink_metadata(path).map_err(|error| {
        if error.kind() == io::ErrorKind::NotFound {
            missing
        } else {
            CodexPluginBundleError::PersistenceFailed(error.kind())
        }
    })?;
    if metadata.len() > limit {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    verify_managed_file_with_metadata(path, &metadata, mode)?;
    let mut file = File::open(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    let mut bytes = Vec::new();
    Read::by_ref(&mut file)
        .take(limit.saturating_add(1))
        .read_to_end(&mut bytes)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    if bytes.len() as u64 > limit || bytes.len() as u64 != metadata.len() {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(bytes)
}

fn verify_managed_file(path: &Path, mode: LogicalMode) -> Result<Metadata, CodexPluginBundleError> {
    let metadata = fs::symlink_metadata(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    verify_managed_file_with_metadata(path, &metadata, mode)?;
    Ok(metadata)
}

fn verify_managed_file_with_metadata(
    path: &Path,
    metadata: &Metadata,
    mode: LogicalMode,
) -> Result<(), CodexPluginBundleError> {
    if metadata.file_type().is_symlink() || is_reparse_point(metadata) || !metadata.is_file() {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    verify_managed_file_security(path, metadata)?;
    verify_single_link(path, metadata)?;
    verify_file_mode(metadata, mode)
}

#[cfg(unix)]
fn verify_managed_file_security(
    _path: &Path,
    metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::MetadataExt;
    if metadata.uid() != rustix::process::geteuid().as_raw() {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(())
}

#[cfg(windows)]
fn verify_managed_file_security(
    path: &Path,
    _metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    qiongli_windows_security::open_owner_only_file(path)
        .map(|_| ())
        .map_err(|_| CodexPluginBundleError::BundleDrift)
}

#[cfg(not(any(unix, windows)))]
fn verify_managed_file_security(
    _path: &Path,
    _metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

#[cfg(unix)]
fn verify_single_link(_path: &Path, metadata: &Metadata) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::MetadataExt;
    if metadata.nlink() != 1 {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(())
}

#[cfg(windows)]
fn verify_single_link(path: &Path, _metadata: &Metadata) -> Result<(), CodexPluginBundleError> {
    let file = File::open(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    let facts = qiongli_windows_security::handle_facts(&file)
        .map_err(|_| CodexPluginBundleError::BundleDrift)?;
    if facts.number_of_links != 1 {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn verify_single_link(_path: &Path, _metadata: &Metadata) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

#[cfg(unix)]
fn verify_file_mode(metadata: &Metadata, mode: LogicalMode) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::PermissionsExt;
    let expected = match mode {
        LogicalMode::Regular => 0o644,
        LogicalMode::Executable => 0o755,
    };
    if metadata.permissions().mode() & 0o777 != expected {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(())
}

#[cfg(windows)]
fn verify_file_mode(
    _metadata: &Metadata,
    _mode: LogicalMode,
) -> Result<(), CodexPluginBundleError> {
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn verify_file_mode(
    _metadata: &Metadata,
    _mode: LogicalMode,
) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

fn hash_file(path: &Path) -> Result<String, CodexPluginBundleError> {
    let mut file = File::open(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    let mut hasher = Sha256::new();
    let mut buffer = [0_u8; 64 * 1024];
    loop {
        let read = file
            .read(&mut buffer)
            .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
        if read == 0 {
            break;
        }
        hasher.update(&buffer[..read]);
    }
    Ok(encode_hex(&hasher.finalize()))
}

fn write_new_file(
    path: &Path,
    bytes: &[u8],
    mode: LogicalMode,
) -> Result<(), CodexPluginBundleError> {
    let mut file = create_private_new_file(path)?;
    file.write_all(bytes)
        .and_then(|()| file.sync_all())
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    drop(file);
    set_file_mode(path, mode)?;
    sync_file_mode(path)
}

#[cfg(unix)]
fn sync_file_mode(path: &Path) -> Result<(), CodexPluginBundleError> {
    File::open(path)
        .and_then(|file| file.sync_all())
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))
}

#[cfg(not(unix))]
fn sync_file_mode(_path: &Path) -> Result<(), CodexPluginBundleError> {
    Ok(())
}

#[cfg(unix)]
fn create_private_new_file(path: &Path) -> Result<File, CodexPluginBundleError> {
    use std::os::unix::fs::OpenOptionsExt;
    OpenOptions::new()
        .create_new(true)
        .write(true)
        .mode(0o600)
        .open(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn create_private_new_file(path: &Path) -> Result<File, CodexPluginBundleError> {
    qiongli_windows_security::create_owner_only_new_file(path).map_err(|error| {
        CodexPluginBundleError::PersistenceFailed(
            error.io_kind().unwrap_or(io::ErrorKind::PermissionDenied),
        )
    })
}

#[cfg(not(any(unix, windows)))]
fn create_private_new_file(_path: &Path) -> Result<File, CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

#[cfg(unix)]
fn set_file_mode(path: &Path, mode: LogicalMode) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::PermissionsExt;
    let bits = match mode {
        LogicalMode::Regular => 0o644,
        LogicalMode::Executable => 0o755,
    };
    fs::set_permissions(path, fs::Permissions::from_mode(bits))
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn set_file_mode(_path: &Path, _mode: LogicalMode) -> Result<(), CodexPluginBundleError> {
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn set_file_mode(_path: &Path, _mode: LogicalMode) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

#[cfg(unix)]
fn create_private_directory(path: &Path) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::DirBuilderExt;
    let mut builder = fs::DirBuilder::new();
    builder.mode(0o700);
    builder
        .create(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn create_private_directory(path: &Path) -> Result<(), CodexPluginBundleError> {
    qiongli_windows_security::create_owner_only_directory(path)
        .map(|_| ())
        .map_err(|error| {
            CodexPluginBundleError::PersistenceFailed(
                error.io_kind().unwrap_or(io::ErrorKind::PermissionDenied),
            )
        })
}

#[cfg(not(any(unix, windows)))]
fn create_private_directory(_path: &Path) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

#[cfg(unix)]
fn finalize_directory(path: &Path) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::PermissionsExt;
    fs::set_permissions(path, fs::Permissions::from_mode(0o755))
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn finalize_directory(_path: &Path) -> Result<(), CodexPluginBundleError> {
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn finalize_directory(_path: &Path) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

fn verify_directory(path: &Path, layout: BundleReadLayout) -> Result<(), CodexPluginBundleError> {
    let metadata = fs::symlink_metadata(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    if metadata.file_type().is_symlink() || is_reparse_point(&metadata) || !metadata.is_dir() {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    let canonical = verify_directory_security(path, &metadata);
    if layout == BundleReadLayout::AntigravityCache {
        // AGY preserves file bytes/modes but creates cache directories as 0700.
        // Both paths enforce ownership and reject links; source/signed readers
        // retain their canonical directory mode. No cache chmod is performed.
        canonical.or_else(|_| verify_staging_directory_security(path, &metadata))
    } else {
        canonical
    }
}

fn verify_staging_directory(path: &Path) -> Result<(), CodexPluginBundleError> {
    let metadata = fs::symlink_metadata(path)
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))?;
    if metadata.file_type().is_symlink() || is_reparse_point(&metadata) || !metadata.is_dir() {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    verify_staging_directory_security(path, &metadata)
}

#[cfg(unix)]
fn verify_staging_directory_security(
    _path: &Path,
    metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::{MetadataExt, PermissionsExt};
    if metadata.uid() != rustix::process::geteuid().as_raw()
        || metadata.permissions().mode() & 0o777 != 0o700
    {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(())
}

#[cfg(windows)]
fn verify_staging_directory_security(
    path: &Path,
    _metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    qiongli_windows_security::open_owner_only_directory(path)
        .map(|_| ())
        .map_err(|_| CodexPluginBundleError::BundleDrift)
}

#[cfg(not(any(unix, windows)))]
fn verify_staging_directory_security(
    _path: &Path,
    _metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

#[cfg(unix)]
fn verify_directory_security(
    _path: &Path,
    metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    use std::os::unix::fs::{MetadataExt, PermissionsExt};
    if metadata.uid() != rustix::process::geteuid().as_raw()
        || metadata.permissions().mode() & 0o777 != 0o755
    {
        return Err(CodexPluginBundleError::BundleDrift);
    }
    Ok(())
}

#[cfg(windows)]
fn verify_directory_security(
    path: &Path,
    _metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    qiongli_windows_security::open_owner_only_directory(path)
        .map(|_| ())
        .map_err(|_| CodexPluginBundleError::BundleDrift)
}

#[cfg(not(any(unix, windows)))]
fn verify_directory_security(
    _path: &Path,
    _metadata: &Metadata,
) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

fn revalidate_target(target: &CodexPluginBundleTarget) -> Result<(), CodexPluginBundleError> {
    let refreshed = approve_codex_plugin_bundle_target(target.path())?;
    if refreshed.authorization() != target.authorization() {
        return Err(CodexPluginBundleError::UnsafeTarget);
    }
    Ok(())
}

#[cfg(windows)]
fn validate_target_parent_security(path: &Path) -> Result<(), CodexPluginBundleError> {
    let parent = path.parent().ok_or(CodexPluginBundleError::InvalidTarget)?;
    qiongli_windows_security::open_owner_only_directory(parent)
        .map(|_| ())
        .map_err(|_| CodexPluginBundleError::UnsafeTarget)
}

#[cfg(not(windows))]
fn validate_target_parent_security(_path: &Path) -> Result<(), CodexPluginBundleError> {
    Ok(())
}

fn create_staging_directory(parent: &Path) -> Result<PathBuf, CodexPluginBundleError> {
    for _ in 0..128 {
        let path = parent.join(format!(
            ".qiongli.qiongli-codex-stage-{}-{}",
            std::process::id(),
            transaction_id()
        ));
        match create_private_directory(&path) {
            Ok(()) => return Ok(path),
            Err(CodexPluginBundleError::PersistenceFailed(io::ErrorKind::AlreadyExists)) => {}
            Err(error) => return Err(error),
        }
    }
    Err(CodexPluginBundleError::PersistenceFailed(
        io::ErrorKind::AlreadyExists,
    ))
}

fn create_removal_quarantine_path(parent: &Path) -> Result<PathBuf, CodexPluginBundleError> {
    for _ in 0..128 {
        let path = parent.join(format!(
            ".qiongli.qiongli-codex-remove-{}-{}",
            std::process::id(),
            transaction_id()
        ));
        if path_metadata(&path)?.is_none() {
            return Ok(path);
        }
    }
    Err(CodexPluginBundleError::PersistenceFailed(
        io::ErrorKind::AlreadyExists,
    ))
}

#[cfg(any(target_os = "linux", target_os = "macos"))]
fn rename_no_replace(source: &Path, destination: &Path) -> Result<(), CodexPluginBundleError> {
    rustix::fs::renameat_with(
        rustix::fs::CWD,
        source,
        rustix::fs::CWD,
        destination,
        rustix::fs::RenameFlags::NOREPLACE,
    )
    .map_err(|error| {
        let error = io::Error::from(error);
        CodexPluginBundleError::CommitFailed(error.kind())
    })
}

#[cfg(windows)]
fn rename_no_replace(source: &Path, destination: &Path) -> Result<(), CodexPluginBundleError> {
    qiongli_windows_security::move_file_write_through(source, destination, false).map_err(|error| {
        CodexPluginBundleError::CommitFailed(
            error.io_kind().unwrap_or(io::ErrorKind::PermissionDenied),
        )
    })
}

#[cfg(all(not(windows), not(any(target_os = "linux", target_os = "macos"))))]
fn rename_no_replace(_source: &Path, _destination: &Path) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

#[cfg(unix)]
fn sync_directory(path: &Path) -> Result<(), CodexPluginBundleError> {
    File::open(path)
        .and_then(|directory| directory.sync_all())
        .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn sync_directory(_path: &Path) -> Result<(), CodexPluginBundleError> {
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn sync_directory(_path: &Path) -> Result<(), CodexPluginBundleError> {
    Err(CodexPluginBundleError::UnsupportedPlatform)
}

fn path_metadata(path: &Path) -> Result<Option<Metadata>, CodexPluginBundleError> {
    match fs::symlink_metadata(path) {
        Ok(metadata) => Ok(Some(metadata)),
        Err(error) if error.kind() == io::ErrorKind::NotFound => Ok(None),
        Err(error) => Err(CodexPluginBundleError::PersistenceFailed(error.kind())),
    }
}

fn portable_relative_path(root: &Path, path: &Path) -> Result<String, CodexPluginBundleError> {
    path.strip_prefix(root)
        .ok()
        .and_then(Path::to_str)
        .map(|relative| relative.replace(std::path::MAIN_SEPARATOR, "/"))
        .ok_or(CodexPluginBundleError::BundleDrift)
}

fn canonical_json<T: Serialize>(value: &T) -> Result<Vec<u8>, CodexPluginBundleError> {
    serde_json_canonicalizer::to_vec(value).map_err(|_| CodexPluginBundleError::ReceiptInvalid)
}

fn sha256_hex(bytes: &[u8]) -> String {
    encode_hex(&Sha256::digest(bytes))
}

fn encode_hex(bytes: &[u8]) -> String {
    bytes.iter().map(|byte| format!("{byte:02x}")).collect()
}

fn is_lower_hex(value: &str, length: usize) -> bool {
    value.len() == length
        && value
            .bytes()
            .all(|byte| byte.is_ascii_digit() || (b'a'..=b'f').contains(&byte))
}

fn is_windows_device_name(component: &str) -> bool {
    let stem = component
        .split('.')
        .next()
        .unwrap_or(component)
        .to_ascii_uppercase();
    matches!(stem.as_str(), "CON" | "PRN" | "AUX" | "NUL")
        || stem
            .strip_prefix("COM")
            .or_else(|| stem.strip_prefix("LPT"))
            .is_some_and(|suffix| suffix.len() == 1 && matches!(suffix.as_bytes()[0], b'1'..=b'9'))
}

#[cfg(windows)]
fn is_reparse_point(metadata: &Metadata) -> bool {
    use std::os::windows::fs::MetadataExt;
    metadata.file_attributes() & 0x400 != 0
}

#[cfg(not(windows))]
const fn is_reparse_point(_metadata: &Metadata) -> bool {
    false
}

fn transaction_id() -> u64 {
    NEXT_TRANSACTION_ID.fetch_add(1, Ordering::Relaxed)
}

struct TargetLock {
    path: PathBuf,
    identity: Option<Handle>,
}

impl TargetLock {
    fn acquire(target: &CodexPluginBundleTarget) -> Result<Self, CodexPluginBundleError> {
        let parent = target
            .path()
            .parent()
            .ok_or(CodexPluginBundleError::InvalidTarget)?;
        let path = parent.join(".qiongli.qiongli-codex-bundle.lock");
        let mut file = match create_private_new_file(&path) {
            Ok(file) => file,
            Err(CodexPluginBundleError::PersistenceFailed(io::ErrorKind::AlreadyExists)) => {
                return Err(CodexPluginBundleError::TargetBusy);
            }
            Err(error) => return Err(error),
        };
        let setup = writeln!(file, "{}", std::process::id())
            .and_then(|()| file.sync_all())
            .map_err(|error| CodexPluginBundleError::PersistenceFailed(error.kind()));
        drop(file);
        if let Err(error) = setup {
            let _ = fs::remove_file(&path);
            return Err(error);
        }
        let identity = Handle::from_path(&path).map_err(|error| {
            let _ = fs::remove_file(&path);
            CodexPluginBundleError::PersistenceFailed(error.kind())
        })?;
        Ok(Self {
            path,
            identity: Some(identity),
        })
    }
}

impl Drop for TargetLock {
    fn drop(&mut self) {
        let still_owned = self.identity.as_ref().is_some_and(|expected| {
            Handle::from_path(&self.path).is_ok_and(|current| &current == expected)
        });
        self.identity.take();
        if still_owned {
            let _ = fs::remove_file(&self.path);
        }
    }
}

struct DirectoryCleanup {
    path: PathBuf,
    armed: bool,
}

impl DirectoryCleanup {
    const fn new(path: PathBuf) -> Self {
        Self { path, armed: true }
    }

    fn disarm(mut self) {
        self.armed = false;
    }
}

impl Drop for DirectoryCleanup {
    fn drop(&mut self) {
        if self.armed {
            let _ = fs::remove_dir_all(&self.path);
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn channel_receipts_verify_legacy_names_and_reject_mixed_identities() {
        for (schema, version, name, valid) in [
            (2, "2.0.0", "qiongli-next", true),
            (3, "2.0.0", "qiongli-next", true),
            (4, "2.0.1", "qiongli", true),
            (4, "2.1.0-alpha.1", "qiongli-next", true),
            (4, "2.1.0-beta.1", "qiongli-next", true),
            (4, "2.0.1", "qiongli-next", false),
            (4, "2.1.0-beta.1", "qiongli", false),
            (3, "2.0.0", "qiongli", false),
        ] {
            let artifact = crate::identity::local_plugin_identity(version).unwrap();
            let binary_path = binary_relative_path(artifact.os);
            let files = BTreeMap::from([
                (
                    binary_path.to_string(),
                    BundleFile {
                        mode: LogicalMode::Executable,
                        bytes: b"fixture executable".to_vec(),
                    },
                ),
                (
                    SKILL_MANIFEST_PATH.to_string(),
                    BundleFile {
                        mode: LogicalMode::Regular,
                        bytes: b"fixture skill".to_vec(),
                    },
                ),
                (
                    PLUGIN_MANIFEST_PATH.to_string(),
                    BundleFile {
                        mode: LogicalMode::Regular,
                        bytes: generate_plugin_manifest(
                            br#"{"name":"qiongli","interface":{}}"#,
                            None,
                            &artifact,
                            false,
                            name,
                        )
                        .unwrap(),
                    },
                ),
                (
                    MCP_MANIFEST_PATH.to_string(),
                    BundleFile {
                        mode: LogicalMode::Regular,
                        bytes: generate_mcp_manifest(binary_path, name).unwrap(),
                    },
                ),
                (
                    LOCAL_MARKETPLACE_PATH.to_string(),
                    BundleFile {
                        mode: LogicalMode::Regular,
                        bytes: local_marketplace_manifest(&artifact, name).unwrap(),
                    },
                ),
            ]);
            let entries = bundle_entries(&files).unwrap();
            let receipt = CodexPluginBundleReceiptV1 {
                schema_version: schema,
                package_kind: CodexPluginBundleKind::UserLocalHostFullMcp,
                artifact,
                signed_grant_payload_sha256: String::new(),
                pack_id: "fixture".into(),
                content_version: version.into(),
                source_commit: "a".repeat(40),
                profile: ProfileId::MarketplaceLite,
                mcp_profile: ProfileId::Full,
                resource_pack_sha256: "b".repeat(64),
                resource_content_root_sha256: "c".repeat(64),
                workflow_variant_sha256: None,
                context_hooks: false,
                skill_language: None,
                package_content_root_sha256: package_content_root(&entries),
                binary_path: binary_path.into(),
                binary_sha256: entry_digest(&entries, binary_path).unwrap(),
                manifest_sha256: entry_digest(&entries, PLUGIN_MANIFEST_PATH).unwrap(),
                mcp_sha256: entry_digest(&entries, MCP_MANIFEST_PATH).unwrap(),
                entries,
            };
            let root = std::env::temp_dir().join(format!(
                "qiongli-codex-channel-{}-{}",
                std::process::id(),
                transaction_id()
            ));
            create_private_directory(&root).unwrap();
            let cleanup = DirectoryCleanup::new(root.clone());
            let bytes = canonical_json(&receipt).unwrap();
            write_bundle_tree(&root, &files, &bytes).unwrap();
            let observed = verify_bundle_tree(&root);
            assert_eq!(
                observed.is_ok(),
                valid,
                "{schema} {version} {name}: {observed:?}"
            );
            if valid {
                assert_eq!(observed.unwrap().receipt().plugin_name(), name);
            }
            assert_eq!(
                fs::read(root.join(CODEX_PLUGIN_BUNDLE_RECEIPT_FILE)).unwrap(),
                bytes
            );
            drop(cleanup);
        }
    }

    #[test]
    fn workflow_wrappers_preserve_metadata_and_reject_unsafe_entries() {
        let reply_only = projected_resource_path("workflow/no-qiongli/SKILL.md").unwrap();
        assert_eq!(reply_only, "skills/no-qiongli/SKILL.md");
        validate_bundle_path(&reply_only).unwrap();
        let policy = projected_resource_path("workflow/no-qiongli/agents/openai.yaml").unwrap();
        assert_eq!(policy, "skills/no-qiongli/agents/openai.yaml");
        validate_bundle_path(&policy).unwrap();
        let mut files = BTreeMap::new();
        add_workflow_wrapper_skills(&mut files).unwrap();
        assert!(
            files.is_empty(),
            "old packs retain their original projection"
        );
        files.insert(
            format!("{SKILL_ROOT}/references/codex-workflow-wrapper.md"),
            BundleFile {
                mode: LogicalMode::Regular,
                bytes: b"---\nname: qiongli-{{workflow}}\n{{description}}\n---\n".to_vec(),
            },
        );
        let path = format!("{SKILL_ROOT}/workflows/paper-read.md");
        for source in [
            "no metadata",
            "---\ndescription: \n---\n",
            "---\ndescription: >\n---\n",
            "---\ndescription: Task\nname: injected\n---\n",
        ] {
            files.insert(
                path.clone(),
                BundleFile {
                    mode: LogicalMode::Regular,
                    bytes: source.as_bytes().to_vec(),
                },
            );
            assert_eq!(
                add_workflow_wrapper_skills(&mut files).unwrap_err(),
                CodexPluginBundleError::ProjectionInvalid
            );
        }
        files.insert(
            path,
            BundleFile {
                mode: LogicalMode::Regular,
                bytes: "---\ndescription: '论文阅读: evidence'\n---\n"
                    .as_bytes()
                    .to_vec(),
            },
        );
        add_workflow_wrapper_skills(&mut files).unwrap();
        assert_eq!(
            files["skills/qiongli-paper-read/SKILL.md"].bytes,
            "---\nname: qiongli-paper-read\ndescription: '论文阅读: evidence'\n---\n".as_bytes()
        );
        validate_bundle_path("skills/qiongli-paper-read/SKILL.md").unwrap();
        validate_bundle_path("skills/qiongli-proofread/agents/openai.yaml").unwrap();
        assert!(!files.contains_key("skills/qiongli-paper-read/agents/openai.yaml"));
        for policy in [
            r#"["paper-read","paper-read"]"#,
            r#"["paper-read","missing"]"#,
            r#"["paper-read","../bad"]"#,
            r#"["paper-read"]"#,
            "null",
        ] {
            let mut invalid = files.clone();
            invalid.remove("skills/qiongli-paper-read/SKILL.md");
            invalid.insert(
                format!("{SKILL_ROOT}/references/implicit-workflows.json"),
                BundleFile {
                    mode: LogicalMode::Regular,
                    bytes: policy.as_bytes().to_vec(),
                },
            );
            assert_eq!(
                add_workflow_wrapper_skills(&mut invalid).unwrap_err(),
                CodexPluginBundleError::ProjectionInvalid
            );
        }
        for path in [
            "skills/qiongli-../SKILL.md",
            "skills/qiongli-bad/name/SKILL.md",
            "skills/qiongli-paper-read/script.sh",
            "skills/qiongli-paper-read/agents/script.sh",
            "skills/qiongli-paper-read/nested/agents/openai.yaml",
            "skills/qiongli-/SKILL.md",
            "skills/qiongli-bad--name/SKILL.md",
            "skills/qiongli-qiongli/SKILL.md",
            "skills/no-qiongli/script.sh",
            "skills/no-qiongli/agents/script.sh",
            "skills/no-qiongli/../SKILL.md",
            "skills/no-qiongli-extra/SKILL.md",
        ] {
            assert!(
                validate_bundle_path(path).is_err(),
                "unexpected path allowed: {path}"
            );
        }
        for slug in [
            "workflow",
            "Bad",
            "-bad",
            "bad--name",
            "bad\\name",
            &"x".repeat(57),
        ] {
            assert!(!workflow_slug_is_valid(slug));
        }
    }
}
