const NOW: u64 = 1_750_100_000;

static NEXT_FIXTURE: AtomicU64 = AtomicU64::new(0);

static PACK: OnceLock<BuiltResourcePack> = OnceLock::new();

struct Fixture {
    container: PathBuf,
    home: PathBuf,
}

impl Drop for Fixture {
    fn drop(&mut self) {
        let _ = fs::remove_dir_all(&self.container);
    }
}

fn test_artifact() -> ArtifactIdentityV1 {
    ArtifactIdentityV1 {
        product: ProductId::Qiongli,
        version: "2.0.0-alpha.1".to_string(),
        channel: ReleaseChannel::Alpha,
        profile: CapabilityProfile::Lite,
        os: OperatingSystem::current().expect("test OS must be supported"),
        arch: Architecture::current().expect("test architecture must be supported"),
        installer_kind: InstallerKind::PluginBundle,
    }
}

fn test_binary_digest() -> String {
    sha256_hex(TEST_BINARY_BYTES)
}

fn verified_test_grant(artifact: &ArtifactIdentityV1) -> (VerifiedLaunchGrant, TrustedPublicKey) {
    let binary_digest = test_binary_digest();
    let grant = LaunchGrantV1 {
        schema_version: 1,
        generation: 9,
        artifact: artifact.clone(),
        binary_sha256: binary_digest.clone(),
        resource_pack_sha256: test_pack().pack_sha256().to_string(),
        allowed_modes: vec![GrantMode::LiteMcp, GrantMode::FullMcp],
        integration_scopes: vec![TEST_SCOPE],
        not_before_unix: NOW - 60,
        expires_at_unix: NOW + 3_600,
    };
    let signing_key = SigningKey::from_bytes(&[7_u8; 32]);
    let signature = signing_key.sign(&launch_grant_signing_bytes(&grant).unwrap());
    let signed = SignedLaunchGrantV1 {
        grant,
        signature: GrantSignatureV1 {
            algorithm: SignatureAlgorithm::Ed25519,
            key_id: TEST_KEY.to_string(),
            value_hex: encode_hex(&signature.to_bytes()),
        },
    };
    let trusted = TrustedPublicKey::new(TEST_KEY, signing_key.verifying_key().to_bytes()).unwrap();
    let context = GrantVerificationContext {
        now_unix: NOW,
        minimum_generation: 9,
        expected_artifact: artifact,
        binary_sha256: &binary_digest,
        resource_pack_sha256: test_pack().pack_sha256(),
        requested_mode: GrantMode::FullMcp,
        requested_scope: TEST_SCOPE,
    };
    let verified = signed
        .verify(std::slice::from_ref(&trusted), &context)
        .expect("Host test grant must verify");
    (verified, trusted)
}

#[cfg(not(unix))]
fn set_test_executable_mode(_path: &Path) {}

fn test_pack() -> &'static qiongli_content::LoadedResourcePack<'static> {
    static LOADED: OnceLock<qiongli_content::LoadedResourcePack<'static>> = OnceLock::new();
    let built = PACK.get_or_init(|| {
        const DIRECTORIES: [&str; 12] = [
            ".claude-plugin",
            ".codex-plugin",
            "distribution",
            "mcp-contracts",
            "roles",
            "schemas",
            "skills",
            "standards",
            "subjects",
            "templates",
            "venue-profiles",
            "workflow",
        ];
        let source = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join(PACK_SOURCE);
        let _ = fs::remove_dir_all(&source);
        fs::create_dir_all(&source).expect("Host pack source must create");
        for directory in DIRECTORIES {
            fs::create_dir(source.join(directory)).expect("canonical directory must create");
            match directory {
                ".claude-plugin" => {
                    fs::write(source.join(".claude-plugin/plugin.json"), MANIFEST_TEMPLATE)
                        .expect("Claude manifest must write")
                }
                ".codex-plugin" => fs::write(
                    source.join(".codex-plugin/plugin.json"),
                    br#"{"name":"qiongli","version":"2.0.0-alpha.1","skills":"./"}"#,
                )
                .expect("Codex manifest must write"),
                "workflow" => fs::write(
                    source.join("workflow/SKILL.md"),
                    b"---\nname: qiongli\ndescription: test\n---\n",
                )
                .expect("Host skill must write"),
                _ => fs::write(
                    source.join(directory).join("entry.txt"),
                    directory.as_bytes(),
                )
                .expect("canonical entry must write"),
            }
        }
        fs::write(source.join("skills-core.md"), b"core\n").unwrap();
        fs::write(source.join("skills-summary.md"), b"summary\n").unwrap();
        let resources = collect_canonical_sources(&source)
            .expect("synthetic content must collect for Host tests");
        build_resource_pack(
            &ResourcePackBuildMetadata {
                pack_id: "qiongli-core".to_string(),
                content_version: "1.19.0-beta.1".to_string(),
                source_commit: "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa".to_string(),
                compatible_product: CompatibleProduct {
                    minimum: "2.0.0-alpha.1".to_string(),
                    maximum_exclusive: "3.0.0".to_string(),
                },
            },
            &resources,
        )
        .inspect(|_| {
            let _ = fs::remove_dir_all(source);
        })
        .expect("Host test pack must build")
    });
    LOADED.get_or_init(|| {
        load_resource_pack(built.core_bytes(), built.pack_sha256())
            .expect("Host test pack must load")
    })
}

#[test]
fn repair_restores_only_a_receipt_owned_missing_entry() {
    let fixture = Fixture::with_source("repair");
    let (plan, approval, executor) = fixture.plan();
    executor.apply(&plan, &approval, NOW + 1).unwrap();
    let without = remove_marketplace_entry(&fixture.marketplace()).unwrap();
    fixture.write_marketplace(&without);
    assert_eq!(
        discover_host_user(&fixture.home)
            .unwrap()
            .summary
            .registration,
        HostRegistrationState::Drifted
    );
    let repaired = executor.repair(&plan, &approval, NOW + 2).unwrap();
    assert_eq!(repaired.disposition, HostRegistrationDisposition::Repaired);
    assert!(executor.verify().is_ok());
    assert_eq!(
        executor.rollback(NOW + 3).unwrap().disposition,
        HostRegistrationLifecycleDisposition::RolledBack
    );
}

#[test]
fn malformed_marketplace_and_incomplete_approval_are_rejected() {
    let fixture = Fixture::with_source("invalid");
    let path = marketplace_path(&fixture.home);
    prepare_marketplace_parent(&path).unwrap();
    let mut file = create_private_new_file(&path).unwrap();
    write_sync_file(&mut file, b"{not-json").unwrap();
    drop(file);
    assert_eq!(
        discover_host_user(&fixture.home).unwrap_err(),
        HostAdapterError::MarketplaceInvalid
    );

    fs::remove_file(path).unwrap();
    let artifact = ArtifactIdentityV1 {
        product: ProductId::Qiongli,
        version: "2.0.0-alpha.1".to_string(),
        channel: ReleaseChannel::Alpha,
        profile: CapabilityProfile::Lite,
        os: OperatingSystem::current().unwrap(),
        arch: Architecture::current().unwrap(),
        installer_kind: InstallerKind::PortableArchive,
    };
    assert!(artifact.validate().is_ok());
    let (plan, _, _) = fixture.plan();
    assert_eq!(
        approve_install_plan(
            &plan,
            &[
                ApprovalRequirement::FilesystemWrite,
                ApprovalRequirement::ClientConfigChange
            ],
            NOW
        )
        .unwrap_err(),
        crate::TransactionError::InvalidApproval
    );
}

#[test]
fn post_activation_failure_restores_prior_document_or_retains_recovery_evidence() {
    let restored = Fixture::with_source("rollback-restored");
    let target = discover_host_user(&restored.home).unwrap();
    let next = insert_marketplace_entry(&target.marketplace.document).unwrap();
    let journal = HostRegistrationJournalV1 {
        schema_version: HOST_ADAPTER_SCHEMA_VERSION,
        transaction_id: "rollback-restored".to_string(),
        kind: HostJournalKind::Apply,
        prior_marketplace_present: target.marketplace.present,
        prior_marketplace: target.marketplace.document.clone(),
        prior_marketplace_sha256: target.marketplace.digest_sha256.clone(),
        next_marketplace_sha256: document_digest(&next).unwrap(),
        prior_state_sha256: None,
        started_at_unix: NOW,
    };
    persist_new_journal(&target.state_root, &journal).unwrap();
    activate_marketplace(
        &target.marketplace_path,
        &target.marketplace,
        &next,
        &journal.transaction_id,
    )
    .unwrap();
    assert_eq!(
        rollback_after_activation::<()>(
            &target,
            &journal,
            HostAdapterError::PersistenceFailed(io::ErrorKind::PermissionDenied)
        )
        .unwrap_err(),
        HostAdapterError::PersistenceFailed(io::ErrorKind::PermissionDenied)
    );
    assert!(!marketplace_path(&restored.home).exists());
    assert!(!target.state_root.join(JOURNAL_FILE_NAME).exists());

    let ambiguous = Fixture::with_source("rollback-ambiguous");
    let target = discover_host_user(&ambiguous.home).unwrap();
    let next = insert_marketplace_entry(&target.marketplace.document).unwrap();
    let journal = HostRegistrationJournalV1 {
        schema_version: HOST_ADAPTER_SCHEMA_VERSION,
        transaction_id: "rollback-ambiguous".to_string(),
        kind: HostJournalKind::Apply,
        prior_marketplace_present: target.marketplace.present,
        prior_marketplace: target.marketplace.document.clone(),
        prior_marketplace_sha256: target.marketplace.digest_sha256.clone(),
        next_marketplace_sha256: document_digest(&next).unwrap(),
        prior_state_sha256: None,
        started_at_unix: NOW,
    };
    persist_new_journal(&target.state_root, &journal).unwrap();
    activate_marketplace(
        &target.marketplace_path,
        &target.marketplace,
        &next,
        &journal.transaction_id,
    )
    .unwrap();
    let mut concurrent = next;
    concurrent["concurrent"] = Value::Bool(true);
    ambiguous.write_marketplace(&concurrent);
    assert_eq!(
        rollback_after_activation::<()>(
            &target,
            &journal,
            HostAdapterError::PersistenceFailed(io::ErrorKind::PermissionDenied)
        )
        .unwrap_err(),
        HostAdapterError::RecoveryRequired
    );
    assert_eq!(ambiguous.marketplace()["concurrent"], true);
    assert!(target.state_root.join(JOURNAL_FILE_NAME).is_file());

    let state_ambiguous = Fixture::with_source("state-ambiguous");
    let target = discover_host_user(&state_ambiguous.home).unwrap();
    let next = insert_marketplace_entry(&target.marketplace.document).unwrap();
    let journal = HostRegistrationJournalV1 {
        schema_version: HOST_ADAPTER_SCHEMA_VERSION,
        transaction_id: "state-ambiguous".to_string(),
        kind: HostJournalKind::Apply,
        prior_marketplace_present: target.marketplace.present,
        prior_marketplace: target.marketplace.document.clone(),
        prior_marketplace_sha256: target.marketplace.digest_sha256.clone(),
        next_marketplace_sha256: document_digest(&next).unwrap(),
        prior_state_sha256: None,
        started_at_unix: NOW,
    };
    persist_new_journal(&target.state_root, &journal).unwrap();
    activate_marketplace(
        &target.marketplace_path,
        &target.marketplace,
        &next,
        &journal.transaction_id,
    )
    .unwrap();
    assert_eq!(
        recover_after_state_failure::<()>(
            &target,
            &journal,
            HostAdapterError::PersistenceFailed(io::ErrorKind::PermissionDenied)
        )
        .unwrap_err(),
        HostAdapterError::RecoveryRequired
    );
    assert!(!marketplace_path(&state_ambiguous.home).exists());
    assert!(target.state_root.join(JOURNAL_FILE_NAME).is_file());
}

fn encode_hex(bytes: &[u8]) -> String {
    lower_hex(bytes)
}

#[cfg(unix)]
fn create_private_test_directory(path: &Path) {
    use std::os::unix::fs::DirBuilderExt;
    let mut builder = fs::DirBuilder::new();
    builder.mode(0o700);
    builder
        .create(path)
        .expect("private test directory must create");
}

#[cfg(windows)]
fn create_private_test_directory(path: &Path) {
    qiongli_windows_security::create_owner_only_directory(path)
        .expect("private test directory must create");
}
