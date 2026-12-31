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

const HOST_FAMILY: LocalTargetFamily = LocalTargetFamily::CodexLocal;
const HOST_SURFACE: LocalSurface = LocalSurface::DesktopLocal;
const HOST_ROOT: SymbolicRoot = SymbolicRoot::CodexPersonalMarketplace;
use self::CodexRegistrationCommit as HostRegistrationCommit;
use self::CodexRegistrationLifecycleCommit as HostRegistrationLifecycleCommit;
use self::CodexRegistrationLifecycleReceiptV1 as HostRegistrationLifecycleReceiptV1;
use self::CodexRegistrationPreview as HostRegistrationPreview;
use self::CodexRegistrationReceiptV1 as HostRegistrationReceiptV1;
use self::CodexRegistrationStateV1 as HostRegistrationStateV1;
use self::CodexRegistrationVerification as HostRegistrationVerification;
pub use self::HOST_ADAPTER_SCHEMA_VERSION as CODEX_ADAPTER_SCHEMA_VERSION;
pub use self::HOST_MARKETPLACE_SYMBOLIC_PATH as CODEX_MARKETPLACE_SYMBOLIC_PATH;
pub use self::HOST_PLUGIN_SOURCE_MARKETPLACE_PATH as CODEX_PLUGIN_SOURCE_MARKETPLACE_PATH;
pub use self::HOST_PLUGIN_SOURCE_SYMBOLIC_PATH as CODEX_PLUGIN_SOURCE_SYMBOLIC_PATH;
pub use self::HOST_REGISTRATION_RECEIPT_SCHEMA_VERSION as CODEX_REGISTRATION_RECEIPT_SCHEMA_VERSION;
pub use self::HOST_REGISTRATION_STATE_SCHEMA_VERSION as CODEX_REGISTRATION_STATE_SCHEMA_VERSION;
pub use self::HostAdapterError as CodexAdapterError;
pub use self::HostDiscoverySummaryV1 as CodexDiscoverySummaryV1;
pub use self::HostMarketplaceState as CodexMarketplaceState;
pub use self::HostRegistrationDisposition as CodexRegistrationDisposition;
pub use self::HostRegistrationEffect as CodexRegistrationEffect;
pub use self::HostRegistrationExecutor as CodexRegistrationExecutor;
pub use self::HostRegistrationLifecycleDisposition as CodexRegistrationLifecycleDisposition;
pub use self::HostRegistrationLifecycleKind as CodexRegistrationLifecycleKind;
pub use self::HostRegistrationState as CodexRegistrationState;
pub use self::HostSourceState as CodexSourceState;
pub use self::HostUserTarget as CodexUserTarget;
pub use self::discover_host_user as discover_codex_user;
pub(crate) use self::prepare_host_plugin_source_target as prepare_codex_plugin_source_target;
pub use self::preview_host_registration as preview_codex_registration;
use crate::CodexPluginBundleTarget as BundleTarget;
use crate::approve_codex_plugin_bundle_target as approve_host_plugin_bundle_target;
use crate::verify_codex_plugin_bundle as verify_host_plugin_bundle;

include!("host_adapter.rs");

registration_records!(
    CodexRegistrationReceiptV1,
    CodexRegistrationLifecycleReceiptV1,
    CodexRegistrationCommit,
    CodexRegistrationLifecycleCommit,
    CodexRegistrationVerification,
    CodexRegistrationPreview,
    CodexRegistrationStateV1
);

pub const HOST_MARKETPLACE_SYMBOLIC_PATH: &str = "<user-home>/.agents/plugins/marketplace.json";

pub const HOST_PLUGIN_SOURCE_SYMBOLIC_PATH: &str =
    "<user-home>/.qiongli/plugins/codex/qiongli-next";

pub const HOST_PLUGIN_SOURCE_MARKETPLACE_PATH: &str = "./.qiongli/plugins/codex/qiongli-next";

const MARKETPLACE_RELATIVE_PATH: [&str; 3] = [".agents", "plugins", "marketplace.json"];

const STATE_ROOT_RELATIVE_PATH: [&str; 4] = [".qiongli", "plugins", "codex", ""];

const INSTALL_ID: &str = "qiongli-next-codex-user";

const ROOT_ID: &str = "codex-personal-marketplace";

const SOURCE_ID: &str = "qiongli-next-local";

const OPERATION_ID: &str = "codex-register-qiongli-next";

const STATE_FILE_NAME: &str = ".qiongli-next-codex-registration.json";

const JOURNAL_FILE_NAME: &str = ".qiongli-next-codex-registration-journal.json";

const LOCK_FILE_NAME: &str = ".qiongli-next-codex-registration.lock";

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
pub struct HostDiscoverySummaryV1 {
    pub schema_version: u32,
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
            Self::UnsupportedPlatform => "codex-adapter-platform-unsupported",
            Self::HomeUnavailable => "codex-home-unavailable",
            Self::UnsafePath => "codex-adapter-path-unsafe",
            Self::SourceMissing => "codex-plugin-source-missing",
            Self::SourceInvalid => "codex-plugin-source-invalid",
            Self::MarketplaceInvalid => "codex-marketplace-invalid",
            Self::DocumentTooLarge => "codex-adapter-document-too-large",
            Self::RegistrationConflict => "codex-registration-conflict",
            Self::RegistrationDrift => "codex-registration-drift",
            Self::RecoveryRequired => "codex-registration-recovery-required",
            Self::InvalidPlan => "codex-registration-plan-invalid",
            Self::InvalidApproval => "codex-registration-approval-invalid",
            Self::PlanExpired => "codex-registration-plan-expired",
            Self::ReceiptMissing => "codex-registration-receipt-missing",
            Self::ReceiptInvalid => "codex-registration-receipt-invalid",
            Self::LockBusy => "codex-registration-busy",
            Self::ObservedStateMismatch => "codex-registration-observed-state-mismatch",
            Self::PersistenceFailed(_) => "codex-registration-persistence-failed",
            Self::RollbackFailed => "codex-registration-rollback-failed",
        }
    }
}

impl Debug for HostUserTarget {
    fn fmt(&self, formatter: &mut Formatter<'_>) -> fmt::Result {
        formatter
            .debug_struct("CodexUserTarget")
            .field("marketplace_path", &HOST_MARKETPLACE_SYMBOLIC_PATH)
            .field("plugin_source", &HOST_PLUGIN_SOURCE_SYMBOLIC_PATH)
            .field("summary", &self.summary)
            .finish()
    }
}

pub fn discover_host_user(home: impl AsRef<Path>) -> Result<HostUserTarget, HostAdapterError> {
    let home = home.as_ref();
    validate_home(home)?;
    let marketplace_path = marketplace_path(home);
    let state_root = state_root_path(home);
    let plugin_source = state_root.join(PLUGIN_SOURCE_LEAF);

    validate_optional_directory_chain(home, &[".agents", "plugins"], false)?;
    validate_optional_directory_chain(home, &[".qiongli", "plugins", "codex"], true)?;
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
        if !state_root_exists {
            return Err(HostAdapterError::UnsafePath);
        }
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
    let state_root = plugin_root.join("codex");
    ensure_owner_private_directory(&state_root)?;
    approve_host_plugin_bundle_target(state_root.join(PLUGIN_SOURCE_LEAF))
        .map_err(|_| HostAdapterError::UnsafePath)
}

fn marketplace_entry() -> Value {
    json!({
        "name": "qiongli-next",
        "source": {
            "source": "local",
            "path": HOST_PLUGIN_SOURCE_MARKETPLACE_PATH
        },
        "policy": {
            "installation": "AVAILABLE",
            "authentication": "ON_INSTALL"
        },
        "category": "Education"
    })
}

fn default_marketplace() -> Value {
    json!({
        "name": "personal",
        "interface": { "displayName": "Personal" },
        "plugins": []
    })
}

fn validate_marketplace_document(document: &Value) -> Result<(), HostAdapterError> {
    let object = document
        .as_object()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    if object
        .get("plugins")
        .is_some_and(|plugins| !plugins.is_array())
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
        .or_insert_with(|| Value::String("personal".to_string()));
    object.entry("interface").or_insert_with(|| {
        json!({
            "displayName": "Personal"
        })
    });
    let plugins = object
        .entry("plugins")
        .or_insert_with(|| Value::Array(Vec::new()))
        .as_array_mut()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    plugins.push(marketplace_entry());
    Ok(Value::Object(object))
}

fn prepare_marketplace_parent(path: &Path) -> Result<(), HostAdapterError> {
    let home = path
        .parent()
        .and_then(Path::parent)
        .and_then(Path::parent)
        .ok_or(HostAdapterError::UnsafePath)?;
    validate_home(home)?;
    let agents = home.join(".agents");
    ensure_private_directory(&agents)?;
    let plugins = agents.join("plugins");
    ensure_private_directory(&plugins)?;
    Ok(())
}

fn transaction_id() -> String {
    let nanos = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map_or(0, |duration| duration.as_nanos());
    let counter = NEXT_TRANSACTION_ID.fetch_add(1, Ordering::Relaxed);
    format!("codex-{}-{nanos}-{counter}", std::process::id())
}

fn prepare_host_state_root(_home: &Path) -> Result<(), HostAdapterError> {
    Ok(())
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
        SignedLaunchGrantV1, TrustedPublicKey, approve_codex_plugin_bundle_target,
        approve_install_plan, compose_codex_plugin_bundle, launch_grant_signing_bytes,
    };

    const TEST_SCOPE: IntegrationScope = IntegrationScope::CodexLocal;
    const TEST_KEY: &str = "codex-test-key";
    const PACK_SOURCE: &str = "../../target/qiongli-platform-codex-pack-source";
    const MANIFEST_TEMPLATE:&[u8]=br#"{"name":"qiongli","version":"2.0.0-alpha.1","skills":"./skills/","mcpServers":"./.mcp.json"}"#;

    include!("host_adapter_tests.rs");

    const PLUGIN_MANIFEST_RELATIVE_PATH: &str = ".codex-plugin/plugin.json";

    const TEST_BINARY_BYTES: &[u8] = b"qiongli native Codex fixture\n";

    impl Fixture {
        fn empty(name: &str) -> Self {
            let base = PathBuf::from(env!("CARGO_MANIFEST_DIR"))
                .join("../../target/qiongli-platform-codex-tests");
            fs::create_dir_all(&base).expect("Codex test base must exist");
            let requested = base.join(format!(
                "{name}-{}-{}",
                std::process::id(),
                NEXT_FIXTURE.fetch_add(1, Ordering::Relaxed)
            ));
            fs::create_dir(&requested).expect("Codex test container must exist");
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
            let host = plugins.join("codex");
            create_private_test_directory(&host);
            let source = host.join(PLUGIN_SOURCE_LEAF);
            let binary = fixture.container.join("qiongli-codex-fixture-binary");
            fs::write(&binary, TEST_BINARY_BYTES).expect("Codex test binary must write");
            set_test_executable_mode(&binary);
            let artifact = test_artifact();
            let (verified_grant, _) = verified_test_grant(&artifact);
            let target = approve_codex_plugin_bundle_target(&source)
                .expect("Codex test bundle target must approve");
            compose_codex_plugin_bundle(test_pack(), &verified_grant, &binary, &target)
                .expect("Codex test plugin bundle must compose");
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
            let target = discover_host_user(&self.home).expect("Codex target must discover");
            let executor = HostRegistrationExecutor::new(target.clone());
            let preview = preview_host_registration(
                &target,
                InstallPlanMetadataV1 {
                    plan_id: "r3c-codex-test".to_string(),
                    created_at_unix: NOW,
                    expires_at_unix: NOW + 600,
                },
                &verified_grant,
            )
            .expect("Codex plan must preview");
            let verified = preview
                .plan
                .verify(std::slice::from_ref(&trusted), &context)
                .expect("Codex plan must verify");
            let approval = approve_install_plan(&verified, &EXACT_APPROVALS, NOW)
                .expect("Codex plan must approve");
            (verified, approval, executor)
        }
    }

    #[cfg(unix)]
    fn set_test_executable_mode(path: &Path) {
        use std::os::unix::fs::PermissionsExt;
        fs::set_permissions(path, fs::Permissions::from_mode(0o700))
            .expect("Codex test binary must be executable");
    }

    #[test]
    fn discovery_is_read_only_and_redacted() {
        let fixture = Fixture::empty("discovery");
        let target = discover_host_user(&fixture.home).expect("empty target must discover");
        assert_eq!(target.summary.source, HostSourceState::Missing);
        assert_eq!(target.summary.marketplace, HostMarketplaceState::Missing);
        assert_eq!(target.summary.registration, HostRegistrationState::Absent);
        assert!(!fixture.home.join(".agents").exists());
        assert!(!fixture.home.join(".qiongli").exists());
        let rendered = format!("{target:?}");
        assert!(!rendered.contains(fixture.home.to_string_lossy().as_ref()));
        let summary = serde_json::to_string(target.summary()).unwrap();
        assert!(!summary.contains(fixture.home.to_string_lossy().as_ref()));
    }

    #[test]
    fn preview_apply_verify_replay_and_remove_preserve_unrelated_entries() {
        let fixture = Fixture::with_source("lifecycle");
        fixture.write_marketplace(&json!({
            "name": "personal",
            "interface": {"displayName": "My Plugins", "theme": "blue"},
            "custom": {"keep": true},
            "plugins": [{
                "name": "other",
                "source": {"source": "local", "path": "./plugins/other"}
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
        assert_eq!(document["interface"]["theme"], "blue");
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
            "plugins": [{
                "name": "qiongli-next",
                "source": {"source": "local", "path": "./someone-else"},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": "Education"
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
        entry["source"]["path"] = Value::String("./changed".to_string());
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
            state_root_path(&drift.home)
                .join(PLUGIN_SOURCE_LEAF)
                .join(PLUGIN_MANIFEST_RELATIVE_PATH),
            b"{}",
        )
        .unwrap();
        assert_eq!(
            discover_host_user(&drift.home).unwrap_err(),
            HostAdapterError::SourceInvalid
        );

        let oversized = Fixture::empty("oversized");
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
        panic!("Codex adapter tests require Unix or Windows");
    }
}
