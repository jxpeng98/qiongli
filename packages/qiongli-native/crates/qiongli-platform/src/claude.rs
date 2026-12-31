use std::fmt::{self, Debug, Display, Formatter};
#[cfg(unix)]
use std::fs::OpenOptions;
#[cfg(any(unix, windows))]
use std::fs::TryLockError;
use std::fs::{self, File, Metadata};
use std::io::{self, Read, Write};
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicU64, Ordering};
use std::time::{SystemTime, UNIX_EPOCH};

use same_file::Handle;
use serde::{Deserialize, Serialize};
use serde_json::{Value, json};
use sha2::{Digest, Sha256};

use crate::transaction::ApprovedInstallPlan;
use crate::{
    AllowedRootV1, ApprovalRequirement, ArtifactIdentityV1, CapabilityProfile, GrantMode,
    HostAction, InstallActionV1, InstallOperationV1, InstallPlanDraftV1, InstallPlanMetadataV1,
    InstallPlanV1, InstallScope, LocalSurface, LocalTargetFamily, OwnershipMarkerV1, PlanStateV1,
    ProductId, SymbolicRoot, TargetDescriptorV1, VerifiedInstallPlan, VerifiedLaunchGrant,
    observed_plan_state_sha256,
};

const HOST_FAMILY: LocalTargetFamily = LocalTargetFamily::ClaudeCodeLocal;
const HOST_SURFACE: LocalSurface = LocalSurface::CliLocal;
const HOST_ROOT: SymbolicRoot = SymbolicRoot::ClaudeMarketplaceSource;
use self::ClaudeRegistrationCommit as HostRegistrationCommit;
use self::ClaudeRegistrationLifecycleCommit as HostRegistrationLifecycleCommit;
use self::ClaudeRegistrationLifecycleReceiptV1 as HostRegistrationLifecycleReceiptV1;
use self::ClaudeRegistrationPreview as HostRegistrationPreview;
use self::ClaudeRegistrationReceiptV1 as HostRegistrationReceiptV1;
use self::ClaudeRegistrationStateV1 as HostRegistrationStateV1;
use self::ClaudeRegistrationVerification as HostRegistrationVerification;
pub use self::HOST_ADAPTER_SCHEMA_VERSION as CLAUDE_ADAPTER_SCHEMA_VERSION;
pub use self::HOST_MARKETPLACE_SYMBOLIC_PATH as CLAUDE_MARKETPLACE_SYMBOLIC_PATH;
pub use self::HOST_PLUGIN_SOURCE_MARKETPLACE_PATH as CLAUDE_PLUGIN_SOURCE_MARKETPLACE_PATH;
pub use self::HOST_PLUGIN_SOURCE_SYMBOLIC_PATH as CLAUDE_PLUGIN_SOURCE_SYMBOLIC_PATH;
pub use self::HOST_REGISTRATION_RECEIPT_SCHEMA_VERSION as CLAUDE_REGISTRATION_RECEIPT_SCHEMA_VERSION;
pub use self::HOST_REGISTRATION_STATE_SCHEMA_VERSION as CLAUDE_REGISTRATION_STATE_SCHEMA_VERSION;
pub use self::HOST_SKILLS_PLUGIN_SYMBOLIC_PATH as CLAUDE_SKILLS_PLUGIN_SYMBOLIC_PATH;
pub use self::HostAdapterError as ClaudeAdapterError;
pub use self::HostDiscoverySummaryV1 as ClaudeDiscoverySummaryV1;
pub use self::HostMarketplaceState as ClaudeMarketplaceState;
pub use self::HostRegistrationDisposition as ClaudeRegistrationDisposition;
pub use self::HostRegistrationEffect as ClaudeRegistrationEffect;
pub use self::HostRegistrationExecutor as ClaudeRegistrationExecutor;
pub use self::HostRegistrationLifecycleDisposition as ClaudeRegistrationLifecycleDisposition;
pub use self::HostRegistrationLifecycleKind as ClaudeRegistrationLifecycleKind;
pub use self::HostRegistrationState as ClaudeRegistrationState;
pub use self::HostSkillsPluginState as ClaudeSkillsPluginState;
pub use self::HostSourceState as ClaudeSourceState;
pub use self::HostUserTarget as ClaudeUserTarget;
pub use self::discover_host_user as discover_claude_user;
pub use self::discover_host_user_with_config as discover_claude_user_with_config;
pub(crate) use self::prepare_host_plugin_source_target as prepare_claude_plugin_source_target;
pub use self::preview_host_registration as preview_claude_registration;
use crate::ClaudePluginBundleTarget as BundleTarget;
use crate::approve_claude_plugin_bundle_target as approve_host_plugin_bundle_target;
use crate::verify_claude_plugin_bundle as verify_host_plugin_bundle;

include!("host_adapter.rs");

registration_records!(
    ClaudeRegistrationReceiptV1,
    ClaudeRegistrationLifecycleReceiptV1,
    ClaudeRegistrationCommit,
    ClaudeRegistrationLifecycleCommit,
    ClaudeRegistrationVerification,
    ClaudeRegistrationPreview,
    ClaudeRegistrationStateV1
);

pub const HOST_MARKETPLACE_SYMBOLIC_PATH: &str =
    "<user-home>/.qiongli/plugins/claude-code/qiongli-local/.claude-plugin/marketplace.json";

pub const HOST_PLUGIN_SOURCE_SYMBOLIC_PATH: &str =
    "<user-home>/.qiongli/plugins/claude-code/qiongli-local/plugins/qiongli-next";

pub const HOST_PLUGIN_SOURCE_MARKETPLACE_PATH: &str = "./plugins/qiongli-next";

pub const HOST_SKILLS_PLUGIN_SYMBOLIC_PATH: &str = "<claude-config>/skills/qiongli-next";

const MARKETPLACE_RELATIVE_PATH: [&str; 6] = [
    ".qiongli",
    "plugins",
    "claude-code",
    "qiongli-local",
    ".claude-plugin",
    "marketplace.json",
];

const STATE_ROOT_RELATIVE_PATH: [&str; 5] = [".qiongli", "v2", "integrations", "claude-code", ""];

const MARKETPLACE_ROOT_RELATIVE_PATH: [&str; 3] = [".qiongli", "plugins", "claude-code"];

const PLUGIN_SOURCE_RELATIVE_PATH: [&str; 3] = ["qiongli-local", "plugins", "qiongli-next"];

const INSTALL_ID: &str = "qiongli-next-claude-code-user";

const ROOT_ID: &str = "claude-marketplace-source";

const SOURCE_ID: &str = "qiongli-local";

const OPERATION_ID: &str = "claude-register-qiongli-next";

const STATE_FILE_NAME: &str = ".qiongli-next-claude-registration.json";

const JOURNAL_FILE_NAME: &str = ".qiongli-next-claude-registration-journal.json";

const LOCK_FILE_NAME: &str = ".qiongli-next-claude-registration.lock";

#[derive(Clone, Copy, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(rename_all = "kebab-case")]
pub enum HostSkillsPluginState {
    Missing,
    Ready,
    Conflict,
}

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
pub struct HostDiscoverySummaryV1 {
    pub schema_version: u32,
    pub skills_plugin_path: &'static str,
    pub skills_plugin: HostSkillsPluginState,
    pub marketplace_path: &'static str,
    pub plugin_source_path: &'static str,
    pub marketplace_source: &'static str,
    pub source: HostSourceState,
    pub marketplace: HostMarketplaceState,
    pub registration: HostRegistrationState,
}

impl HostAdapterError {
    #[must_use]
    pub const fn reason_code(self) -> &'static str {
        match self {
            Self::UnsupportedPlatform => "claude-adapter-platform-unsupported",
            Self::HomeUnavailable => "claude-home-unavailable",
            Self::UnsafePath => "claude-adapter-path-unsafe",
            Self::SourceMissing => "claude-plugin-source-missing",
            Self::SourceInvalid => "claude-plugin-source-invalid",
            Self::MarketplaceInvalid => "claude-marketplace-invalid",
            Self::DocumentTooLarge => "claude-adapter-document-too-large",
            Self::RegistrationConflict => "claude-registration-conflict",
            Self::RegistrationDrift => "claude-registration-drift",
            Self::RecoveryRequired => "claude-registration-recovery-required",
            Self::InvalidPlan => "claude-registration-plan-invalid",
            Self::InvalidApproval => "claude-registration-approval-invalid",
            Self::PlanExpired => "claude-registration-plan-expired",
            Self::ReceiptMissing => "claude-registration-receipt-missing",
            Self::ReceiptInvalid => "claude-registration-receipt-invalid",
            Self::LockBusy => "claude-registration-busy",
            Self::ObservedStateMismatch => "claude-registration-observed-state-mismatch",
            Self::PersistenceFailed(_) => "claude-registration-persistence-failed",
            Self::RollbackFailed => "claude-registration-rollback-failed",
        }
    }
}

impl Debug for HostUserTarget {
    fn fmt(&self, formatter: &mut Formatter<'_>) -> fmt::Result {
        formatter
            .debug_struct("ClaudeUserTarget")
            .field("skills_plugin_path", &HOST_SKILLS_PLUGIN_SYMBOLIC_PATH)
            .field("marketplace_path", &HOST_MARKETPLACE_SYMBOLIC_PATH)
            .field("plugin_source", &HOST_PLUGIN_SOURCE_SYMBOLIC_PATH)
            .field("summary", &self.summary)
            .finish()
    }
}

pub fn discover_host_user(home: impl AsRef<Path>) -> Result<HostUserTarget, HostAdapterError> {
    let home = home.as_ref();
    discover_host_user_with_config(home, home.join(".claude"))
}

pub fn discover_host_user_with_config(
    home: impl AsRef<Path>,
    host_config_root: impl AsRef<Path>,
) -> Result<HostUserTarget, HostAdapterError> {
    let home = home.as_ref();
    let host_config_root = host_config_root.as_ref();
    validate_home(home)?;
    if !host_config_root.is_absolute() || has_lexical_traversal(host_config_root) {
        return Err(HostAdapterError::UnsafePath);
    }
    let skills_plugin = discover_skills_plugin(host_config_root)?;
    let marketplace_path = marketplace_path(home);
    let state_root = state_root_path(home);
    let plugin_source = plugin_source_path(home);

    // Claude's existing marketplace is client-observable content and may predate
    // Qiongli 2. Safe owner-controlled 0755 directories are valid for read-only
    // discovery; Qiongli 2 transaction state has its own owner-private root.
    validate_optional_directory_chain(home, &[".qiongli", "plugins", "claude-code"], false)?;
    validate_optional_directory_chain(
        home,
        &[".qiongli", "plugins", "claude-code", "qiongli-local"],
        false,
    )?;
    validate_optional_directory_chain(
        home,
        &[".qiongli", "v2", "integrations", "claude-code"],
        true,
    )?;
    let marketplace = read_marketplace(&marketplace_path)?;
    let marketplace_state = if marketplace.present {
        HostMarketplaceState::Ready
    } else {
        HostMarketplaceState::Missing
    };

    let state_root_exists = path_exists(&state_root)?;
    if state_root_exists {
        validate_directory(&state_root, true)?;
    }
    let source = if path_exists(&plugin_source)? {
        Some(validate_plugin_source(&plugin_source)?)
    } else {
        None
    };
    let source_state = if source.is_some() {
        HostSourceState::Ready
    } else {
        HostSourceState::Missing
    };

    let registration_state = if state_root_exists {
        load_registration_state(&state_root)?
    } else {
        None
    };
    let recovery = state_root_exists && path_exists(&state_root.join(JOURNAL_FILE_NAME))?;
    let registration = classify_registration(
        &marketplace.document,
        source.as_ref(),
        registration_state.as_ref(),
        recovery,
    )?;

    Ok(HostUserTarget {
        home: home.to_path_buf(),
        marketplace_path,
        state_root,
        marketplace,
        source,
        registration_state,
        summary: HostDiscoverySummaryV1 {
            schema_version: HOST_ADAPTER_SCHEMA_VERSION,
            skills_plugin_path: HOST_SKILLS_PLUGIN_SYMBOLIC_PATH,
            skills_plugin,
            marketplace_path: HOST_MARKETPLACE_SYMBOLIC_PATH,
            plugin_source_path: HOST_PLUGIN_SOURCE_SYMBOLIC_PATH,
            marketplace_source: HOST_PLUGIN_SOURCE_MARKETPLACE_PATH,
            source: source_state,
            marketplace: marketplace_state,
            registration,
        },
    })
}

pub(crate) fn prepare_host_plugin_source_target(
    home: impl AsRef<Path>,
) -> Result<BundleTarget, HostAdapterError> {
    let home = home.as_ref();
    validate_home(home)?;
    let qiongli_root = home.join(".qiongli");
    ensure_private_directory(&qiongli_root)?;
    let plugin_root = qiongli_root.join("plugins");
    ensure_private_directory(&plugin_root)?;
    let client_plugin_root = plugin_root.join("claude-code");
    ensure_private_directory(&client_plugin_root)?;
    let marketplace_root = client_plugin_root.join("qiongli-local");
    ensure_private_directory(&marketplace_root)?;
    let marketplace_plugins = marketplace_root.join("plugins");
    ensure_private_directory(&marketplace_plugins)?;

    prepare_host_state_root(home)?;
    approve_host_plugin_bundle_target(marketplace_plugins.join(PLUGIN_SOURCE_LEAF))
        .map_err(|_| HostAdapterError::UnsafePath)
}

fn prepare_host_state_root(home: &Path) -> Result<(), HostAdapterError> {
    validate_home(home)?;
    let qiongli_root = home.join(".qiongli");
    ensure_private_directory(&qiongli_root)?;
    let v2_root = qiongli_root.join("v2");
    ensure_private_directory(&v2_root)?;
    let integrations_root = v2_root.join("integrations");
    ensure_private_directory(&integrations_root)?;
    ensure_owner_private_directory(&integrations_root.join("claude-code"))
}

fn discover_skills_plugin(
    host_config_root: &Path,
) -> Result<HostSkillsPluginState, HostAdapterError> {
    if !path_exists(host_config_root)? {
        return Ok(HostSkillsPluginState::Missing);
    }
    validate_directory(host_config_root, false)?;
    let skills_root = host_config_root.join("skills");
    if !path_exists(&skills_root)? {
        return Ok(HostSkillsPluginState::Missing);
    }
    if validate_directory(&skills_root, false).is_err() {
        return Ok(HostSkillsPluginState::Conflict);
    }
    let plugin = skills_root.join("qiongli-next");
    if !path_exists(&plugin)? {
        return Ok(HostSkillsPluginState::Missing);
    }
    let target = match approve_host_plugin_bundle_target(&plugin) {
        Ok(target) => target,
        Err(_) => return Ok(HostSkillsPluginState::Conflict),
    };
    match verify_host_plugin_bundle(&target) {
        Ok(_) => Ok(HostSkillsPluginState::Ready),
        Err(_) => Ok(HostSkillsPluginState::Conflict),
    }
}

fn marketplace_entry() -> Value {
    json!({
        "name": "qiongli-next",
        "source": HOST_PLUGIN_SOURCE_MARKETPLACE_PATH
    })
}

fn default_marketplace() -> Value {
    json!({
        "name": "qiongli-local",
        "description": "Local Qiongli-managed Claude Code plugins.",
        "owner": { "name": "Qiongli" },
        "plugins": []
    })
}

fn validate_marketplace_document(document: &Value) -> Result<(), HostAdapterError> {
    let object = document
        .as_object()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    if object.get("name").and_then(Value::as_str) != Some("qiongli-local")
        || object
            .get("plugins")
            .is_none_or(|plugins| !plugins.is_array())
    {
        return Err(HostAdapterError::MarketplaceInvalid);
    }
    if qiongli_entries(document)?.len() > 1 {
        return Err(HostAdapterError::RegistrationConflict);
    }
    Ok(())
}

fn insert_marketplace_entry(document: &Value) -> Result<Value, HostAdapterError> {
    if !qiongli_entries(document)?.is_empty() {
        return Err(HostAdapterError::RegistrationConflict);
    }
    let mut object = document
        .as_object()
        .cloned()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    object
        .entry("name")
        .or_insert_with(|| Value::String("qiongli-local".to_string()));
    object
        .entry("description")
        .or_insert_with(|| Value::String("Local Qiongli-managed Claude Code plugins.".to_string()));
    object
        .entry("owner")
        .or_insert_with(|| json!({ "name": "Qiongli" }));
    let plugins = object
        .entry("plugins")
        .or_insert_with(|| Value::Array(Vec::new()))
        .as_array_mut()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    plugins.push(marketplace_entry());
    Ok(Value::Object(object))
}

fn prepare_marketplace_parent(path: &Path) -> Result<(), HostAdapterError> {
    let metadata_root = path.parent().ok_or(HostAdapterError::UnsafePath)?;
    let marketplace_root = metadata_root.parent().ok_or(HostAdapterError::UnsafePath)?;
    validate_directory(marketplace_root, false)?;
    ensure_private_directory(metadata_root)?;
    Ok(())
}

fn plugin_source_path(home: &Path) -> PathBuf {
    PLUGIN_SOURCE_RELATIVE_PATH
        .iter()
        .fold(marketplace_root_path(home), |path, component| {
            path.join(component)
        })
}

fn marketplace_root_path(home: &Path) -> PathBuf {
    MARKETPLACE_ROOT_RELATIVE_PATH
        .iter()
        .fold(home.to_path_buf(), |path, component| path.join(component))
}

fn transaction_id() -> String {
    let nanos = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map_or(0, |duration| duration.as_nanos());
    let counter = NEXT_TRANSACTION_ID.fetch_add(1, Ordering::Relaxed);
    format!("claude-{}-{nanos}-{counter}", std::process::id())
}
#[cfg(test)]
mod tests {
    use std::sync::OnceLock;

    use ed25519_dalek::{Signer, SigningKey};
    use qiongli_content::{
        BuiltResourcePack, CompatibleProduct, ResourcePackBuildMetadata, build_resource_pack,
        collect_canonical_sources, load_resource_pack,
    };

    use super::*;
    use crate::{
        Architecture, GrantMode, GrantSignatureV1, GrantVerificationContext, InstallerKind,
        IntegrationScope, LaunchGrantV1, OperatingSystem, ReleaseChannel, SignatureAlgorithm,
        SignedLaunchGrantV1, TrustedPublicKey, approve_claude_plugin_bundle_target,
        approve_install_plan, compose_claude_plugin_bundle, launch_grant_signing_bytes,
    };

    const TEST_SCOPE: IntegrationScope = IntegrationScope::ClaudeCodeLocal;
    const TEST_KEY: &str = "claude-test-key";
    const PACK_SOURCE: &str = "../../target/qiongli-platform-claude-pack-source";
    const MANIFEST_TEMPLATE: &[u8] =
        br#"{"name":"qiongli","version":"2.0.0-alpha.1","skills":"./"}"#;

    include!("host_adapter_tests.rs");

    const PLUGIN_MANIFEST_RELATIVE_PATH: &str = ".claude-plugin/plugin.json";

    const TEST_BINARY_BYTES: &[u8] = b"qiongli native Claude fixture\n";

    impl Fixture {
        fn empty(name: &str) -> Self {
            let base = PathBuf::from(env!("CARGO_MANIFEST_DIR"))
                .join("../../target/qiongli-platform-claude-tests");
            fs::create_dir_all(&base).expect("Claude test base must exist");
            let requested = base.join(format!(
                "{name}-{}-{}",
                std::process::id(),
                NEXT_FIXTURE.fetch_add(1, Ordering::Relaxed)
            ));
            fs::create_dir(&requested).expect("Claude test container must exist");
            let container = fs::canonicalize(requested).expect("test container must canonicalize");
            let home = container.join("home");
            create_private_test_directory(&home);
            Self { container, home }
        }

        fn with_source(name: &str) -> Self {
            let fixture = Self::empty(name);
            let qiongli = fixture.home.join(".qiongli");
            create_private_test_directory(&qiongli);
            let plugins = qiongli.join("plugins");
            create_private_test_directory(&plugins);
            let host = plugins.join("claude-code");
            create_private_test_directory(&host);
            let marketplace = host.join("qiongli-local");
            create_private_test_directory(&marketplace);
            let marketplace_plugins = marketplace.join("plugins");
            create_private_test_directory(&marketplace_plugins);
            let v2 = qiongli.join("v2");
            create_private_test_directory(&v2);
            let integrations = v2.join("integrations");
            create_private_test_directory(&integrations);
            create_private_test_directory(&integrations.join("claude-code"));
            let source = marketplace_plugins.join("qiongli-next");
            let binary = fixture.container.join("qiongli-claude-fixture-binary");
            fs::write(&binary, TEST_BINARY_BYTES).expect("Claude test binary must write");
            set_test_executable_mode(&binary);
            let artifact = test_artifact();
            let (verified_grant, _) = verified_test_grant(&artifact);
            let target = approve_claude_plugin_bundle_target(&source)
                .expect("Claude test bundle target must approve");
            compose_claude_plugin_bundle(test_pack(), &verified_grant, &binary, &target)
                .expect("Claude test plugin bundle must compose");
            fixture
        }

        fn marketplace(&self) -> Value {
            read_marketplace(&marketplace_path(&self.home))
                .expect("test marketplace must read")
                .document
        }

        fn write_marketplace(&self, document: &Value) {
            let path = marketplace_path(&self.home);
            prepare_marketplace_parent(&path).expect("marketplace parent must prepare");
            let replace = path_exists(&path).expect("marketplace path must inspect");
            write_marketplace_document(&path, document, "test-write", replace)
                .expect("test marketplace must write");
        }

        fn plan(
            &self,
        ) -> (
            VerifiedInstallPlan,
            ApprovedInstallPlan,
            HostRegistrationExecutor,
        ) {
            let artifact = test_artifact();
            let binary_digest = test_binary_digest();
            let (verified_grant, trusted) = verified_test_grant(&artifact);
            let context = GrantVerificationContext {
                now_unix: NOW,
                minimum_generation: 9,
                expected_artifact: &artifact,
                binary_sha256: &binary_digest,
                resource_pack_sha256: test_pack().pack_sha256(),
                requested_mode: GrantMode::FullMcp,
                requested_scope: TEST_SCOPE,
            };
            let target = discover_host_user(&self.home).expect("Claude target must discover");
            let executor = HostRegistrationExecutor::new(target.clone());
            let preview = preview_host_registration(
                &target,
                InstallPlanMetadataV1 {
                    plan_id: "r3c-claude-test".to_string(),
                    created_at_unix: NOW,
                    expires_at_unix: NOW + 600,
                },
                &verified_grant,
            )
            .expect("Claude plan must preview");
            let verified = preview
                .plan
                .verify(std::slice::from_ref(&trusted), &context)
                .expect("Claude plan must verify");
            let approval = approve_install_plan(&verified, &EXACT_APPROVALS, NOW)
                .expect("Claude plan must approve");
            (verified, approval, executor)
        }
    }

    #[cfg(unix)]
    fn set_test_executable_mode(path: &Path) {
        use std::os::unix::fs::PermissionsExt;
        fs::set_permissions(path, fs::Permissions::from_mode(0o700))
            .expect("Claude test binary must be executable");
    }

    #[test]
    fn discovery_is_read_only_and_redacted() {
        let fixture = Fixture::empty("discovery");
        let target = discover_host_user(&fixture.home).expect("empty target must discover");
        assert_eq!(target.summary.skills_plugin, HostSkillsPluginState::Missing);
        assert_eq!(target.summary.source, HostSourceState::Missing);
        assert_eq!(target.summary.marketplace, HostMarketplaceState::Missing);
        assert_eq!(target.summary.registration, HostRegistrationState::Absent);
        assert!(!fixture.home.join(".qiongli").exists());
        let rendered = format!("{target:?}");
        assert!(!rendered.contains(fixture.home.to_string_lossy().as_ref()));
        let summary = serde_json::to_string(target.summary()).unwrap();
        assert!(!summary.contains(fixture.home.to_string_lossy().as_ref()));
    }

    #[test]
    fn skills_directory_discovery_requires_an_exact_verified_bundle() {
        let fixture = Fixture::empty("skills-directory");
        let host_config = fixture.home.join(".claude");
        create_private_test_directory(&host_config);
        let skills = host_config.join("skills");
        create_private_test_directory(&skills);
        let plugin = skills.join("qiongli-next");
        let binary = fixture.container.join("qiongli-claude-skills-binary");
        fs::write(&binary, TEST_BINARY_BYTES).unwrap();
        set_test_executable_mode(&binary);
        let artifact = test_artifact();
        let (grant, _) = verified_test_grant(&artifact);
        let target = approve_claude_plugin_bundle_target(&plugin).unwrap();
        compose_claude_plugin_bundle(test_pack(), &grant, &binary, &target).unwrap();

        let discovered = discover_host_user_with_config(&fixture.home, &host_config).unwrap();
        assert_eq!(
            discovered.summary.skills_plugin,
            HostSkillsPluginState::Ready
        );
        fs::write(plugin.join(PLUGIN_MANIFEST_RELATIVE_PATH), b"{}").unwrap();
        let drifted = discover_host_user_with_config(&fixture.home, &host_config).unwrap();
        assert_eq!(
            drifted.summary.skills_plugin,
            HostSkillsPluginState::Conflict
        );
    }

    #[test]
    fn legacy_marketplace_is_upgraded_without_removing_the_legacy_entry() {
        let fixture = Fixture::with_source("legacy-marketplace");
        fixture.write_marketplace(&json!({
            "name": "qiongli-local",
            "preserve": {"user": true},
            "plugins": [{
                "name": "qiongli",
                "version": "1.19.0-beta.1",
                "source": "./plugins/qiongli"
            }]
        }));

        let discovered = discover_host_user(&fixture.home).unwrap();
        assert_eq!(discovered.summary.marketplace, HostMarketplaceState::Ready);
        assert_eq!(
            discovered.summary.registration,
            HostRegistrationState::Absent
        );

        let (plan, approval, executor) = fixture.plan();
        executor.apply(&plan, &approval, NOW + 1).unwrap();
        let installed = fixture.marketplace();
        assert_eq!(installed["owner"]["name"], "Qiongli");
        assert_eq!(installed["preserve"]["user"], true);
        assert_eq!(installed["plugins"].as_array().unwrap().len(), 2);
        assert!(
            installed["plugins"]
                .as_array()
                .unwrap()
                .iter()
                .any(|entry| entry["name"] == "qiongli")
        );
        assert!(
            installed["plugins"]
                .as_array()
                .unwrap()
                .iter()
                .any(|entry| entry["name"] == "qiongli-next")
        );

        executor.remove(NOW + 2).unwrap();
        let removed = fixture.marketplace();
        assert_eq!(removed["plugins"].as_array().unwrap().len(), 1);
        assert_eq!(removed["plugins"][0]["name"], "qiongli");
        assert_eq!(removed["preserve"]["user"], true);
    }

    #[test]
    fn preview_apply_verify_replay_and_remove_preserve_unrelated_entries() {
        let fixture = Fixture::with_source("lifecycle");
        fixture.write_marketplace(&json!({
            "name": "qiongli-local",
            "description": "Custom local marketplace.",
            "owner": {"name": "Qiongli", "team": "research"},
            "custom": {"keep": true},
            "plugins": [{
                "name": "other",
                "source": "./plugins/other"
            }]
        }));
        let (plan, approval, executor) = fixture.plan();
        let applied = executor.apply(&plan, &approval, NOW + 1).unwrap();
        assert_eq!(applied.disposition, HostRegistrationDisposition::Registered);
        assert!(!applied.cleanup_required);
        assert_eq!(executor.verify().unwrap().receipt, applied.receipt);
        let replay = executor.apply(&plan, &approval, NOW + 2).unwrap();
        assert_eq!(
            replay.disposition,
            HostRegistrationDisposition::AlreadyRegistered
        );
        let document = fixture.marketplace();
        assert_eq!(document["custom"]["keep"], true);
        assert_eq!(document["owner"]["team"], "research");
        assert_eq!(document["plugins"].as_array().unwrap().len(), 2);

        let removed = executor.remove(NOW + 3).unwrap();
        assert_eq!(
            removed.disposition,
            HostRegistrationLifecycleDisposition::Removed
        );
        let after = fixture.marketplace();
        assert_eq!(after["plugins"].as_array().unwrap().len(), 1);
        assert_eq!(after["plugins"][0]["name"], "other");
        assert_eq!(after["custom"]["keep"], true);
        assert_eq!(
            executor.remove(NOW + 4).unwrap().disposition,
            HostRegistrationLifecycleDisposition::AlreadyRemoved
        );
    }

    #[test]
    fn conflict_drift_and_recovery_states_fail_closed() {
        let conflict = Fixture::with_source("conflict");
        conflict.write_marketplace(&json!({
            "name": "qiongli-local",
            "owner": {"name": "Qiongli"},
            "plugins": [{
                "name": "qiongli-next",
                "source": "./someone-else"
            }]
        }));
        let target = discover_host_user(&conflict.home).unwrap();
        assert_eq!(target.summary.registration, HostRegistrationState::Conflict);

        let drift = Fixture::with_source("drift");
        let (plan, approval, executor) = drift.plan();
        executor.apply(&plan, &approval, NOW + 1).unwrap();
        let mut document = drift.marketplace();
        let entry = document["plugins"]
            .as_array_mut()
            .unwrap()
            .iter_mut()
            .find(|entry| entry["name"] == "qiongli-next")
            .unwrap();
        entry["source"] = Value::String("./changed".to_string());
        drift.write_marketplace(&document);
        assert_eq!(
            executor.verify().unwrap_err(),
            HostAdapterError::RegistrationDrift
        );

        let recovery = Fixture::with_source("recovery");
        let journal_path = state_root_path(&recovery.home).join(JOURNAL_FILE_NAME);
        let mut journal = create_private_new_file(&journal_path).unwrap();
        write_sync_file(&mut journal, b"pending").unwrap();
        drop(journal);
        assert_eq!(
            discover_host_user(&recovery.home)
                .unwrap()
                .summary
                .registration,
            HostRegistrationState::RecoveryRequired
        );
    }

    #[test]
    fn source_drift_and_oversized_marketplace_are_rejected() {
        let drift = Fixture::with_source("source-drift");
        fs::write(
            plugin_source_path(&drift.home).join(PLUGIN_MANIFEST_RELATIVE_PATH),
            b"{}",
        )
        .unwrap();
        assert_eq!(
            discover_host_user(&drift.home).unwrap_err(),
            HostAdapterError::SourceInvalid
        );

        let oversized = Fixture::with_source("oversized");
        let path = marketplace_path(&oversized.home);
        prepare_marketplace_parent(&path).unwrap();
        let file = create_private_new_file(&path).unwrap();
        file.set_len(MAX_DOCUMENT_BYTES + 1).unwrap();
        drop(file);
        assert_eq!(
            discover_host_user(&oversized.home).unwrap_err(),
            HostAdapterError::DocumentTooLarge
        );
    }

    #[cfg(not(any(unix, windows)))]
    fn create_private_test_directory(_path: &Path) {
        panic!("Claude adapter tests require Unix or Windows");
    }
}
