use crate::{ClientKind, IntegrationScope};
use serde::{Deserialize, Serialize};
use serde_json::Value;

const PLUGIN_MANIFEST_PATH: &str = ".codex-plugin/plugin.json";
const OTHER_PLUGIN_MANIFEST_PATH: &str = ".claude-plugin/plugin.json";
const LOCAL_MARKETPLACE_PATH: &str = ".agents/plugins/marketplace.json";
const CONFIG_HOME_ENV: &str = "QIONGLI_CONFIG_HOME";
const CONTENT_ROOT_DOMAIN: &[u8] = b"qiongli-codex-plugin-bundle-content-root-v1\0";
const HOST: &str = "codex";
const SCOPE: IntegrationScope = IntegrationScope::CodexLocal;
const CLIENT: ClientKind = ClientKind::Codex;
const RECEIPT_NAME: &str = ".qiongli-codex-plugin-bundle.json";
const ADAPTER_PATH: &str = "distribution/host-codex.md";
const ADAPTER_HEADING: &str = "## Codex Native Host Adapter";
const WRAPPERS: bool = true;
const TARGET_NAME: &str = "CodexPluginBundleTarget";
const TARGET_PATH: &str = "<approved-codex-plugin-bundle>";

macro_rules! error_code {
    ($suffix:literal) => {
        concat!("codex-plugin-bundle-", $suffix)
    };
}

fn marketplace_source() -> Value {
    serde_json::json!({"source": "local", "path": "./"})
}

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
struct McpServer {
    command: String,
    args: Vec<String>,
    cwd: String,
    env_vars: Vec<String>,
    startup_timeout_sec: u64,
    tool_timeout_sec: u64,
}

fn mcp_server(binary_path: &str, args: Vec<String>) -> McpServer {
    McpServer {
        command: format!("./{binary_path}"),
        args,
        cwd: ".".to_string(),
        env_vars: vec![CONFIG_HOME_ENV.to_string()],
        startup_timeout_sec: 20,
        tool_timeout_sec: 60,
    }
}

// Keep the two public receipt and target types distinct at compile time.
mod builder {
    include!("plugin_bundle.rs");
}
pub use builder::{
    PLUGIN_BUNDLE_RECEIPT_FILE as CODEX_PLUGIN_BUNDLE_RECEIPT_FILE,
    PLUGIN_BUNDLE_RECEIPT_SCHEMA_VERSION as CODEX_PLUGIN_BUNDLE_RECEIPT_SCHEMA_VERSION,
    PluginBundleEntryV1 as CodexPluginBundleEntryV1, PluginBundleError as CodexPluginBundleError,
    PluginBundleKind as CodexPluginBundleKind, PluginBundleReceiptV1 as CodexPluginBundleReceiptV1,
    PluginBundleTarget as CodexPluginBundleTarget,
    VerifiedPluginBundle as VerifiedCodexPluginBundle,
    approve_plugin_bundle_target as approve_codex_plugin_bundle_target,
    compose_local_plugin_source as compose_local_codex_plugin_source,
    compose_local_plugin_source_with_hooks as compose_local_codex_plugin_source_with_hooks,
    compose_local_plugin_source_with_language as compose_local_codex_plugin_source_with_language,
    compose_plugin_bundle as compose_codex_plugin_bundle,
    compose_plugin_bundle_with_overrides as compose_codex_plugin_bundle_with_overrides,
    remove_local_plugin_source as remove_local_codex_plugin_source,
    remove_plugin_bundle as remove_codex_plugin_bundle,
    replace_plugin_bundle_with_overrides as replace_codex_plugin_bundle_with_overrides,
    verify_local_plugin_source as verify_local_codex_plugin_source,
    verify_plugin_bundle as verify_codex_plugin_bundle,
};
