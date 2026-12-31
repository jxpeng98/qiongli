//! Combine the Host's installed inventory with its exact local cache versions.
use std::collections::BTreeMap;
use std::path::Path;
use std::time::Duration;

use crate::command::CommandEnvironment;

use serde_json::{Value, json};

use super::MARKETPLACE;

pub(super) fn supports_installed_api(environment: &CommandEnvironment, executable: &Path) -> bool {
    // Discovery may describe another installed CLI or the desktop app. Check
    // the executable that will actually receive the inventory request.
    crate::desktop::bounded_host_os_command_with_timeout(
        environment,
        executable,
        &["--version".into()],
        Duration::from_secs(5),
    )
    .ok()
    .and_then(|output| semver::Version::parse(output.trim().strip_prefix("codex-cli ")?).ok())
    .is_some_and(|version| version >= semver::Version::new(0, 172, 0))
}

pub(super) fn combine(overview: &Value, scoped: &Value) -> Result<Value, &'static str> {
    const INVALID: &str = "local-host-inventory-invalid";
    const CHANGED: &str = "local-host-precondition-changed";
    if let Some(errors) = overview.get("marketplaceLoadErrors")
        && !errors.as_array().ok_or(INVALID)?.is_empty()
    {
        return Err(INVALID);
    }
    let mut local = BTreeMap::new();
    for plugin in scoped["installed"].as_array().ok_or(INVALID)? {
        let id = plugin["pluginId"].as_str().ok_or(INVALID)?;
        if plugin["installed"] != true || local.insert(id, plugin).is_some() {
            return Err(INVALID);
        }
    }
    let mut installed = BTreeMap::new();
    for market in overview["marketplaces"].as_array().ok_or(INVALID)? {
        let name = market["name"].as_str().ok_or(INVALID)?;
        for plugin in market["plugins"].as_array().ok_or(INVALID)? {
            let id = plugin["id"].as_str().ok_or(INVALID)?;
            let enabled = plugin["enabled"].as_bool().ok_or(INVALID)?;
            if plugin["installed"] != true || id.rsplit_once('@').map(|(_, m)| m) != Some(name) {
                return Err(INVALID);
            }
            let row = if name == MARKETPLACE {
                let cached = local.remove(id).ok_or(CHANGED)?;
                if cached["enabled"].as_bool() != Some(enabled) {
                    return Err(CHANGED);
                }
                cached.clone()
            } else {
                json!({"pluginId": id, "enabled": enabled})
            };
            if installed.insert(id, row).is_some() {
                return Err(INVALID);
            }
        }
    }
    if !local.is_empty() {
        return Err(CHANGED);
    }
    Ok(json!({"installed": installed.into_values().collect::<Vec<_>>() }))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::managed_operation::ManagedIntegrationTargetV1;
    use crate::plugin_host::enabled_conflicts;
    use crate::plugin_source::plugin_id;

    fn overview() -> Value {
        json!({"marketplaceLoadErrors":[], "marketplaces":[
            {"name":MARKETPLACE,"plugins":[{"id":plugin_id(),"enabled":true,
                "installed":true,"version":null,"localVersion":"2.6.4"}]},
            {"name":"other","plugins":[{"id":"qiongli@other","installed":true,"enabled":true}]}
        ]})
    }

    fn scoped() -> Value {
        json!({"installed":[{"pluginId":plugin_id(),"enabled":true,"installed":true,
            "version":"2.5.1","source":{"source":"local","path":"/source"}}]})
    }

    #[test]
    fn keeps_cached_version_and_cross_market_conflicts() {
        let inventory = combine(&overview(), &scoped()).unwrap();
        assert!(
            inventory["installed"]
                .as_array()
                .unwrap()
                .contains(&scoped()["installed"][0])
        );
        assert_eq!(
            enabled_conflicts(ManagedIntegrationTargetV1::Codex, &inventory).unwrap(),
            ["qiongli@other"]
        );
    }

    #[test]
    fn rejects_partial_or_changed_inventory() {
        assert_eq!(
            combine(&json!({"marketplaces":[]}), &json!({"installed":[]})).unwrap(),
            json!({"installed":[]})
        );
        let mut partial = overview();
        partial["marketplaceLoadErrors"] = json!([{"message":"fixture"}]);
        assert_eq!(
            combine(&partial, &scoped()),
            Err("local-host-inventory-invalid")
        );
        let mut changed = scoped();
        changed["installed"][0]["enabled"] = json!(false);
        assert_eq!(
            combine(&overview(), &changed),
            Err("local-host-precondition-changed")
        );
        assert_eq!(
            combine(&overview(), &json!({"installed":[]})),
            Err("local-host-precondition-changed")
        );
        assert_eq!(
            combine(
                &json!({"marketplaces":[],"marketplaceLoadErrors":[]}),
                &scoped()
            ),
            Err("local-host-precondition-changed")
        );
    }
}
