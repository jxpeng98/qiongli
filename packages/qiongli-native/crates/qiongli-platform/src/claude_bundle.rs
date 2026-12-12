use crate::{ClientKind, IntegrationScope};
use serde::{Deserialize, Serialize};
use serde_json::Value;

const PLUGIN_MANIFEST_PATH: &str = ".claude-plugin/plugin.json";
const OTHER_PLUGIN_MANIFEST_PATH: &str = ".codex-plugin/plugin.json";
const LOCAL_MARKETPLACE_PATH: &str = ".claude-plugin/marketplace.json";
const CONTENT_ROOT_DOMAIN: &[u8] = b"qiongli-claude-plugin-bundle-content-root-v1\0";
const HOST: &str = "claude";
const SCOPE: IntegrationScope = IntegrationScope::ClaudeCodeLocal;
const CLIENT: ClientKind = ClientKind::ClaudeCode;
const RECEIPT_NAME: &str = ".qiongli-claude-plugin-bundle.json";
const ADAPTER_PATH: &str = "distribution/host-claude.md";
const ADAPTER_HEADING: &str = "## Claude Code Native Host Adapter";
const WRAPPERS: bool = false;
const TARGET_NAME: &str = "ClaudePluginBundleTarget";
const TARGET_PATH: &str = "<approved-claude-plugin-bundle>";

macro_rules! error_code {
    ($suffix:literal) => {
        concat!("claude-plugin-bundle-", $suffix)
    };
}

fn marketplace_source() -> Value {
    Value::String("./".to_string())
}

#[derive(Clone, Debug, Deserialize, Eq, PartialEq, Serialize)]
#[serde(deny_unknown_fields)]
struct McpServer {
    command: String,
    args: Vec<String>,
}

fn mcp_server(binary_path: &str, args: Vec<String>) -> McpServer {
    McpServer {
        command: format!("${{CLAUDE_PLUGIN_ROOT}}/{binary_path}"),
        args,
    }
}

// Keep the two public receipt and target types distinct at compile time.
mod builder {
    include!("plugin_bundle.rs");
}
pub use builder::{
    PLUGIN_BUNDLE_RECEIPT_FILE as CLAUDE_PLUGIN_BUNDLE_RECEIPT_FILE,
    PLUGIN_BUNDLE_RECEIPT_SCHEMA_VERSION as CLAUDE_PLUGIN_BUNDLE_RECEIPT_SCHEMA_VERSION,
    PluginBundleEntryV1 as ClaudePluginBundleEntryV1, PluginBundleError as ClaudePluginBundleError,
    PluginBundleKind as ClaudePluginBundleKind,
    PluginBundleReceiptV1 as ClaudePluginBundleReceiptV1,
    PluginBundleTarget as ClaudePluginBundleTarget,
    VerifiedPluginBundle as VerifiedClaudePluginBundle,
    approve_plugin_bundle_target as approve_claude_plugin_bundle_target,
    compose_local_plugin_source as compose_local_claude_plugin_source,
    compose_local_plugin_source_with_hooks as compose_local_claude_plugin_source_with_hooks,
    compose_local_plugin_source_with_language as compose_local_claude_plugin_source_with_language,
    compose_plugin_bundle as compose_claude_plugin_bundle,
    compose_plugin_bundle_with_overrides as compose_claude_plugin_bundle_with_overrides,
    remove_local_plugin_source as remove_local_claude_plugin_source,
    remove_plugin_bundle as remove_claude_plugin_bundle,
    replace_plugin_bundle_with_overrides as replace_claude_plugin_bundle_with_overrides,
    verify_local_plugin_source as verify_local_claude_plugin_source,
    verify_plugin_bundle as verify_claude_plugin_bundle,
};
