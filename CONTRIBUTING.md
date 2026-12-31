# Contributing to Qiongli

Start with the
[Qiongli 2 master roadmap](docs/superpowers/roadmaps/2026-08-02-qiongli-2-research-harness-master-roadmap.md).
It owns product direction, ordering, and the current execution horizon. The
[program ledger](docs/superpowers/roadmaps/qiongli-program-ledger-v1.json) owns
task state and accepted evidence. The current implementation plan selects a
bounded user outcome from that roadmap; existing `.trellis/` records remain
project knowledge without requiring Trellis skills or a task lifecycle.

## Development and integration

Codex is the reference Host for new behavior, Skill interaction and primary
verification. Claude Code and other Agents adapt the shared contracts and retain
focused compatibility checks. An adapter limitation does not redefine the Codex
workflow or block independent Codex development. Host priority does not select
or replace the user's model, and does not change package platform coverage.

Default loop: create a local branch from `2.x` → edit → affected **Focused**
checks → review and commit → merge locally into `2.x` → next increment.
No PR, remote CI wait, post-merge suite, package acceptance or phase sign-off
is required for routine development. Integrate one complete behavior at a time.

The main Agent can implement, review and check directly. Reuse the current short
plan; routine fixes need no new task, PRD, journal or duplicate evidence report.
Record tests and remaining gaps once at the integration boundary. Source progress
can continue while a separate live Host, package or program acceptance claim is
pending. Acceptance status is not a prerequisite for independent implementation.

For 2.x content and contract checks, run `python3 scripts/check_research_2x.py` (Python 3.12 with PyYAML, Rust and Node.js).

Run only affected tests while editing. Reuse results until their code,
dependencies or inputs change; commits and local merges do not themselves
require rerunning them. Security, authorization, schema, path, ownership and
data-loss changes retain their immediate negative checks.

The maintainer's local-development instruction covers branch creation, scoped
commits and local merges for the requested outcome. Follow the
[delivery checklist](.github/delivery-checklists.md) without asking at each step.
Use `git merge --ff-only <branch>` into local `2.x`; if it has advanced, merge
`2.x` into the feature branch, resolve conflicts and check the affected combined
behavior first. Run the fast frozen-source guard before merging; reuse existing
local test results when their inputs are unchanged.

Push, remote-rule changes, research-data access and publication remain separately
scoped actions. Existing GitHub protection applies only when synchronizing with
the remote and does not block local development.

Keep changes in their canonical boundary:

- academic content: `content/`;
- native Qiongli 2 source: `packages/qiongli-native/`;
- stable command wrappers: `scripts/`, with implementations in `tooling/scripts/`;
- generated plugin/package payloads: regenerate through the supported
  materialization workflow; never edit generated copies directly.

For writing/content-only changes, the fast routing projection is
`PYTHONPATH=packages/python-qiongli/src python3 -m unittest tests.test_cross_platform_routing_grill_contract`.
It materializes actual portable resources. Full Plugin assembly remains in
`tests.test_materialize_distribution_payloads`; its Plugin test builds the Lite
binary and verifies both stable/next payloads. A cold build can exceed five
minutes; allow a build-appropriate observation window instead of weakening the
checks or changing product timeouts. Native embedded-pack tests remain relevant
when canonical content and its lock change.

Before a cold binary build, run
`python3 tooling/scripts/check_build_cache_budget.py`. The local default budget
is 16 GiB for the listed regenerable dependency/incremental caches and at least
8 GiB free; both limits are explicit options. This read-only check fails when
over budget or measurement is incomplete. It never deletes anything and is not
a guarantee of peak build usage. Inspect its named cache paths before a separately
authorized cleanup, stop active builders first, and preserve released binaries,
other target trees and research data. Reuse valid build caches; use
`CARGO_INCREMENTAL=0` for bounded cold test runs when incremental reuse is unneeded.

## Optional remote verification

A PR is created only when explicitly requested for remote collaboration; use the
[optional template](.github/pull_request_template.md). The existing PR-triggered
CI remains available with these scopes, but is not a local merge prerequisite:

- CLI: headless workspace tests on Linux, macOS and Windows; format and CLI
  Clippy once on Linux. `qiongli-ui`'s GUI tests are excluded from headless work.
- Desktop: shared native source/build or desktop/frontend changes add Linux
  desktop consumer tests and Clippy. Dedicated CLI/MCP paths skip the renderer.
- Lite: changes to Lite, its shared runtime dependencies or unknown/tooling
  inputs add compatibility tests; CLI app-only work skips the separate package.
- Non-runtime docs/process/evidence use lightweight Linux jobs under the same
  required native context names; their logs explicitly report skipped native
  work, rather than claiming macOS/Windows test evidence. Unknown,
  workflow, fixture and empty changes conservatively include desktop and Lite.

Manual `native-ci.yml` dispatch defaults to `profile=cli`: headless tests on
Linux, macOS and Windows, plus Lite compatibility. Select `-f profile=full` only
for the retained desktop/capacity/Community Alpha qualification. The full profile
preserves its existing package, lifecycle and exact-source promotion gates;
it is not needed for a CLI release.

`native-cli-distribution.yml` and Cargo qualification no longer run on branch
pushes ([ADR 0242](docs/architecture/decisions/0242-explicit-candidate-ci-scheduling.md)).
Dispatch an explicit candidate when its packages are needed. Release
Automation dispatches the immutable tag's complete four-target distribution;
Cargo still qualifies every target before publication and verifies public installs
afterward. This avoids building the same source on both `main` push and release
dispatch. Distribution packages and install receipts expire from Actions after
seven days; rerun an expired candidate rather than treating missing artifacts as
evidence. Published GitHub Release assets are unaffected.

The remote ruleset and context names remain unchanged; local merges do not
trigger them. Do not open a PR or change remote protection merely to complete
local development. Full desktop matrices, packages, live Hosts and capacity
measurements belong to a named candidate, not every extraction increment.

## Builds

For the retained desktop target, use [Local Desktop Development and Packaging](docs/development/local-desktop-build.md)
for the macOS, Windows, and Linux build loop. Record the exact source and named
target. Cross-compilation proves compilation only; it does not claim target-native
runtime, signing, installer, or release acceptance.

## Releases

Current installation pages follow the **published stable release**, independently
of the development workspace version. After publication, update the English and
Chinese README, documentation home and installation guide together. Keep the
four archive links, `SHA256SUMS`, release-note links and pinned npm/pip/Cargo
examples on that release. Do not update historical release notes or point these
pages at unpublished candidates. The legacy download-section updater does not
maintain the native CLI pages.

Run `npm run docs:check-install` to compare these six pages with GitHub's latest
published stable release and its checksum list. Evaluation Truth runs the same
read-only check, fetching the API metadata with its read-only GitHub token;
unavailable metadata fails rather than reporting success.
This checks public asset metadata and checksum coverage, not binary execution,
registry installation or Host readiness. For an offline replay, retain the full
GitHub release API JSON and original `SHA256SUMS` bytes, then run:

```sh
python3 tooling/scripts/check_native_install_docs.py \
  --release-json <saved-release.json> --checksums <saved-SHA256SUMS>
```

An offline pass covers that supplied release snapshot, not the current latest
release. Supplying only `--release-json` still downloads its checksum list.
All modes leave source, user settings and release state unchanged.

`main` carries the integrated native product and is the stable release source.
`2.x` remains the development and prerelease source. An authorized main cutover
integrates the reviewed 2.x tree, then checks the merged product. Do not merge
native code into `dev` or `release/1.x-python` (ADR 0227).

Release work starts from an explicit release task on a clean `2.x` or `main`.
Follow the Release section of the delivery checklist and run the existing owner:

```bash
./scripts/release_ready.sh --cli-github --version <version> --staging-dir <new-external-dir>
```

CI supplies evidence. A named human release decision authorizes publication, and
a separate decision authorizes announcement.

The CLI lane builds no App and requires no Community Alpha signing key. It
qualifies current-target CLI assets and npm/wheel installs; three-platform CI
uses `native-cli-distribution.yml`. For an unattended native release, push an immutable tag containing the reviewed
release notes, then dispatch the existing workflow at that tag:

```sh
gh workflow run release-automation.yml --ref v2.0.0-beta.2 -f mode=post -f tag=v2.0.0-beta.2
```

Use the actual new version for both values. The action waits for that tag's
three-platform distribution run, verifies its assets, creates the GitHub Release
and checks its public downloads before dispatching npm, PyPI and Cargo publishers.
It refuses existing releases and never replaces published assets. The registry
jobs keep their environments, credentials and exact-source gates. An accepted
dispatch is not proof that publication has finished. Publication uses
an immutable tag and `gh release`, followed by public download verification.
The existing npm/PyPI workflows publish native assets on a published GitHub
Release after exact-source CI checks; npm prereleases use `next`, and PyPI uses
PEP 440 aN/bN versions. Stable tags must equal the frozen remote `main` head;
the same verified pipeline publishes a non-prerelease GitHub Release, npm
`latest`, and the matching stable PyPI/Cargo version. A main push neither builds
distribution packages nor publishes; the explicit tag dispatch owns qualification.
The frozen Python package is never a native PyPI
input. Native CLI-local and Marketplace Plugin identities follow the release channel
(ADRs 0228/0229): the 2.0.1 transition retains Next identities and the public
source-status v1 interface. The planned 2.1 cutoff uses qiongli for stable and
qiongli-next for Alpha/Beta, with v2 output and tested old-installation migration.
Removing v1 output does not remove verified legacy receipt readers. External
Marketplace catalog promotion remains a separate action. Cargo uses `publish-cargo.yml` and the staged workspace
(ADR 0221), with native archive checks before upload and registry install checks
afterward. Cargo publication runs through GitHub Actions using the
`CARGO_REGISTRY_TOKEN` repository or `crates-io` environment secret. A missing
token fails the publication job; do not fall back to local publication.
Manual dispatch with `verify_public=true` only checks an already published
version. Trusted Publishing migration is deferred.
Managed-product activation remains
separate. See [ADR 0220](docs/architecture/decisions/0220-three-platform-cli-registry-distribution.md) and
[ADR 0219](docs/architecture/decisions/0219-cli-github-release-distribution.md).
Omit `--cli-github` only for the retained legacy/desktop diagnostic lanes.
