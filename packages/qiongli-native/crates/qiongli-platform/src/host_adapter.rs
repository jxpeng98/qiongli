// Preserve public type names in Debug output and serialized receipt diagnostics.
macro_rules! registration_records {
    ($receipt:ident, $lifecycle_receipt:ident, $commit:ident, $lifecycle_commit:ident, $verification:ident, $preview:ident, $state:ident) => {
        #[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
        #[serde(deny_unknown_fields)]
        pub struct $receipt {
            pub schema_version: u32,
            pub transaction_id: String,
            pub plan_id: String,
            pub semantic_digest_sha256: String,
            pub install_id: String,
            pub artifact: ArtifactIdentityV1,
            pub target: TargetDescriptorV1,
            pub ownership: OwnershipMarkerV1,
            pub source_receipt_sha256: String,
            pub source_content_root_sha256: String,
            pub marketplace_entry_sha256: String,
            pub marketplace_document_sha256: String,
            pub registered_at_unix: u64,
            pub outstanding_host_action: HostAction,
        }

        #[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
        #[serde(deny_unknown_fields)]
        pub struct $lifecycle_receipt {
            pub schema_version: u32,
            pub transaction_id: String,
            pub install_id: String,
            pub prior_transaction_id: String,
            pub kind: HostRegistrationLifecycleKind,
            pub completed_at_unix: u64,
        }

        #[derive(Clone, Debug, Eq, PartialEq)]
        pub struct $commit {
            pub disposition: HostRegistrationDisposition,
            pub receipt: HostRegistrationReceiptV1,
            pub cleanup_required: bool,
        }

        #[derive(Clone, Debug, Eq, PartialEq)]
        pub struct $lifecycle_commit {
            pub disposition: HostRegistrationLifecycleDisposition,
            pub receipt: HostRegistrationLifecycleReceiptV1,
            pub cleanup_required: bool,
        }

        #[derive(Clone, Debug, Eq, PartialEq)]
        pub struct $verification {
            pub receipt: HostRegistrationReceiptV1,
        }

        #[derive(Clone, Debug)]
        pub struct $preview {
            pub plan: InstallPlanV1,
            pub effect: HostRegistrationEffect,
            pub discovery: HostDiscoverySummaryV1,
        }

        #[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
        #[serde(deny_unknown_fields)]
        pub struct $state {
            pub schema_version: u32,
            pub generation: u64,
            pub install_id: String,
            pub active: Option<HostRegistrationReceiptV1>,
            pub last_lifecycle: Option<HostRegistrationLifecycleReceiptV1>,
        }
    };
}

pub const HOST_ADAPTER_SCHEMA_VERSION: u32 = 1;

pub const HOST_REGISTRATION_RECEIPT_SCHEMA_VERSION: u32 = 1;

pub const HOST_REGISTRATION_STATE_SCHEMA_VERSION: u32 = 1;

const PLUGIN_SOURCE_LEAF: &str = "qiongli-next";

const ENTRY_KEY: &str = "qiongli-next";

const MAX_DOCUMENT_BYTES: u64 = 1024 * 1024;

const JCS_MAX_SAFE_INTEGER: u64 = 9_007_199_254_740_991;

const EXACT_APPROVALS: [ApprovalRequirement; 3] = [
    ApprovalRequirement::FilesystemWrite,
    ApprovalRequirement::ClientConfigChange,
    ApprovalRequirement::HostTrust,
];

static NEXT_TRANSACTION_ID: AtomicU64 = AtomicU64::new(0);

#[derive(Clone, Copy, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(rename_all = "kebab-case")]
pub enum HostSourceState {
    Missing,
    Ready,
}

#[derive(Clone, Copy, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(rename_all = "kebab-case")]
pub enum HostMarketplaceState {
    Missing,
    Ready,
}

#[derive(Clone, Copy, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(rename_all = "kebab-case")]
pub enum HostRegistrationState {
    Absent,
    Registered,
    Conflict,
    Drifted,
    RecoveryRequired,
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum HostAdapterError {
    UnsupportedPlatform,
    HomeUnavailable,
    UnsafePath,
    SourceMissing,
    SourceInvalid,
    MarketplaceInvalid,
    DocumentTooLarge,
    RegistrationConflict,
    RegistrationDrift,
    RecoveryRequired,
    InvalidPlan,
    InvalidApproval,
    PlanExpired,
    ReceiptMissing,
    ReceiptInvalid,
    LockBusy,
    ObservedStateMismatch,
    PersistenceFailed(io::ErrorKind),
    RollbackFailed,
}

impl Display for HostAdapterError {
    fn fmt(&self, formatter: &mut Formatter<'_>) -> fmt::Result {
        formatter.write_str(self.reason_code())?;
        if let Self::PersistenceFailed(kind) = self {
            write!(formatter, " ({kind:?})")?;
        }
        Ok(())
    }
}

impl std::error::Error for HostAdapterError {}

#[derive(Clone)]
pub struct HostUserTarget {
    home: PathBuf,
    marketplace_path: PathBuf,
    state_root: PathBuf,
    marketplace: MarketplaceSnapshot,
    source: Option<HostSourceEvidence>,
    registration_state: Option<HostRegistrationStateV1>,
    summary: HostDiscoverySummaryV1,
}

impl HostUserTarget {
    #[must_use]
    pub const fn summary(&self) -> &HostDiscoverySummaryV1 {
        &self.summary
    }

    #[must_use]
    pub fn registration_state(&self) -> Option<&HostRegistrationStateV1> {
        self.registration_state.as_ref()
    }

    #[must_use]
    pub fn registration_state_path(&self) -> PathBuf {
        self.state_root.join(STATE_FILE_NAME)
    }
}

#[derive(Clone, Debug)]
struct MarketplaceSnapshot {
    present: bool,
    document: Value,
    digest_sha256: String,
}

#[derive(Clone, Debug)]
struct HostSourceEvidence {
    receipt_sha256: String,
    content_root_sha256: String,
    artifact: ArtifactIdentityV1,
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum HostRegistrationEffect {
    Register,
    AlreadyRegistered,
}

#[derive(Clone, Copy, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(rename_all = "kebab-case")]
pub enum HostRegistrationLifecycleKind {
    Removed,
    RolledBack,
}

impl HostRegistrationStateV1 {
    pub fn from_json(input: &[u8]) -> Result<Self, HostAdapterError> {
        if input.len() as u64 > MAX_DOCUMENT_BYTES {
            return Err(HostAdapterError::DocumentTooLarge);
        }
        let state: Self =
            serde_json::from_slice(input).map_err(|_| HostAdapterError::ReceiptInvalid)?;
        state.validate()?;
        if canonical_json(&state)? != input {
            return Err(HostAdapterError::ReceiptInvalid);
        }
        Ok(state)
    }

    pub fn to_canonical_json(&self) -> Result<Vec<u8>, HostAdapterError> {
        self.validate()?;
        let bytes = canonical_json(self)?;
        if bytes.len() as u64 > MAX_DOCUMENT_BYTES {
            return Err(HostAdapterError::DocumentTooLarge);
        }
        Ok(bytes)
    }

    fn validate(&self) -> Result<(), HostAdapterError> {
        if self.schema_version != HOST_REGISTRATION_STATE_SCHEMA_VERSION
            || self.generation == 0
            || self.generation > JCS_MAX_SAFE_INTEGER
            || self.install_id != INSTALL_ID
            || (self.active.is_none() && self.last_lifecycle.is_none())
        {
            return Err(HostAdapterError::ReceiptInvalid);
        }
        if let Some(active) = &self.active {
            active.validate()?;
            if active.install_id != self.install_id {
                return Err(HostAdapterError::ReceiptInvalid);
            }
        }
        if let Some(lifecycle) = &self.last_lifecycle {
            lifecycle.validate()?;
            if lifecycle.install_id != self.install_id {
                return Err(HostAdapterError::ReceiptInvalid);
            }
        }
        Ok(())
    }
}

impl HostRegistrationReceiptV1 {
    fn validate(&self) -> Result<(), HostAdapterError> {
        if self.schema_version != HOST_REGISTRATION_RECEIPT_SCHEMA_VERSION
            || !valid_identifier(&self.transaction_id)
            || !valid_identifier(&self.plan_id)
            || !valid_lower_hex(&self.semantic_digest_sha256, 64)
            || self.install_id != INSTALL_ID
            || self.ownership.install_id != INSTALL_ID
            || self.ownership.product != ProductId::Qiongli
            || self.ownership.schema_version != 1
            || !valid_lower_hex(&self.ownership.artifact_digest_sha256, 64)
            || !valid_lower_hex(&self.source_receipt_sha256, 64)
            || !valid_lower_hex(&self.source_content_root_sha256, 64)
            || !valid_lower_hex(&self.marketplace_entry_sha256, 64)
            || !valid_lower_hex(&self.marketplace_document_sha256, 64)
            || self.registered_at_unix > JCS_MAX_SAFE_INTEGER
            || self.outstanding_host_action != HostAction::InstallOrEnablePlugin
            || self.target.family != HOST_FAMILY
            || self.target.surface != HOST_SURFACE
            || self.target.scope != InstallScope::User
            || self.target.profile != CapabilityProfile::Lite
            || self.target.adapter_version != 1
            || self.target.os != self.artifact.os
            || self.target.arch != self.artifact.arch
        {
            return Err(HostAdapterError::ReceiptInvalid);
        }
        self.artifact
            .validate()
            .map_err(|_| HostAdapterError::ReceiptInvalid)
    }
}

impl HostRegistrationLifecycleReceiptV1 {
    fn validate(&self) -> Result<(), HostAdapterError> {
        if self.schema_version != HOST_REGISTRATION_RECEIPT_SCHEMA_VERSION
            || !valid_identifier(&self.transaction_id)
            || self.install_id != INSTALL_ID
            || !valid_identifier(&self.prior_transaction_id)
            || self.completed_at_unix > JCS_MAX_SAFE_INTEGER
        {
            return Err(HostAdapterError::ReceiptInvalid);
        }
        Ok(())
    }
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum HostRegistrationDisposition {
    Registered,
    AlreadyRegistered,
    Repaired,
    AlreadyHealthy,
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum HostRegistrationLifecycleDisposition {
    Removed,
    AlreadyRemoved,
    RolledBack,
    AlreadyRolledBack,
}

pub fn preview_host_registration(
    target: &HostUserTarget,
    metadata: InstallPlanMetadataV1,
    grant: &VerifiedLaunchGrant,
) -> Result<HostRegistrationPreview, HostAdapterError> {
    if grant.authorized_mode() != GrantMode::FullMcp {
        return Err(HostAdapterError::InvalidPlan);
    }
    if target.summary.registration == HostRegistrationState::RecoveryRequired {
        return Err(HostAdapterError::RecoveryRequired);
    }
    if matches!(
        target.summary.registration,
        HostRegistrationState::Conflict | HostRegistrationState::Drifted
    ) {
        return Err(match target.summary.registration {
            HostRegistrationState::Conflict => HostAdapterError::RegistrationConflict,
            HostRegistrationState::Drifted => HostAdapterError::RegistrationDrift,
            _ => HostAdapterError::InvalidPlan,
        });
    }
    let source = target
        .source
        .as_ref()
        .ok_or(HostAdapterError::SourceMissing)?;
    if source.artifact != grant.grant().artifact {
        return Err(HostAdapterError::SourceInvalid);
    }
    let ownership = OwnershipMarkerV1 {
        schema_version: 1,
        product: ProductId::Qiongli,
        install_id: INSTALL_ID.to_string(),
        artifact_digest_sha256: grant.signed_payload_sha256().to_string(),
    };
    let entry_digest = marketplace_entry_digest()?;
    let precondition = match target.summary.registration {
        HostRegistrationState::Absent => PlanStateV1::Missing,
        HostRegistrationState::Registered => {
            let active = target
                .registration_state
                .as_ref()
                .and_then(|state| state.active.as_ref())
                .ok_or(HostAdapterError::RegistrationDrift)?;
            if active.ownership != ownership
                || active.source_receipt_sha256 != source.receipt_sha256
                || active.marketplace_entry_sha256 != entry_digest
            {
                return Err(HostAdapterError::RegistrationConflict);
            }
            PlanStateV1::Managed {
                ownership: ownership.clone(),
                content_sha256: entry_digest.clone(),
            }
        }
        _ => return Err(HostAdapterError::InvalidPlan),
    };
    let postcondition = PlanStateV1::Managed {
        ownership: ownership.clone(),
        content_sha256: entry_digest.clone(),
    };
    let observed_state_sha256 =
        observed_plan_state_sha256(&precondition).map_err(|_| HostAdapterError::InvalidPlan)?;
    let artifact = grant.grant().artifact.clone();
    let plan = InstallPlanV1::build(
        metadata,
        grant,
        InstallPlanDraftV1 {
            target: TargetDescriptorV1 {
                family: HOST_FAMILY,
                surface: HOST_SURFACE,
                scope: InstallScope::User,
                profile: CapabilityProfile::Lite,
                os: artifact.os,
                arch: artifact.arch,
                adapter_version: 1,
            },
            allowed_roots: vec![AllowedRootV1 {
                id: ROOT_ID.to_string(),
                root: HOST_ROOT,
            }],
            operations: vec![InstallOperationV1 {
                operation_id: OPERATION_ID.to_string(),
                action: InstallActionV1::RegisterPluginSource {
                    root_id: ROOT_ID.to_string(),
                    entry_key: ENTRY_KEY.to_string(),
                    source_id: SOURCE_ID.to_string(),
                    source_digest_sha256: source.receipt_sha256.clone(),
                    ownership: ownership.clone(),
                },
                precondition,
                observed_state_sha256,
                postcondition,
                inverse: InstallActionV1::RemoveManagedEntry {
                    root_id: ROOT_ID.to_string(),
                    entry_key: ENTRY_KEY.to_string(),
                    expected_ownership: ownership,
                    expected_sha256: entry_digest,
                },
            }],
            approvals_required: EXACT_APPROVALS.to_vec(),
            outstanding_host_action: Some(HostAction::InstallOrEnablePlugin),
        },
    )
    .map_err(|_| HostAdapterError::InvalidPlan)?;

    Ok(HostRegistrationPreview {
        plan,
        effect: if target.summary.registration == HostRegistrationState::Registered {
            HostRegistrationEffect::AlreadyRegistered
        } else {
            HostRegistrationEffect::Register
        },
        discovery: target.summary.clone(),
    })
}

#[derive(Clone, Debug)]
pub struct HostRegistrationExecutor {
    home: PathBuf,
}

impl HostRegistrationExecutor {
    #[must_use]
    pub fn new(target: HostUserTarget) -> Self {
        Self { home: target.home }
    }

    pub fn apply(
        &self,
        plan: &VerifiedInstallPlan,
        approval: &ApprovedInstallPlan,
        now_unix: u64,
    ) -> Result<HostRegistrationCommit, HostAdapterError> {
        self.apply_or_repair(plan, approval, now_unix, false)
    }

    pub fn repair(
        &self,
        plan: &VerifiedInstallPlan,
        approval: &ApprovedInstallPlan,
        now_unix: u64,
    ) -> Result<HostRegistrationCommit, HostAdapterError> {
        self.apply_or_repair(plan, approval, now_unix, true)
    }

    pub fn verify(&self) -> Result<HostRegistrationVerification, HostAdapterError> {
        let target = discover_host_user(&self.home)?;
        if target.summary.registration == HostRegistrationState::RecoveryRequired {
            return Err(HostAdapterError::RecoveryRequired);
        }
        if target.summary.registration != HostRegistrationState::Registered {
            return Err(HostAdapterError::RegistrationDrift);
        }
        let receipt = target
            .registration_state
            .and_then(|state| state.active)
            .ok_or(HostAdapterError::ReceiptMissing)?;
        receipt.validate()?;
        Ok(HostRegistrationVerification { receipt })
    }

    pub fn remove(
        &self,
        now_unix: u64,
    ) -> Result<HostRegistrationLifecycleCommit, HostAdapterError> {
        self.lifecycle(now_unix, HostRegistrationLifecycleKind::Removed)
    }

    pub fn rollback(
        &self,
        now_unix: u64,
    ) -> Result<HostRegistrationLifecycleCommit, HostAdapterError> {
        self.lifecycle(now_unix, HostRegistrationLifecycleKind::RolledBack)
    }

    fn apply_or_repair(
        &self,
        plan: &VerifiedInstallPlan,
        approval: &ApprovedInstallPlan,
        now_unix: u64,
        repair: bool,
    ) -> Result<HostRegistrationCommit, HostAdapterError> {
        approval.validate_for(plan, now_unix).map_err(|error| {
            use crate::TransactionError;
            match error {
                TransactionError::PlanExpired => HostAdapterError::PlanExpired,
                _ => HostAdapterError::InvalidApproval,
            }
        })?;
        let initial = discover_host_user(&self.home)?;
        let executable = ExecutableHostRegistration::from_plan(plan, &initial)?;
        // Discovery and preview remain read-only. An approved apply may create the
        // private transaction root before taking its mutation lock.
        prepare_host_state_root(&self.home)?;
        let _lock = acquire_lock(&initial.state_root)?;
        let current = discover_host_user(&self.home)?;
        executable.revalidate_source(&current)?;
        if current.summary.registration == HostRegistrationState::RecoveryRequired {
            return Err(HostAdapterError::RecoveryRequired);
        }

        if !repair {
            match current.summary.registration {
                HostRegistrationState::Registered => {
                    let receipt = current
                        .registration_state
                        .and_then(|state| state.active)
                        .ok_or(HostAdapterError::ReceiptMissing)?;
                    executable.validate_active(&receipt)?;
                    return Ok(HostRegistrationCommit {
                        disposition: HostRegistrationDisposition::AlreadyRegistered,
                        receipt,
                        cleanup_required: false,
                    });
                }
                HostRegistrationState::Absent => {}
                HostRegistrationState::Conflict => {
                    return Err(HostAdapterError::RegistrationConflict);
                }
                HostRegistrationState::Drifted => {
                    return Err(HostAdapterError::RegistrationDrift);
                }
                HostRegistrationState::RecoveryRequired => {
                    return Err(HostAdapterError::RecoveryRequired);
                }
            }
            if executable.precondition != PlanStateV1::Missing {
                return Err(HostAdapterError::ObservedStateMismatch);
            }
        } else {
            match current.summary.registration {
                HostRegistrationState::Registered => {
                    let receipt = current
                        .registration_state
                        .and_then(|state| state.active)
                        .ok_or(HostAdapterError::ReceiptMissing)?;
                    executable.validate_active(&receipt)?;
                    return Ok(HostRegistrationCommit {
                        disposition: HostRegistrationDisposition::AlreadyHealthy,
                        receipt,
                        cleanup_required: false,
                    });
                }
                HostRegistrationState::Drifted => {}
                _ => return Err(HostAdapterError::RegistrationDrift),
            }
        }

        let prior_state = current.registration_state.clone();
        let prior_active = prior_state.as_ref().and_then(|state| state.active.as_ref());
        if repair {
            executable.validate_active(prior_active.ok_or(HostAdapterError::ReceiptMissing)?)?;
            if !qiongli_entries(&current.marketplace.document)?.is_empty() {
                return Err(HostAdapterError::RegistrationDrift);
            }
        }

        let next_document = insert_marketplace_entry(&current.marketplace.document)?;
        let next_digest = document_digest(&next_document)?;
        let transaction_id = transaction_id();
        let journal = HostRegistrationJournalV1 {
            schema_version: HOST_ADAPTER_SCHEMA_VERSION,
            transaction_id: transaction_id.clone(),
            kind: if repair {
                HostJournalKind::Repair
            } else {
                HostJournalKind::Apply
            },
            prior_marketplace_present: current.marketplace.present,
            prior_marketplace: current.marketplace.document.clone(),
            prior_marketplace_sha256: current.marketplace.digest_sha256.clone(),
            next_marketplace_sha256: next_digest.clone(),
            prior_state_sha256: prior_state
                .as_ref()
                .map(HostRegistrationStateV1::to_canonical_json)
                .transpose()?
                .as_deref()
                .map(sha256_hex),
            started_at_unix: now_unix,
        };
        persist_new_journal(&current.state_root, &journal)?;

        if let Err(error) = activate_marketplace(
            &current.marketplace_path,
            &current.marketplace,
            &next_document,
            &transaction_id,
        ) {
            return rollback_after_activation(&current, &journal, error);
        }

        let receipt = if repair {
            prior_active
                .cloned()
                .ok_or(HostAdapterError::ReceiptMissing)?
        } else {
            HostRegistrationReceiptV1 {
                schema_version: HOST_REGISTRATION_RECEIPT_SCHEMA_VERSION,
                transaction_id: transaction_id.clone(),
                plan_id: executable.plan.plan().plan_id.clone(),
                semantic_digest_sha256: executable.plan.plan().semantic_digest_sha256.clone(),
                install_id: INSTALL_ID.to_string(),
                artifact: executable.plan.plan().artifact.clone(),
                target: executable.plan.plan().target.clone(),
                ownership: executable.ownership.clone(),
                source_receipt_sha256: executable.source_receipt_sha256.clone(),
                source_content_root_sha256: executable.source_content_root_sha256.clone(),
                marketplace_entry_sha256: executable.entry_sha256.clone(),
                marketplace_document_sha256: next_digest,
                registered_at_unix: now_unix,
                outstanding_host_action: HostAction::InstallOrEnablePlugin,
            }
        };
        receipt.validate()?;

        if !repair {
            let state = HostRegistrationStateV1 {
                schema_version: HOST_REGISTRATION_STATE_SCHEMA_VERSION,
                generation: next_generation(prior_state.as_ref())?,
                install_id: INSTALL_ID.to_string(),
                active: Some(receipt.clone()),
                last_lifecycle: prior_state.and_then(|state| state.last_lifecycle),
            };
            if let Err(error) =
                persist_registration_state(&current.state_root, &state, &transaction_id)
            {
                return recover_after_state_failure(&current, &journal, error);
            }
        }

        let cleanup_required = finish_journal(&current.state_root).is_err();
        Ok(HostRegistrationCommit {
            disposition: if repair {
                HostRegistrationDisposition::Repaired
            } else {
                HostRegistrationDisposition::Registered
            },
            receipt,
            cleanup_required,
        })
    }

    fn lifecycle(
        &self,
        now_unix: u64,
        kind: HostRegistrationLifecycleKind,
    ) -> Result<HostRegistrationLifecycleCommit, HostAdapterError> {
        let initial = discover_host_user(&self.home)?;
        if !path_exists(&initial.state_root)? {
            return Err(HostAdapterError::ReceiptMissing);
        }
        let _lock = acquire_lock(&initial.state_root)?;
        let current = discover_host_user(&self.home)?;
        if current.summary.registration == HostRegistrationState::RecoveryRequired {
            return Err(HostAdapterError::RecoveryRequired);
        }
        let prior_state = current
            .registration_state
            .clone()
            .ok_or(HostAdapterError::ReceiptMissing)?;
        let Some(active) = prior_state.active.as_ref() else {
            let lifecycle = prior_state
                .last_lifecycle
                .ok_or(HostAdapterError::ReceiptMissing)?;
            if lifecycle.kind != kind {
                return Err(HostAdapterError::ReceiptMissing);
            }
            return Ok(HostRegistrationLifecycleCommit {
                disposition: already_lifecycle_disposition(kind),
                receipt: lifecycle,
                cleanup_required: false,
            });
        };
        active.validate()?;
        let entries = qiongli_entries(&current.marketplace.document)?;
        if let Some(entry) = entries.first()
            && (entries.len() != 1 || value_digest(entry)? != active.marketplace_entry_sha256)
        {
            return Err(HostAdapterError::RegistrationDrift);
        }
        let next_document = remove_marketplace_entry(&current.marketplace.document)?;
        let next_digest = document_digest(&next_document)?;
        let transaction_id = transaction_id();
        let journal = HostRegistrationJournalV1 {
            schema_version: HOST_ADAPTER_SCHEMA_VERSION,
            transaction_id: transaction_id.clone(),
            kind: match kind {
                HostRegistrationLifecycleKind::Removed => HostJournalKind::Remove,
                HostRegistrationLifecycleKind::RolledBack => HostJournalKind::Rollback,
            },
            prior_marketplace_present: current.marketplace.present,
            prior_marketplace: current.marketplace.document.clone(),
            prior_marketplace_sha256: current.marketplace.digest_sha256.clone(),
            next_marketplace_sha256: next_digest,
            prior_state_sha256: Some(sha256_hex(&prior_state.to_canonical_json()?)),
            started_at_unix: now_unix,
        };
        persist_new_journal(&current.state_root, &journal)?;
        if next_document != current.marketplace.document
            && let Err(error) = activate_marketplace(
                &current.marketplace_path,
                &current.marketplace,
                &next_document,
                &transaction_id,
            )
        {
            return rollback_after_activation(&current, &journal, error);
        }
        let lifecycle = HostRegistrationLifecycleReceiptV1 {
            schema_version: HOST_REGISTRATION_RECEIPT_SCHEMA_VERSION,
            transaction_id: transaction_id.clone(),
            install_id: INSTALL_ID.to_string(),
            prior_transaction_id: active.transaction_id.clone(),
            kind,
            completed_at_unix: now_unix,
        };
        lifecycle.validate()?;
        let state = HostRegistrationStateV1 {
            schema_version: HOST_REGISTRATION_STATE_SCHEMA_VERSION,
            generation: next_generation(Some(&prior_state))?,
            install_id: INSTALL_ID.to_string(),
            active: None,
            last_lifecycle: Some(lifecycle.clone()),
        };
        if let Err(error) = persist_registration_state(&current.state_root, &state, &transaction_id)
        {
            return recover_after_state_failure(&current, &journal, error);
        }
        let cleanup_required = finish_journal(&current.state_root).is_err();
        Ok(HostRegistrationLifecycleCommit {
            disposition: lifecycle_disposition(kind),
            receipt: lifecycle,
            cleanup_required,
        })
    }
}

struct ExecutableHostRegistration<'a> {
    plan: &'a VerifiedInstallPlan,
    precondition: PlanStateV1,
    ownership: OwnershipMarkerV1,
    source_receipt_sha256: String,
    source_content_root_sha256: String,
    entry_sha256: String,
}

impl<'a> ExecutableHostRegistration<'a> {
    fn from_plan(
        plan: &'a VerifiedInstallPlan,
        target: &HostUserTarget,
    ) -> Result<Self, HostAdapterError> {
        let plan_value = plan.plan();
        if plan_value.target.family != HOST_FAMILY
            || plan_value.target.surface != HOST_SURFACE
            || plan_value.target.scope != InstallScope::User
            || plan_value.target.profile != CapabilityProfile::Lite
            || plan_value.target.adapter_version != 1
            || plan_value.allowed_roots
                != [AllowedRootV1 {
                    id: ROOT_ID.to_string(),
                    root: HOST_ROOT,
                }]
            || plan_value.approvals_required != EXACT_APPROVALS
            || plan_value.outstanding_host_action != Some(HostAction::InstallOrEnablePlugin)
            || plan_value.operations.len() != 1
        {
            return Err(HostAdapterError::InvalidPlan);
        }
        let operation = &plan_value.operations[0];
        if operation.operation_id != OPERATION_ID {
            return Err(HostAdapterError::InvalidPlan);
        }
        let InstallActionV1::RegisterPluginSource {
            root_id,
            entry_key,
            source_id,
            source_digest_sha256,
            ownership,
        } = &operation.action
        else {
            return Err(HostAdapterError::InvalidPlan);
        };
        let source = target
            .source
            .as_ref()
            .ok_or(HostAdapterError::SourceMissing)?;
        let entry_sha256 = marketplace_entry_digest()?;
        let postcondition = PlanStateV1::Managed {
            ownership: ownership.clone(),
            content_sha256: entry_sha256.clone(),
        };
        if root_id != ROOT_ID
            || entry_key != ENTRY_KEY
            || source_id != SOURCE_ID
            || source_digest_sha256 != &source.receipt_sha256
            || source.artifact != plan.grant().grant().artifact
            || ownership.install_id != INSTALL_ID
            || ownership.product != ProductId::Qiongli
            || ownership.artifact_digest_sha256 != plan.grant().signed_payload_sha256()
            || operation.observed_state_sha256
                != observed_plan_state_sha256(&operation.precondition)
                    .map_err(|_| HostAdapterError::InvalidPlan)?
            || operation.postcondition != postcondition
        {
            return Err(HostAdapterError::InvalidPlan);
        }
        let InstallActionV1::RemoveManagedEntry {
            root_id: inverse_root,
            entry_key: inverse_entry,
            expected_ownership,
            expected_sha256,
        } = &operation.inverse
        else {
            return Err(HostAdapterError::InvalidPlan);
        };
        if inverse_root != ROOT_ID
            || inverse_entry != ENTRY_KEY
            || expected_ownership != ownership
            || expected_sha256 != &entry_sha256
        {
            return Err(HostAdapterError::InvalidPlan);
        }
        Ok(Self {
            plan,
            precondition: operation.precondition.clone(),
            ownership: ownership.clone(),
            source_receipt_sha256: source.receipt_sha256.clone(),
            source_content_root_sha256: source.content_root_sha256.clone(),
            entry_sha256,
        })
    }

    fn revalidate_source(&self, target: &HostUserTarget) -> Result<(), HostAdapterError> {
        let source = target
            .source
            .as_ref()
            .ok_or(HostAdapterError::SourceMissing)?;
        if source.receipt_sha256 != self.source_receipt_sha256
            || source.content_root_sha256 != self.source_content_root_sha256
        {
            return Err(HostAdapterError::ObservedStateMismatch);
        }
        Ok(())
    }

    fn validate_active(&self, active: &HostRegistrationReceiptV1) -> Result<(), HostAdapterError> {
        active.validate()?;
        if active.ownership != self.ownership
            || active.source_receipt_sha256 != self.source_receipt_sha256
            || active.source_content_root_sha256 != self.source_content_root_sha256
            || active.marketplace_entry_sha256 != self.entry_sha256
        {
            return Err(HostAdapterError::RegistrationConflict);
        }
        Ok(())
    }
}

#[derive(Clone, Copy, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(rename_all = "kebab-case")]
enum HostJournalKind {
    Apply,
    Repair,
    Remove,
    Rollback,
}

#[derive(Clone, Debug, Deserialize, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
struct HostRegistrationJournalV1 {
    schema_version: u32,
    transaction_id: String,
    kind: HostJournalKind,
    prior_marketplace_present: bool,
    prior_marketplace: Value,
    prior_marketplace_sha256: String,
    next_marketplace_sha256: String,
    prior_state_sha256: Option<String>,
    started_at_unix: u64,
}

fn classify_registration(
    marketplace: &Value,
    source: Option<&HostSourceEvidence>,
    state: Option<&HostRegistrationStateV1>,
    recovery: bool,
) -> Result<HostRegistrationState, HostAdapterError> {
    if recovery {
        return Ok(HostRegistrationState::RecoveryRequired);
    }
    let entries = qiongli_entries(marketplace)?;
    if entries.len() > 1 {
        return Ok(HostRegistrationState::Conflict);
    }
    let active = state.and_then(|state| state.active.as_ref());
    match (entries.first(), active) {
        (None, None) => Ok(HostRegistrationState::Absent),
        (Some(_), None) => Ok(HostRegistrationState::Conflict),
        (None, Some(_)) => Ok(HostRegistrationState::Drifted),
        (Some(entry), Some(active)) => {
            if source.is_some_and(|source| {
                source.receipt_sha256 == active.source_receipt_sha256
                    && source.content_root_sha256 == active.source_content_root_sha256
            }) && value_digest(entry)? == active.marketplace_entry_sha256
            {
                Ok(HostRegistrationState::Registered)
            } else {
                Ok(HostRegistrationState::Drifted)
            }
        }
    }
}

fn validate_plugin_source(path: &Path) -> Result<HostSourceEvidence, HostAdapterError> {
    let target =
        approve_host_plugin_bundle_target(path).map_err(|_| HostAdapterError::SourceInvalid)?;
    let verified =
        verify_host_plugin_bundle(&target).map_err(|_| HostAdapterError::SourceInvalid)?;
    let receipt = verified.receipt();
    Ok(HostSourceEvidence {
        receipt_sha256: verified.receipt_sha256().to_string(),
        content_root_sha256: receipt.package_content_root_sha256.clone(),
        artifact: receipt.artifact.clone(),
    })
}

fn marketplace_entry_digest() -> Result<String, HostAdapterError> {
    value_digest(&marketplace_entry())
}

fn read_marketplace(path: &Path) -> Result<MarketplaceSnapshot, HostAdapterError> {
    if !path_exists(path)? {
        let document = default_marketplace();
        return Ok(MarketplaceSnapshot {
            present: false,
            digest_sha256: document_digest(&document)?,
            document,
        });
    }
    let bytes = read_bounded_config_file(path, MAX_DOCUMENT_BYTES)?;
    let document: Value =
        serde_json::from_slice(&bytes).map_err(|_| HostAdapterError::MarketplaceInvalid)?;
    validate_marketplace_document(&document)?;
    Ok(MarketplaceSnapshot {
        present: true,
        digest_sha256: document_digest(&document)?,
        document,
    })
}

fn qiongli_entries(document: &Value) -> Result<Vec<&Value>, HostAdapterError> {
    let object = document
        .as_object()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    let Some(plugins) = object.get("plugins") else {
        return Ok(Vec::new());
    };
    let plugins = plugins
        .as_array()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    Ok(plugins
        .iter()
        .filter(|entry| entry.get("name").and_then(Value::as_str) == Some(ENTRY_KEY))
        .collect())
}

fn remove_marketplace_entry(document: &Value) -> Result<Value, HostAdapterError> {
    let mut object = document
        .as_object()
        .cloned()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    let Some(plugins) = object.get_mut("plugins") else {
        return Ok(Value::Object(object));
    };
    let plugins = plugins
        .as_array_mut()
        .ok_or(HostAdapterError::MarketplaceInvalid)?;
    plugins.retain(|entry| entry.get("name").and_then(Value::as_str) != Some(ENTRY_KEY));
    Ok(Value::Object(object))
}

fn activate_marketplace(
    path: &Path,
    prior: &MarketplaceSnapshot,
    next: &Value,
    transaction_id: &str,
) -> Result<(), HostAdapterError> {
    prepare_marketplace_parent(path)?;
    let observed = read_marketplace(path)?;
    if observed.present != prior.present || observed.digest_sha256 != prior.digest_sha256 {
        return Err(HostAdapterError::ObservedStateMismatch);
    }
    write_marketplace_document(path, next, transaction_id, prior.present)?;
    let committed = read_marketplace(path).map_err(|_| HostAdapterError::RecoveryRequired)?;
    if !committed.present || committed.digest_sha256 != document_digest(next)? {
        return Err(HostAdapterError::RecoveryRequired);
    }
    Ok(())
}

fn rollback_after_activation<T>(
    target: &HostUserTarget,
    journal: &HostRegistrationJournalV1,
    original: HostAdapterError,
) -> Result<T, HostAdapterError> {
    if restore_prior_marketplace(&target.marketplace_path, journal).is_ok()
        && finish_journal(&target.state_root).is_ok()
    {
        Err(original)
    } else {
        Err(HostAdapterError::RecoveryRequired)
    }
}

fn recover_after_state_failure<T>(
    target: &HostUserTarget,
    journal: &HostRegistrationJournalV1,
    _original: HostAdapterError,
) -> Result<T, HostAdapterError> {
    // State activation may already have happened even when durability or
    // verification reports an error. Restore the marketplace when it is still
    // safe to do so, but retain the journal until a recovery path can prove the
    // state receipt outcome.
    let _ = restore_prior_marketplace(&target.marketplace_path, journal);
    Err(HostAdapterError::RecoveryRequired)
}

fn restore_prior_marketplace(
    path: &Path,
    journal: &HostRegistrationJournalV1,
) -> Result<(), HostAdapterError> {
    let current = read_marketplace(path)?;
    if current.present == journal.prior_marketplace_present
        && current.digest_sha256 == journal.prior_marketplace_sha256
    {
        return Ok(());
    }
    if current.digest_sha256 != journal.next_marketplace_sha256 {
        return Err(HostAdapterError::RollbackFailed);
    }
    if journal.prior_marketplace_present {
        write_marketplace_document(
            path,
            &journal.prior_marketplace,
            &format!("{}-rollback", journal.transaction_id),
            true,
        )?;
    } else {
        fs::remove_file(path).map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
        sync_directory(path.parent().ok_or(HostAdapterError::UnsafePath)?)?;
    }
    let restored = read_marketplace(path)?;
    if restored.present != journal.prior_marketplace_present
        || restored.digest_sha256 != journal.prior_marketplace_sha256
    {
        return Err(HostAdapterError::RollbackFailed);
    }
    Ok(())
}

fn write_marketplace_document(
    path: &Path,
    document: &Value,
    transaction_id: &str,
    replace_existing: bool,
) -> Result<(), HostAdapterError> {
    validate_marketplace_document(document)?;
    let mut bytes =
        serde_json::to_vec_pretty(document).map_err(|_| HostAdapterError::MarketplaceInvalid)?;
    bytes.push(b'\n');
    if bytes.len() as u64 > MAX_DOCUMENT_BYTES {
        return Err(HostAdapterError::DocumentTooLarge);
    }
    let parent = path.parent().ok_or(HostAdapterError::UnsafePath)?;
    let staging = parent.join(format!(".marketplace.json.qiongli-stage-{transaction_id}"));
    if path_exists(&staging)? {
        return Err(HostAdapterError::RecoveryRequired);
    }
    let mut file = create_private_new_file(&staging)?;
    if let Err(error) = write_sync_file(&mut file, &bytes) {
        drop(file);
        let _ = fs::remove_file(&staging);
        return Err(error);
    }
    drop(file);
    if let Err(error) = replace_file(&staging, path, replace_existing) {
        let _ = fs::remove_file(&staging);
        return Err(error);
    }
    sync_directory(parent)
}

fn persist_registration_state(
    root: &Path,
    state: &HostRegistrationStateV1,
    transaction_id: &str,
) -> Result<(), HostAdapterError> {
    let bytes = state.to_canonical_json()?;
    let destination = root.join(STATE_FILE_NAME);
    let staging = root.join(format!("{STATE_FILE_NAME}.stage-{transaction_id}"));
    if path_exists(&staging)? {
        return Err(HostAdapterError::RecoveryRequired);
    }
    let mut file = create_private_new_file(&staging)?;
    if let Err(error) = write_sync_file(&mut file, &bytes) {
        drop(file);
        let _ = fs::remove_file(&staging);
        return Err(error);
    }
    drop(file);
    let replace_existing = path_exists(&destination)?;
    if let Err(error) = replace_file(&staging, &destination, replace_existing) {
        let _ = fs::remove_file(&staging);
        return Err(error);
    }
    sync_directory(root)?;
    let committed = read_private_file(&destination, MAX_DOCUMENT_BYTES)?;
    if committed != bytes {
        return Err(HostAdapterError::RecoveryRequired);
    }
    Ok(())
}

fn load_registration_state(
    root: &Path,
) -> Result<Option<HostRegistrationStateV1>, HostAdapterError> {
    let path = root.join(STATE_FILE_NAME);
    if !path_exists(&path)? {
        return Ok(None);
    }
    HostRegistrationStateV1::from_json(&read_private_file(&path, MAX_DOCUMENT_BYTES)?).map(Some)
}

fn persist_new_journal(
    root: &Path,
    journal: &HostRegistrationJournalV1,
) -> Result<(), HostAdapterError> {
    if journal.schema_version != HOST_ADAPTER_SCHEMA_VERSION
        || !valid_identifier(&journal.transaction_id)
        || !valid_lower_hex(&journal.prior_marketplace_sha256, 64)
        || !valid_lower_hex(&journal.next_marketplace_sha256, 64)
        || journal
            .prior_state_sha256
            .as_ref()
            .is_some_and(|digest| !valid_lower_hex(digest, 64))
        || journal.started_at_unix > JCS_MAX_SAFE_INTEGER
        || document_digest(&journal.prior_marketplace)? != journal.prior_marketplace_sha256
    {
        return Err(HostAdapterError::ReceiptInvalid);
    }
    let path = root.join(JOURNAL_FILE_NAME);
    if path_exists(&path)? {
        return Err(HostAdapterError::RecoveryRequired);
    }
    let bytes = canonical_json(journal)?;
    if bytes.len() as u64 > MAX_DOCUMENT_BYTES {
        return Err(HostAdapterError::DocumentTooLarge);
    }
    let mut file = create_private_new_file(&path)?;
    write_sync_file(&mut file, &bytes)?;
    drop(file);
    sync_directory(root)
}

fn finish_journal(root: &Path) -> Result<(), HostAdapterError> {
    let path = root.join(JOURNAL_FILE_NAME);
    fs::remove_file(path).map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
    sync_directory(root)
}

fn acquire_lock(root: &Path) -> Result<File, HostAdapterError> {
    validate_directory(root, true)?;
    let path = root.join(LOCK_FILE_NAME);
    let file = open_or_create_private_lock(&path)?;
    match file.try_lock() {
        Ok(()) => Ok(file),
        Err(TryLockError::WouldBlock) => Err(HostAdapterError::LockBusy),
        Err(TryLockError::Error(error)) => Err(HostAdapterError::PersistenceFailed(error.kind())),
    }
}

fn ensure_private_directory(path: &Path) -> Result<(), HostAdapterError> {
    match fs::symlink_metadata(path) {
        Ok(_) => validate_directory(path, false),
        Err(error) if error.kind() == io::ErrorKind::NotFound => {
            create_private_directory(path)?;
            validate_directory(path, true)
        }
        Err(error) => Err(HostAdapterError::PersistenceFailed(error.kind())),
    }
}

fn ensure_owner_private_directory(path: &Path) -> Result<(), HostAdapterError> {
    match fs::symlink_metadata(path) {
        Ok(_) => validate_directory(path, true),
        Err(error) if error.kind() == io::ErrorKind::NotFound => {
            create_private_directory(path)?;
            validate_directory(path, true)
        }
        Err(error) => Err(HostAdapterError::PersistenceFailed(error.kind())),
    }
}

fn validate_optional_directory_chain(
    home: &Path,
    components: &[&str],
    private_final: bool,
) -> Result<(), HostAdapterError> {
    let mut current = home.to_path_buf();
    let mut missing = false;
    for (index, component) in components.iter().enumerate() {
        current.push(component);
        if missing {
            if path_exists(&current)? {
                return Err(HostAdapterError::UnsafePath);
            }
            continue;
        }
        if path_exists(&current)? {
            validate_directory(&current, private_final && index + 1 == components.len())?;
        } else {
            missing = true;
        }
    }
    Ok(())
}

fn validate_home(path: &Path) -> Result<(), HostAdapterError> {
    if !path.is_absolute() || has_lexical_traversal(path) {
        return Err(HostAdapterError::HomeUnavailable);
    }
    validate_directory(path, false).map_err(|_| HostAdapterError::HomeUnavailable)
}

fn validate_directory(path: &Path, private: bool) -> Result<(), HostAdapterError> {
    let metadata = fs::symlink_metadata(path).map_err(|error| {
        if error.kind() == io::ErrorKind::NotFound {
            HostAdapterError::UnsafePath
        } else {
            HostAdapterError::PersistenceFailed(error.kind())
        }
    })?;
    if metadata.file_type().is_symlink() || is_reparse_point(&metadata) || !metadata.is_dir() {
        return Err(HostAdapterError::UnsafePath);
    }
    validate_directory_security(path, &metadata, private)
}

#[cfg(unix)]
fn validate_directory_security(
    _path: &Path,
    metadata: &Metadata,
    private: bool,
) -> Result<(), HostAdapterError> {
    use std::os::unix::fs::{MetadataExt, PermissionsExt};

    let mode = metadata.permissions().mode();
    if metadata.uid() != rustix::process::geteuid().as_raw()
        || mode & 0o022 != 0
        || (private && mode & 0o077 != 0)
    {
        return Err(HostAdapterError::UnsafePath);
    }
    Ok(())
}

#[cfg(windows)]
fn validate_directory_security(
    path: &Path,
    _metadata: &Metadata,
    private: bool,
) -> Result<(), HostAdapterError> {
    if private {
        qiongli_windows_security::open_owner_only_directory(path)
            .map(|_| ())
            .map_err(|_| HostAdapterError::UnsafePath)
    } else {
        qiongli_windows_security::open_directory_no_reparse(path)
            .map(|_| ())
            .map_err(|_| HostAdapterError::UnsafePath)
    }
}

#[cfg(not(any(unix, windows)))]
fn validate_directory_security(
    _path: &Path,
    _metadata: &Metadata,
    _private: bool,
) -> Result<(), HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

fn read_bounded_config_file(path: &Path, max: u64) -> Result<Vec<u8>, HostAdapterError> {
    let linked = validate_config_file(path)?;
    if linked.len() > max {
        return Err(HostAdapterError::DocumentTooLarge);
    }
    let file =
        File::open(path).map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
    let opened = file
        .metadata()
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
    let before = Handle::from_path(path).map_err(|_| HostAdapterError::UnsafePath)?;
    let cloned = file
        .try_clone()
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
    let after = Handle::from_file(cloned).map_err(|_| HostAdapterError::UnsafePath)?;
    if before != after || opened.len() != linked.len() {
        return Err(HostAdapterError::UnsafePath);
    }
    read_bounded(file, max)
}

fn read_private_file(path: &Path, max: u64) -> Result<Vec<u8>, HostAdapterError> {
    validate_private_file(path)?;
    read_bounded_config_file(path, max)
}

fn read_bounded(file: File, max: u64) -> Result<Vec<u8>, HostAdapterError> {
    let mut bytes = Vec::new();
    file.take(max + 1)
        .read_to_end(&mut bytes)
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
    if bytes.len() as u64 > max {
        return Err(HostAdapterError::DocumentTooLarge);
    }
    Ok(bytes)
}

fn validate_config_file(path: &Path) -> Result<Metadata, HostAdapterError> {
    let metadata = fs::symlink_metadata(path)
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
    if metadata.file_type().is_symlink() || is_reparse_point(&metadata) || !metadata.is_file() {
        return Err(HostAdapterError::UnsafePath);
    }
    validate_config_file_security(&metadata)?;
    Ok(metadata)
}

#[cfg(unix)]
fn validate_config_file_security(metadata: &Metadata) -> Result<(), HostAdapterError> {
    use std::os::unix::fs::{MetadataExt, PermissionsExt};
    if metadata.nlink() != 1
        || metadata.uid() != rustix::process::geteuid().as_raw()
        || metadata.permissions().mode() & 0o022 != 0
    {
        return Err(HostAdapterError::UnsafePath);
    }
    Ok(())
}

#[cfg(windows)]
fn validate_config_file_security(_metadata: &Metadata) -> Result<(), HostAdapterError> {
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn validate_config_file_security(_metadata: &Metadata) -> Result<(), HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

#[cfg(unix)]
fn validate_private_file(path: &Path) -> Result<(), HostAdapterError> {
    use std::os::unix::fs::PermissionsExt;
    let metadata = validate_config_file(path)?;
    if metadata.permissions().mode() & 0o777 != 0o600 {
        return Err(HostAdapterError::ReceiptInvalid);
    }
    Ok(())
}

#[cfg(windows)]
fn validate_private_file(path: &Path) -> Result<(), HostAdapterError> {
    qiongli_windows_security::open_owner_only_file(path)
        .map(|_| ())
        .map_err(|_| HostAdapterError::ReceiptInvalid)
}

#[cfg(not(any(unix, windows)))]
fn validate_private_file(_path: &Path) -> Result<(), HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

#[cfg(unix)]
fn create_private_directory(path: &Path) -> Result<(), HostAdapterError> {
    use std::os::unix::fs::DirBuilderExt;
    let mut builder = fs::DirBuilder::new();
    builder.mode(0o700);
    builder
        .create(path)
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn create_private_directory(path: &Path) -> Result<(), HostAdapterError> {
    qiongli_windows_security::create_owner_only_directory(path)
        .map(|_| ())
        .map_err(|error| {
            HostAdapterError::PersistenceFailed(
                error.io_kind().unwrap_or(io::ErrorKind::PermissionDenied),
            )
        })
}

#[cfg(not(any(unix, windows)))]
fn create_private_directory(_path: &Path) -> Result<(), HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

#[cfg(unix)]
fn create_private_new_file(path: &Path) -> Result<File, HostAdapterError> {
    use std::os::unix::fs::OpenOptionsExt;
    OpenOptions::new()
        .create_new(true)
        .write(true)
        .mode(0o600)
        .open(path)
        .map_err(|error| {
            if error.kind() == io::ErrorKind::AlreadyExists {
                HostAdapterError::RecoveryRequired
            } else {
                HostAdapterError::PersistenceFailed(error.kind())
            }
        })
}

#[cfg(windows)]
fn create_private_new_file(path: &Path) -> Result<File, HostAdapterError> {
    qiongli_windows_security::create_owner_only_new_file(path).map_err(|error| {
        if error.io_kind() == Some(io::ErrorKind::AlreadyExists) {
            HostAdapterError::RecoveryRequired
        } else {
            HostAdapterError::PersistenceFailed(
                error.io_kind().unwrap_or(io::ErrorKind::PermissionDenied),
            )
        }
    })
}

#[cfg(not(any(unix, windows)))]
fn create_private_new_file(_path: &Path) -> Result<File, HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

#[cfg(unix)]
fn open_or_create_private_lock(path: &Path) -> Result<File, HostAdapterError> {
    use std::os::unix::fs::OpenOptionsExt;
    let file = OpenOptions::new()
        .create(true)
        .truncate(false)
        .read(true)
        .write(true)
        .mode(0o600)
        .open(path)
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))?;
    validate_private_file(path)?;
    Ok(file)
}

#[cfg(windows)]
fn open_or_create_private_lock(path: &Path) -> Result<File, HostAdapterError> {
    qiongli_windows_security::open_or_create_owner_only_lock(path).map_err(|error| {
        HostAdapterError::PersistenceFailed(
            error.io_kind().unwrap_or(io::ErrorKind::PermissionDenied),
        )
    })
}

#[cfg(not(any(unix, windows)))]
fn open_or_create_private_lock(_path: &Path) -> Result<File, HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

fn write_sync_file(file: &mut File, bytes: &[u8]) -> Result<(), HostAdapterError> {
    file.write_all(bytes)
        .and_then(|()| file.sync_all())
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))
}

#[cfg(unix)]
fn replace_file(
    source: &Path,
    destination: &Path,
    _replace_existing: bool,
) -> Result<(), HostAdapterError> {
    fs::rename(source, destination)
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn replace_file(
    source: &Path,
    destination: &Path,
    replace_existing: bool,
) -> Result<(), HostAdapterError> {
    qiongli_windows_security::move_file_write_through(source, destination, replace_existing)
        .map_err(|error| {
            HostAdapterError::PersistenceFailed(
                error.io_kind().unwrap_or(io::ErrorKind::PermissionDenied),
            )
        })
}

#[cfg(not(any(unix, windows)))]
fn replace_file(
    _source: &Path,
    _destination: &Path,
    _replace_existing: bool,
) -> Result<(), HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

#[cfg(unix)]
fn sync_directory(path: &Path) -> Result<(), HostAdapterError> {
    File::open(path)
        .and_then(|directory| directory.sync_all())
        .map_err(|error| HostAdapterError::PersistenceFailed(error.kind()))
}

#[cfg(windows)]
fn sync_directory(_path: &Path) -> Result<(), HostAdapterError> {
    Ok(())
}

#[cfg(not(any(unix, windows)))]
fn sync_directory(_path: &Path) -> Result<(), HostAdapterError> {
    Err(HostAdapterError::UnsupportedPlatform)
}

fn path_exists(path: &Path) -> Result<bool, HostAdapterError> {
    match fs::symlink_metadata(path) {
        Ok(_) => Ok(true),
        Err(error) if error.kind() == io::ErrorKind::NotFound => Ok(false),
        Err(error) => Err(HostAdapterError::PersistenceFailed(error.kind())),
    }
}

fn marketplace_path(home: &Path) -> PathBuf {
    MARKETPLACE_RELATIVE_PATH
        .iter()
        .fold(home.to_path_buf(), |path, component| path.join(component))
}

fn state_root_path(home: &Path) -> PathBuf {
    STATE_ROOT_RELATIVE_PATH
        .iter()
        .filter(|component| !component.is_empty())
        .fold(home.to_path_buf(), |path, component| path.join(component))
}

fn canonical_json<T: Serialize>(value: &T) -> Result<Vec<u8>, HostAdapterError> {
    serde_json_canonicalizer::to_vec(value).map_err(|_| HostAdapterError::ReceiptInvalid)
}

fn document_digest(value: &Value) -> Result<String, HostAdapterError> {
    value_digest(value)
}

fn value_digest(value: &Value) -> Result<String, HostAdapterError> {
    Ok(sha256_hex(&canonical_json(value)?))
}

fn sha256_hex(bytes: &[u8]) -> String {
    lower_hex(&Sha256::digest(bytes))
}

fn lower_hex(bytes: &[u8]) -> String {
    const HEX: &[u8; 16] = b"0123456789abcdef";
    let mut encoded = String::with_capacity(bytes.len() * 2);
    for byte in bytes {
        encoded.push(char::from(HEX[usize::from(byte >> 4)]));
        encoded.push(char::from(HEX[usize::from(byte & 0x0f)]));
    }
    encoded
}

fn next_generation(state: Option<&HostRegistrationStateV1>) -> Result<u64, HostAdapterError> {
    state
        .map_or(Some(1), |state| state.generation.checked_add(1))
        .filter(|generation| *generation <= JCS_MAX_SAFE_INTEGER)
        .ok_or(HostAdapterError::ReceiptInvalid)
}

fn lifecycle_disposition(
    kind: HostRegistrationLifecycleKind,
) -> HostRegistrationLifecycleDisposition {
    match kind {
        HostRegistrationLifecycleKind::Removed => HostRegistrationLifecycleDisposition::Removed,
        HostRegistrationLifecycleKind::RolledBack => {
            HostRegistrationLifecycleDisposition::RolledBack
        }
    }
}

fn already_lifecycle_disposition(
    kind: HostRegistrationLifecycleKind,
) -> HostRegistrationLifecycleDisposition {
    match kind {
        HostRegistrationLifecycleKind::Removed => {
            HostRegistrationLifecycleDisposition::AlreadyRemoved
        }
        HostRegistrationLifecycleKind::RolledBack => {
            HostRegistrationLifecycleDisposition::AlreadyRolledBack
        }
    }
}

fn valid_identifier(value: &str) -> bool {
    !value.is_empty()
        && value.len() <= 128
        && value.bytes().all(|byte| {
            byte.is_ascii_lowercase() || byte.is_ascii_digit() || matches!(byte, b'-' | b'_')
        })
}

fn valid_lower_hex(value: &str, len: usize) -> bool {
    value.len() == len
        && value
            .bytes()
            .all(|byte| byte.is_ascii_digit() || (b'a'..=b'f').contains(&byte))
}

#[cfg(unix)]
fn has_lexical_traversal(path: &Path) -> bool {
    use std::os::unix::ffi::OsStrExt;
    path.as_os_str()
        .as_bytes()
        .split(|byte| *byte == b'/')
        .any(|component| component == b"." || component == b"..")
}

#[cfg(windows)]
fn has_lexical_traversal(path: &Path) -> bool {
    use std::os::windows::ffi::OsStrExt;
    path.as_os_str()
        .encode_wide()
        .collect::<Vec<_>>()
        .split(|unit| matches!(*unit, 47 | 92))
        .any(|component| component == [46] || component == [46, 46])
}

#[cfg(not(any(unix, windows)))]
fn has_lexical_traversal(path: &Path) -> bool {
    path.components().any(|component| {
        matches!(
            component,
            std::path::Component::CurDir | std::path::Component::ParentDir
        )
    })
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
