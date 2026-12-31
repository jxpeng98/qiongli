# Qiongli 2 CLI-First Replacement Master Roadmap

Status: authority for program direction, ordering, milestones, and the current
execution horizon. Live task state and exact evidence are owned by the
[program ledger](qiongli-program-ledger-v1.json) and rendered in the generated
[current program index](qiongli-current-program-index.md); remaining release
qualification stays independently evidence-gated

Decision date: August 2, 2026

Target branch: `2.x`

Live execution projection: generated from the program ledger

Planning horizon: stabilize the released native CLI 2.0 baseline, qualify its
research journeys, and select bounded research-harness expansion. Broader 1.19
replacement and retirement retain their own evidence gates.

## 1. Purpose and authority

本路线图先把现有 Rust-native CLI、Plugin/Skills、Lite/Full MCP、Zotero 和
Academic Graph v1 收敛为不依赖本产品窗口的替代主线；Desktop 暂留维护，再进入
Typed Kernel、Evidence/Reproducibility 和机构级科研治理扩张。

它解决三个问题：

1. 旧主路线图已经混合了架构决策、迁移历史、当前状态和发布收据，无法继续作为
   清晰的未来执行队列；
2. Qiongli 的平台安全、事务和跨客户端连续性已经较成熟，但证据真实性、可复现性和
   科研质量评测仍明显落后；
3. 未来工作需要先证明用户可迁移、可使用、可回滚，再按依赖和可验证指标扩张，
   而不是继续按功能页面或 Agent 数量扩张。

权威关系如下：

- Archived implementation record
  `.trellis/tasks/archive/2026-08/08-10-close-alpha3-first-usable-spine/prd.md`
  记录已闭合的
  first-usable 范围与聚焦检查；后续工作复用当前执行计划，复杂的新目标才需要
  一份简短计划，不再要求 Trellis task，也不得复制本文件的 249 个长期 Task ID；
- [Alpha 3 completion plan](../plans/2026-08-01-qiongli-alpha3-completion-and-release.md)
  控制 M0 的 release state machine，但不再充当日常任务队列；
- [Alpha 3 acceptance ledger](../acceptance/2026-08-01-qiongli-alpha3-readiness.md)
  继续控制 Alpha 3 的证据与发布授权；
- 已接受 ADR 继续控制架构边界，尤其是 Tauri/Svelte presentation、
  CLI-first / External Host execution under ADR 0218、版本化状态和 1.x replacement
  migration；
- 本文件控制跨版本优先级、依赖、版本切片与 Stable 进入门；
- [Program ledger](qiongli-program-ledger-v1.json) controls the six live task
  states, dependencies and exact acceptance evidence; the generated
  [current index](qiongli-current-program-index.md) is the review surface, and
  checklist marks in this file are presentation only；
- 旧路线图和计划保留为历史设计与验收记录，不再通过追加“当前状态”来控制未来队列。

## Current execution horizon — December 31, 2026

The [v2.7.0 release record](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#december-31--v270-release)
covers the streamlined research library and four-target distribution.
Next verify the three automatic entries and manual shortcuts in a fresh
installed Host. Retain the [v2.6.5 follow-up](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#december-3--v265-release)
to check the original Mac and replay a normal code task after a one-turn
reply-only request.
The [Skills audit](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-26--gpt-62-skills-audit)
records the Astra and Sol observations, including the failed resource lookup
and its replay. Verify an installed Plugin on fresh research material.
Resume the longer calibration when its Host, policy and cost bindings are available.

The preceding November 18 increment authorized v2.6.2 qualification, a stable-main
push and release dispatch, with no follow-up tracking. The [existing plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-18--v262-release-qualification)
combines the Codex inventory and migration timeout repairs, scoped Claude Code
conflict guidance and script-free DeepSeek npm installation. Use the reviewed
local `2.x` tree and existing all-target release workflow. The maintainer will
verify actual macOS upgrades. Keep the release and program evidence distinct.

The preceding [plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-13--three-arm-protocol-and-calibration-preparation)
freezes the direct-Host / guidance / full-tooling comparison protocol and two
new synthetic calibration tasks. Shared outcomes preserve A/B's normal read/write
and recovery abilities; historical three-case baseline scoring stays unchanged.
The offline preparation binds six units and nine planned fresh sessions, without
launching models or claiming runtime readiness. Calibration is excluded from
effect estimates; the six-task main cohort remains unselected.

Next bind actual configured Host/model, identical B/C research guidance, installed
tool identity, effective access policy and timing/cost records, then run calibration
in the frozen order. Check producer isolation from review criteria, later inputs
and other arms. Preserve all failures and coordinator interventions; choose main
cost/benefit thresholds before main outputs. Independent review and actual billing
remain evidence gaps, not inferred successes.

The preceding installed Codex Full Plugin observation uses released v2.6.1 MCP
reads plus installed CLI context fallback to recover complete synthetic source,
original and handoff bytes without mutation. The observed local Host-directory
mismatch is repaired in existing Codex/Claude composers. These bounded engineering
results do not establish MCP-only recovery, academic quality or other-platform
acceptance. Keep used fixtures as regression material; broader expansion remains
behind demonstrated need.
Integrate locally into `2.x`; this round grants no push or publication authority
and does not promote any program task to accepted.

The preceding release-repair increment follows the maintainer's failed-CI report.
The [existing plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-13--repair-retired-macos-release-runners)
binds the failed v2.6.0 distribution to GitHub's retired macOS 14 runner.
Move all four release/Cargo macOS stages to the supported macOS 15 ARM64 image,
retain complete target and publication gates, and qualify a fresh 2.6.1 patch
without rewriting the immutable v2.6.0 tag. Continue the authorized release and
check the repaired failure path; registry progress remains with the existing
workflow. No program acceptance follows from local checks or dispatch.

The preceding bounded increment reduces CI usage before the 2.6.0 release attempt.
The [existing plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-13--ci-scheduling-and-260-release-preparation)
records observed duplicate distribution/Cargo runs, explicit candidate scheduling,
Linux reporting for non-runtime PRs and CLI/full manual profiles. Preserve runtime
PR and release target coverage, required contexts and publication authority. Repair
the release-test fixture issue found by focused checks and integrate locally into
`2.x`. The maintainer subsequently authorizes stable-main push, immutable `v2.6.0`
and release-task dispatch, then no progress tracking. ADR 0242 supersedes only the
old main-push scheduling. Complete local qualification and hand off exact-tag
four-target verification/publication to the existing workflow; stop on accepted
dispatch. Local checks or dispatch do not establish completed publication.

The preceding bounded increment records ordinary-reader feedback on the complete
bilingual example and prepares 2.6.0 locally. The [existing plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#ordinary-reader-feedback-and-verified-unsealing)
binds the saved-style recovery repair, two configured-model continuations and the
Host-labelled Antigravity return. The reader slightly prefers N (the original),
confirms both languages and describes M's English as slightly more formal. The
verified packet and source-text review are unsealed; actual reading/editing time
remains unknown. Preserve both originals and save local refinements separately,
including M's corrected Chinese length overrun. No model or global style default
changes. Candidate `1a1b6164` passes local Linux ARM64 package qualification and
identified old caches have been cleaned. Next qualify the exact release source
across the advertised targets under authorized release scope. These observations
and local merges do not promote program acceptance or authorize push/publication.

The preceding bounded increment retains X alongside the selected Y and adds optional
concise/explanatory styles and scoped custom samples to shared F/G4/J2 guidance.
The [existing plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-6--selectable-writing-styles)
owns the retained originals, three localized X refinements and one configured-model
bilingual/preference/meaning-review regression on the reused public source. Both
styles preserve necessary facts and qualifications; no global default or quality
ranking follows from earlier feedback. Requested persistence reuses the existing
context/handoff owner. Supplied-context preference handling is observed, while
actual saved-preference recovery remains untested in this increment. Integrate
locally into `2.x`; no installed-profile update, push, publication or acceptance
promotion. Next check saved-preference recovery when an actual project save is
requested, and use new material for any further held-out quality claim.

The preceding bounded increment uses a locally first-use environmental-acoustics
paper to validate two Chinese sections with eight continuous paragraphs per
version. The [existing plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-6--chinese-writing-across-acoustics-sections)
binds the complete consecutive Methods–Conclusions source range, two completed
writer runs and source checks. Following the initial local integration, the human
prefers Y for conciseness and fluency. The identity key and fresh model judgments
were withheld through that response; coordinator source-check summaries were
visible. The disclosed model review passes eight dimensions, seven transitions
and five cross-section claims per version, ties all comparisons and identifies
no required repair. Preserve the exact Y body and citation anchors without adding
optional X detail. Y uses earlier baseline guidance; this scoped preference is
not evidence of a candidate win or a general causal effect. The original anonymous
comparison, pending snapshot and later feedback remain separate. Preserve correct
prose and canonical rules; integrate the follow-up locally into `2.x` without
push, publication or acceptance promotion. Retained Y becomes regression material;
broader language, whole-manuscript and disciplinary judgments remain open.

The preceding bounded increment validates connected Chinese prose against ten
consecutive Discussion paragraphs from a locally first-use public paper. The
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#november-6--connected-chinese-prose-and-blinded-feedback)
records two four-paragraph outputs and a fresh identity-blinded model review.
Both outputs pass six content dimensions and all paragraph transitions; model
preferences tie. The human prefers B's overall language and A's detail handling,
with the key and automatic judgments withheld through the response. Preserve the
raw comparison and exact feedback. A source-checked B-based selection adds two
useful explanations from A, without treating optional detail as a missing premise.
The combined wording is not newly human reviewed. No canonical-rule, content-pack,
native or helper-code repair is warranted by this sample. Integrate locally into
`2.x` without push, publication or acceptance promotion. Later evaluation needs
new material; English, whole-manuscript and disciplinary judgments remain open.
One generation per arm does not establish a general or causal guidance effect.

The preceding Traag2016 increment compares two independent Chinese paragraphs.
Its raw partial score, separate scope adjudication and human preference remain
preserved. Review criteria now distinguish missing premises from optional context
and withhold keys/automatic judgments during human review. That earlier trial's
visible-output exposure remains recorded; this increment does not retroactively
repair its blinding.

The preceding human-feedback increment adds a bilingual example to shared G4/J2
guidance after the user prefers B for one Chinese Discussion paragraph. Its
source, proposed wording and development content-pack binding remain recorded
in the same execution plan; its one-paragraph preference stays separate from
earlier whole-document model judgments.

The preceding three-paper increment completes a real external edit and fresh
review-packet recovery, including stale-original refusal. It preserves inherited
outcome/measurement errors, return-introduced drift and length overflow, separate
evaluation errata, and an original-based selection with localized source repairs.
That frozen selection and the original review remain unchanged. Antigravity model
identity is unknown.

The preceding eight-section public-paper increment completes a real Codex →
Antigravity → Codex handoff, with seven passing dimensions per original/return and
a slight language preference for the original. Its existing plan entry preserves
parser/runtime failures and the selection of two expression improvements.

The preceding bounded request validates unchanged writing rules on a first-use
theoretical framework paper with its complete 17-page original. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-23--first-use-theoretical-writing)
records seven passing long-form dimensions and six supported G4/J2 decisions.
The narrow repair corrects an evaluation counter's citation-anchor exclusions;
original counts/output/review remain and the passing verdict is unchanged.
Preserve correct prose, canonical content, configured models and research-write
owners. Integrate locally into `2.x` without push, publication or acceptance
promotion. Author/expert judgment and proof-based theory remain next; one reading
truncation and one missing optional PDF utility remain explicit execution limits.

The preceding bounded request tests sustained bilingual argument in additional
disciplines with longer public-paper sections. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-23--cross-discipline-long-form-writing)
owns the ecology/social-policy observations and narrow guidance changes. Social
policy flow/explanation slightly favor candidate; ecology is tied or mixed, and
most qualifications remain necessary. Preserve the unresolved source-level
ambiguity and original outputs, configured models and research-write owners.
Integrate locally into `2.x` without push, publication or acceptance promotion.
Unseen questions/sources and author/expert review remain next.

The preceding bounded request prioritizes evidence-led synthesis, supported results
and bilingual meaning over startup speed. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-23--evidence-led-writing-quality)
owns the paired public/synthetic writing tasks, fresh anonymous model review and
canonical Stage F/scholarly-voice changes. The observed preference is modest:
more specific explanation and a clearer closing answer, with flow/fidelity often
tied. Preserve configured models and research-write owners; integrate locally
into `2.x` without push, publication or acceptance promotion. Broader questions,
author/expert review and scoped initial tool discovery remain next.

The preceding bounded request measures guidance delivery on the saved public
education papers and exercises recovery with an unavailable attention image.
The existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-22--guidance-delivery-and-unavailable-image-recovery)
owns four fresh observations, outer-output failure accounting, bounded guidance
loading and explicit search-context help. Later guidance-bundle truncation is
avoided in the final candidate, but initial tool discovery still truncates and
extra calls/input tokens prevent an overall efficiency claim. Missing-image
recovery preserves historical versus current evidence. Integrate locally into
`2.x`; no push, publication or acceptance promotion. Scoped initial tool discovery,
section/round-trip tradeoffs and author/expert review remain next.

The preceding bounded request adds computer-science attention diagrams, conflicting
paper versions and a frozen source-read comparison. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-22--attention-diagrams-and-bounded-reads)
owns extraction, three fresh recovery/synthesis observations, bounded-read guidance
and explicit tool page-size help. Source fidelity is retained; neither candidate
demonstrates a speedup over baseline. Local integration into `2.x` preserves task
states and accepted evidence; no push or publication. Multi-paper reading/context
measurements, unavailable-image recovery and author/expert review remain next.

The preceding bounded request validates public-paper evidence extraction with actual
figures/tables, bilingual literature synthesis and project-ID-only recovery.
The existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-22--public-visual-evidence-journey)
owns the five retained attempts, source/visual provenance, capture cancellation
repair, effective read-tool policy and local integration. Two public education
papers exercise the complete bounded journey; original failures and unverified
image-reinspection claims remain distinct from follow-up evidence. Integrate
locally into `2.x`; no push, publication or acceptance promotion. Additional
disciplines/visuals, author/expert review and more efficient source reads remain
next, preserving the user's configured model and existing research-write owners.

The preceding bounded request strengthens connected-section and version-aware
writing review, records bilingual anonymous comparisons and an actual configured
Codex/Antigravity handoff, and separates fast content checks from full Plugin
builds. The existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-20--connected-writing-and-validation-efficiency)
owns frozen observations, cache budgeting, warning cleanup and regenerated native
content. Integrate locally into `2.x`; no push, publication or acceptance
promotion. Real-manuscript author review with explicit Antigravity model identity
remains the next research-quality increment.

The preceding bounded request completes the interrupted writing-validation checks,
cleans regenerable build caches and repairs the six existing validator failures.
The existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-20--writing-validation-completion)
owns native/legacy note validation, metadata-card structure, regenerated content
and actual Plugin/CLI checks. Integrate locally into `2.x`; no push, publication
or program acceptance promotion. Real manuscript and configured cross-Host
language comparisons remain the next research-quality increment.

The preceding bounded request separates G4/J2 language editing and meaning review,
removes mechanical hedge/shortening quotas and adds bilingual examples. The
existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-19--g4j2-language-editing-and-meaning-review)
owns canonical rules, synthetic behavior checks and local resource-pack
integration. Preserve task/output contracts, user-selected models and project
preview/approval/CAS. Integrate locally into `2.x`; no push or publication.
Actual Antigravity/model comparisons and private manuscripts remain separate
from this bounded verification; program acceptance is unchanged.

The preceding bounded request fills the native CLI/Plugin provider configuration
entry under ADR 0241. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-9--unified-provider-configuration-entry)
owns one approved loopback setup page, selected-provider settings/credential
transactions, offline status and bounded explicitly approved online checks.
Use gpt-6.1-sol / low and isolated fixtures. Integrate locally into 2.x; platform
credential backends, live Keychain/Host/online acceptance and a new publication
remain separately scoped. The preceding release stays unmonitored.

The preceding bounded request prepares and dispatches v2.5.3 from integrated
`02b37c2c`. The maintainer authorizes source/tag push and the existing release
automation, then immediate stop without subsequent monitoring. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-9--253-release-handoff)
owns version/resource synchronization, fresh candidate packaging and handoff.
Retain all final-tag target and registry gates; accepted dispatch does not mean
publication has finished or establish live Mac/Host/session acceptance.

The preceding bounded request installs DeepSeek's latest stable npm Plugin through
normal `dsh plugin --profile <profile> add qiongli@<resolved-version>` arguments,
with less scrolling and fewer repeated inputs. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-9--deepseek-latest-terminal-installation)
owns bounded lookup, frozen approval, DSH terminal handoff, source-content checks
independent of the launching CLI and compact output under ADR 0240. Validation uses
gpt-6.1-sol / low and isolated fixtures; the user's latest Mac failure remains
unreproduced. This is local development/integration, with no new publication or
monitoring of the preceding release task and no program acceptance promotion.

The preceding bounded request prepares and dispatches v2.5.2 from the integrated
compact installation display. The maintainer authorizes source/tag publication
and the existing release CI task, then asks to stop without monitoring. The
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--252-display-release-handoff)
owns version/content synchronization, candidate checks and handoff. Target-native
qualification and publication gates remain active; dispatch is not publication
success and does not promote program acceptance or experimental Hosts.

The preceding bounded request improves installation readability after the maintainer
reports smooth released 2.5.1 installation but excessive scrolling. The existing
[execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--compact-installation-display)
owns compact default output, one-line waiting, plain/verbose controls and focused
PTY checks under ADR 0239. Preserve complete approval previews and automatic
failure diagnostics. This is local development; the preceding release task stays
unmonitored, and program acceptance/Host support limits remain unchanged.

The preceding bounded request prepares and dispatches v2.5.1 after the maintainer
reports a successful Mac DSH installation. The existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--251-installation-release-handoff)
owns version/content synchronization, reviewed release notes, fresh candidate
checks and source/tag handoff. The user authorizes publication through the
existing four-target task, then no follow-up monitoring. The supplied trace
confirms diagnostic-CLI installation/registration, not new-session tool calls or
new 2.5.1 package qualification; the original failure cause remains unconfirmed.
Program acceptance and experimental Host limits remain unchanged.

The preceding bounded request delivers an Apple Silicon Mac binary directly from
local `66252b29`, under the existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--apple-silicon-diagnostic-binary).
Cross-compile the CLI on Linux and verify the actual Mach-O and packaged bytes.
The resulting local diagnostic requires macOS 13+, despite the requested 11.0
build setting; corrected descriptions follow the file's load commands. This does
not change the published release baseline. Static checks do not establish Mac
execution, Gatekeeper/Keychain behavior or real DSH installation. No publication
or real Host profile change is included; the next evidence is a Mac-native run.

The preceding bounded request packages the CLI at `ce2c8d1e` and checks installation
from actual local artifacts under the existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--local-diagnostic-cli-packaging).
Qualify the host-local Linux ARM64 portable/npm packages and retain a staged
source bundle for a separate Apple Silicon Mac build. Bind the runtime source,
packaging recipe and artifact hashes; distinguish installed CLI/MCP checks from
synthetic DSH flow checks. This local binary requires glibc 2.39, not the release
baseline of 2.35. macOS compilation/runtime and the user's original DSH failure
remain separate; no publication or real Host profile change is included.

The preceding bounded request completes DeepSeek installation step reporting after
local `fa7a87fb`, under the existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--deepseek-installation-step-reporting)
and ADR 0238. Number and time each preflight, command and postcondition; identify
the failed stage while preserving the original reason and retry flow. Show
bounded command observations and actual launch context without raw output or
credential values. Existing approvals, source/receipt owners and batch behavior
remain authoritative.

The user's later log confirms the macOS Desktop-owned executable and an already
quit Desktop. The same command succeeds directly in the terminal. Thus the
npm-entry and open-Desktop hypotheses do not explain the supplied case; the
original failure remains unproven. Environment/PATH/stdio differences are source
observations, not a confirmed cause. That increment improves diagnosis without
changing the environment, launcher, profile or package arguments. No publication,
real user installation or release monitoring is part of this increment.

The preceding bounded request removes repeated Host/path choices from installation
and updates. Reuse the existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--automatic-host-and-source-selection): detected-all defaults, verified
source reuse and separate fresh directories through the existing approval owners.
This is local development after `60399ef5`, without renewed publication or
monitoring of the preceding release. ADR 0237 records the narrow compatibility
change; task acceptance and experimental Host limits remain unchanged.

The preceding bounded request aligns writing Skills, evidence attribution and
quality criteria, verifies the resulting content and dispatches version 2.5.0.
The existing [execution plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md#october-8--writing-contract-alignment-and-250-release)
owns this increment and its exact evidence. The maintainer authorizes the required
source synchronization, main cutover, tag and release-task dispatch, then no
follow-up monitoring. Pi/all-install/compact-AGY changes join this delivery;
experimental Host limits and existing program acceptance remain unchanged.

The preceding bounded increment adds the requested Pi coding-agent adapter from
local `26cc94c4`. ADR 0236 extends detected install/update/upgrade all with Pi,
using a compact two-Skill package and Pi's built-in Full MCP registration. Its
receipt-bound source and official manager keep the existing confirmation and
write boundaries. The current 2.4 plan records scoped native and isolated Pi
observations; model-driven research journeys and other platforms remain separate.
The preceding all-install entry (`26cc94c4`, ADR 0235) and compact AGY entry fix
(`8566055f`, ADR 0234) are locally integrated. These increments do not publish an
update or change program acceptance. The prior 2.4.0 release task was dispatched
at `fa5d1537`; no follow-up monitoring is added.

The preceding maintainer request selected completion of atomic claim mapping and
saved-writing recovery, then 2.4.0 publication-task dispatch and no subsequent
monitoring. The maintainer explicitly approves experimental Antigravity support:
retain the failed strict Host checks for later promotion; Codex, package and
upgrade gates remained required. Publication and reviewed main cutover were
authorized for that release. Source `c9748636` adds receipt-backed stage-summary
discovery to the existing document list and strict summary-path read/search
support. The current plan records focused checks and the separately frozen
installed continuation.
On `3fa02b17`, baseline review is 3/3, original writing is 0/1 and an explicit
reviewed correction is 1/1; original prose is preserved while compound rows split
with ID lineage. Native approved saving and project-ID-only fresh recovery pass,
including exact summary, revised IDs and source readback. The new boundary cohort
is initially 2/3, with its missing unit conversion resolved in a separately
reviewed correction. Original failures and their denominators remain unchanged.
Same-source local ARM64 packages, 2.3.0 upgrades and Cargo archive installs pass;
final-tag four-target checks remain in the publication workflow. These results
qualify the bounded reviewed workflow, not universally correct first drafts or
program acceptance. The authorized endpoint is release-task dispatch without
subsequent monitoring.

The latest maintainer instruction makes traceable literature work and substantive
writing the main 2.4.0 outcome. The existing 2.4 plan now orders five increments:
exact source-passage readback, bounded passage discovery, claim-to-source
traversal/review, synthesis with change tracking, then the installed journey and
final-source qualification. Implementation starts from `3d83bbf7`; `6970da52`
adds an optional observed JSON pointer to the existing saved-document reader,
preserving raw compatibility, whole-file identity and current-revision checks.
This first readback capability does not yet implement automatic claim traversal,
cross-document search or PDF viewing. CLI-405/410 and existing evidence/write
owners retain responsibility; no task acceptance or pending AGY decision changes.

The subsequent local increment `8da74df2` implements B: literal passage search
within one explicitly bound saved file through CLI and the existing Full document
reader. It returns bounded context and exact readback arguments, preserving
distinct locations and query/source-bound pagination. Packet string values include
metadata; no hit does not establish absence from unread material. The current
plan records native/CLI/MCP checks and content pack `b4e70b64`. C/D extend that
reader through the Host-guided increments below. This local capability
does not establish installed-Host or final-source release qualification.

The maintainer clarifies that C must begin with manuscript drafting itself,
including body text, explanations, logical links and notes. Canonical increment
`8e25df35` connects that coverage to the existing writing/evidence-review owners
and reconciles claim-map type examples with the ledger. The Host identifies
claims from actual prose, follows all relevant records and inspects saved sources;
native tools do not become semantic extractors. The plan records synthetic body
writing, complete-claim review and actual two-location native recovery, keeping
source support separate from language/depth judgments. Original answers and
fixture failures remain preserved. No original failing user manuscript was
provided for reproduction and no accepted task record changes.

D follows on baseline `3e154f9d`: `f469c8e6` carries claim/source identities through
reading summaries, cross-paper synthesis and actual manuscript revisions, with
Host-directed comparison of corrections, new access, byte changes, duplicate
reports and retrieval failures. The synthesis template no longer implies certainty
from paper counts. `56ee4916` repairs a demonstrated excerpt-label ambiguity:
claim-level body support retains explicit partial scope and does not establish
whole-paper retrieval. A frozen synthetic continuation exercises actual revised
LR/body/abstract/notes and retained conclusions. Original claim atomization/binding
omissions and separate prompted repairs remain recorded; these are same-agent
observations, not blind acceptance or automatic semantic invalidation. The current
plan owns exact checks and pack bindings. E's bounded observations follow below;
real-manuscript quality and strict AGY gates remain open, with all task states
and accepted evidence unchanged.

E starts from `ff6ce4db` with unchanged canonical content `56ee4916`. An isolated
official Codex installation passes the three fixed cases in both structure and
whole-answer review (3/3). A separate frozen two-source exercise produces actual
source-supported prose, a useful note and exact source pointers, but its original
claim map combines a reported finding and an inference in one row. The complete
writing check therefore fails. Native summary/handoff saving preserves that
original answer and its partial/unaccepted review, with approval, revision and
source-drift refusals. Fresh-session source search and exact readback pass;
saved-body/claim-ID recovery does not. Its summary-discovery route was not
established by the driver's authorized capabilities: redacted project metadata
and the saved-document list do not expose that summary. The denied tool is not
retried, and this observation does not establish a native defect. The evaluation
README now requires this capability/authority check before freezing a recovery
run. The plan binds all captures and keeps both original failures visible.

The same product source passes local Linux ARM64 release construction and
isolated package checks, the explicit public 2.3.0 pip/npm upgrade and installation
from ten actual Cargo archives. These artifacts retain their source identity
separately from the test-profile Host binary. Next resolve atomic claim mapping
and a supported summary-discovery route before a separately frozen continuation;
do not infer recovery from a successful source read. Final-source four-target
qualification and strict AGY
gates remain open. No accepted task, release-scope or publication decision changes.

The maintainer subsequently supplies a real earlier-version review section.
Private text diagnosis now has a representative example, while the original
cited sources and surrounding manuscript remain unavailable. Canonical
`71765313` addresses a demonstrated pattern: contribution ranking, feasibility
and reporting rules must not displace explanation of the literature's evidence
and unresolved question. Citation guidance covers broad practice and dataset
capability assertions; the existing map separates independently checkable findings
and inferences even at one source location. A synthetic targeted regression and
focused checks pass under the requested low-effort verifier; this does not prove
the real manuscript repaired or establish installed qualification. The current
plan binds the exact source, private review and changed pack. Next remains a
supported saved-writing discovery route and separately frozen installed
continuation. Earlier artifacts do not qualify the new content; accepted records,
strict AGY gates and publication authority remain unchanged.

The latest clarification makes readable, concise language and explicit reasoning
requirements for every manuscript section. Canonical `c6313177` strengthens the
shared scholarly-voice and Stage F owners: retain necessary technical meaning,
premises and qualifications, explain paragraph connections, and check continuity
of the question, quantities and scope across the requested unit. Three original
synthetic responses and focused content checks pass under `gpt-6.1-sol / low`;
these short targeted observations do not establish whole-manuscript or installed
Host quality. The current plan binds the outputs and regenerated pack. The next
installed discovery/continuation and final-source gates remain unchanged.

The preceding maintainer feedback selects a bounded writing-quality increment:
natural prose, substantive literature comparisons tied to the paper, supported
background and useful explanatory notes. On local baseline `16a9d7c4`, canonical
content `b2d52413` connects these requirements to the existing Stage F, B4,
scholarly-voice and citation owners. One `gpt-6.1-sol / low` verifier checks
materialized guidance and three supplied-source synthetic answers; the current
2.4 plan records exact evidence and its limits. No original user manuscript was
provided, so this does not reproduce or establish resolution of its defects.
Earlier `8fd774a0` package and installed-Host observations retain their named
sources; this changed content requires its own qualification before release.
The pending AGY scope decision and publication authority are unchanged.

The maintainer requests development through release readiness under the
[2.4.0 Plugin-quality plan](../plans/2026-10-05-v2-4-plugin-quality-release-plan.md).
Canonical inputs now report 2.4.0; candidate notes keep publication and all
remaining qualification gates explicit. The existing journey owner gains a
credential-free sandbox preflight, and package qualification adds an explicit
2.3.0 predecessor while retaining historical upgrade checks and failed receipts.
The plan binds focused checks, the generated content pack and retained failures.

Native source `c2cae736` now passes current-content Linux ARM64 artifact/install
checks in a separate glibc 2.35 environment, actual public pip/npm 2.3.0 upgrades
with synthetic fixture retention, and installation from ten Cargo archives. Its
archived CLI exports the AGY Plugin and directly completes Full MCP discovery
and a status call. The plan retains older `84bc1079` results separately; these
native results do not qualify an AGY Host session or a later source.
The current plan binds each receipt and the remaining package scope. After the
maintainer repairs the sandbox, Codex 0.160.1 passes credential-free execution and
effective read-tool policy checks. Three new public cohorts retain their own
fixed denominators: B and C each pass structure 3/3 and reviewed quality 2/3;
corrected candidate `85758cac` / content `f26ee4a5` passes both 3/3. The shared
writing contract preserves reported method detail, reading resources use correct
paths, and handoffs avoid unrequested coverage totals. Exact installations,
full-answer reviews, source hashes, metrics and previous failures remain in the
2.4 plan. These local test-profile builds do not inherit the older release
package qualification or establish automatic Skill discovery.

The October 6 login authorization remains available for planned public
validation, using isolated profiles and temporary links with cleanup. On unchanged
candidate `85758cac`, a newly reviewed actual answer passes native save and fresh
project-ID recovery (structure/review 1/1). The three frozen synthetic cases also
pass structure/review 3/3, covering abstract-only evidence, conflicting units and
changed-source continuation. The plan binds full reviews, negative cases, metrics
and cleanup; those observed materials now become regression cases. AGY 1.3.0
isolated install/enable and source/cache checks pass on the unchanged Host-test
candidate. After user login, one actual status call returns schema-valid native
data and exits normally with cleanup/preservation verified. Its stream omits
the MCP response envelope, so the unchanged strict result gate still fails;
the earlier authentication failure remains retained. Two separately frozen recovery
observations remain 0/1. With public tool metadata supplied, the second recovers
both complete hash-matched bodies, but missing/denied Host output access and an
inaccurate count prevent a whole-session pass. The plan records exact captures
and final-source platform qualification; a proposed experimental AGY release
boundary awaits the maintainer decision.

CLI-405/409/410 and the existing evaluation, installation and write owners retain
responsibility. Task states/dependencies and accepted evidence remain unchanged.
The October 6 maintainer grant authorizes remote synchronization, the existing
protected PR route, Native CI and four-target CLI/Cargo qualification. PR 183
merges after all required checks pass. Frozen merged source `8fd774a0` passes
four-target CLI distribution, combined installs, historical/2.3.0 upgrades and
four-target Cargo archive qualification. Manual Native CI passes all three
foundation jobs but fails overall on seven retained Alpha/Desktop product jobs
on the stable version; the existing CLI
release boundary does not require App/Community Alpha promotion. The plan keeps
those failures and the still-failed strict AGY gates visible. Publication, tags,
main cutover, announcement and remote-rule changes remain outside this grant.

### Preceding local increment — Plugin baseline and AGY

The maintainer selects Plugin task quality and continuity as the next increment
after the authorized 2.3.0 publication handoff. Release monitoring remains outside
scope. Use local tagged source `153cb15d` as the baseline; do not infer public
publication or new acceptance from that source identity.

The first bounded outcome is a reproducible installed-Codex baseline for three
flows: explain supplied public-paper excerpts, write a source-bound paragraph,
and recover reviewed saved documents in a fresh session with changed-source
handling. Reuse existing official Plugin installation, preview/approval/CAS,
answer-span review and Evaluation Truth V1. Keep structural, observed behavior,
semantic review and actual token/tool/time metrics separate. One requested
`gpt-6.1-sol / low` verifier owns isolated observations and checks. Retain failures,
configured user profiles/models and all accepted records. Fix concrete observed
defects before expanding to held-out tasks, upgrade continuity or further Hosts.
The existing execution plan and CLI-405 ledger row own progress; no new task
registry, permanent Agent topology or parallel evaluation engine is introduced.

The maintainer subsequently adds native Antigravity/`agy` Plugin installation and
actual Skill/MCP use to this increment. This explicitly selected Host adaptation
can progress alongside the three-case baseline. Reuse local bundle transactions
and shared Host contracts, preserve Codex/Claude behavior and configured models,
and qualify each observed AGY behavior separately. CLI-409 records scoped adapter
progress; its dependencies and acceptance state do not change.

### Previous execution horizon — October 4, 2026

The released baseline is **2.2.1**. A read-only GitHub API observation confirms
[v2.2.1](https://github.com/jxpeng98/qiongli/releases/tag/v2.2.1) was published on
October 3 at 17:51:15 UTC as a non-draft stable release. Its documentation and
Linux build-environment changes retain the 2.2 research capabilities. This
publication observation supersedes the earlier release-freeze queue; it does not
establish new registry-install, live Host or academic acceptance.

The selected post-release increment implements reviewed persistence/history of
`retrieval_manifest.csv` through the existing capture, exact preview, dual
approval, revision/CAS and receipt owners. It reuses Stage B's eleven columns,
preserves prior bytes and separate retrieval attempts, binds already saved source
packets, and leaves unknown timestamps, versions, licenses and PDF hashes
explicit. A single `gpt-6.1-sol / low` sub-agent owns independent verification as
requested by the maintainer. The current execution plan records checks, initial
failures, public-source observation scope and remaining gaps. New guidance is
capability-gated; the published 2.2.1 CLI does not contain this development option.

The current development candidate has now been exported and installed through
the official Codex Plugin manager in an isolated profile. An actual authenticated
`gpt-6.1-sol / low` session reads bounded public-paper body segments through that
installed Plugin after explicit permission for selected read-only tools. Source,
retrieval history, note and continuation saves reuse the existing native owner.
The current plan distinguishes actual calls, failed approval attempts and review
scope; this is a development candidate, not a fresh published-2.2.1 qualification.

Native saved-document reading is now implemented in `67a51deb`: CLI and Full MCP
share registered project resolution, bounded regular-file reads, expected
revision/digest checks and explicit UTF-8 pagination. Notes and source packets
remain outside Graph's semantic artifact authority. One fresh isolated Codex
session reads all three saved documents directly through the installed candidate,
without supplied body snapshots, and refuses a deliberately drifted test copy.
The current plan binds the candidate, actual calls, byte checks, initial failures
and limits. This qualifies that scoped development path with known file bindings,
not automatic document discovery, complete paper reading or broad acceptance.

Receipt-backed binding recovery is now implemented in `af2b3c6a`. CLI/Full MCP
list the latest saved note, packet and retrieval-history bindings through existing
receipt/capture owners. Only current files supply body-read arguments; changed,
missing or unavailable files retain their saved identity without silent rebinding.
History-bound pagination adds no index, Graph authority or write. Focused checks,
official isolated Plugin installation and native preflight pass. The same public
test project exposes three usable bindings and one explicitly changed test copy.

After explicit maintainer authorization for the saved public-project bodies, one
actual fresh `gpt-6.1-sol / low` Codex session completes project-ID-only recovery
with the unchanged installed candidate. Seven successful native calls obtain the
revision, paginate saved bindings and read the three current documents without
supplied paths, digests or bodies; the changed test copy is skipped. Byte checks,
project/config preservation and auth cleanup pass. The plan retains the earlier
automatic refusal separately and binds the actual answer, events and limits.
This is scoped live recovery, not complete paper reading or broad acceptance.

The remaining public-paper text continuation now completes the reviewed
save/restart path on that unchanged candidate. A digest-bound native fetch adds
segments 16–26; packet, manifest and reviewed note saves advance the isolated
project to revision 9 while preserving old bytes. One fresh project-ID-only
`gpt-6.1-sol / low` Codex session recovers all four current documents, skips the
changed test copy and preserves project/config bytes. The plan binds exact
artifacts, calls, stale-binding refusal and limits. All 27 extracted text segments
have been inspected across both retrievals; the selected identity and layout
review follows below.

The same lightweight verifier now checks the retained PDF's pages 1, 8, 9 and 10
and corroborates report identity against primary arXiv metadata. Table 4's selected
values are visually confirmed; the 41.8 versus 41.0 BLEU discrepancy exists in
the original layout and remains unresolved. Reviewed raw metadata/provenance,
manifest and note saves advance the project from revision 9 to 12. Native readback
reconstructs all five current documents exactly; previous bytes and negative
fixtures remain intact. This increment reuses the earlier installed-Host recovery
and launches no additional model session. The plan records repository versus
publication identity, limited visual scope and actual approval/fetch failures.

The three literature tools now declare read-only behavior through the canonical
MCP descriptors, with fulltext transport explicitly open-world. Focused native,
packaging and version checks pass without changing Host approval or write owners.
The local next-delivery candidate is **2.3.0**, covering retrieval history,
saved-document reads/discovery and these hints. Version owners, candidate notes
and the embedded resource pack are aligned; this does not change the published
2.2.1 baseline or establish new installed-Host acceptance.

The first release-owner run passes strict Clippy but finds one stale Full-tool
count assertion and three valid refusals under group-writable checkout ancestors.
The assertion is corrected; same-binary controlled diagnosis isolates the other
failures to directory ancestry without changing security policy. The secure clone
then exposes a test cache copier that loses canonical directory permissions under
umask 077; it now preserves source modes, with runtime verification unchanged.
Linux ARM64 source `bc8c0fdd` is now qualified-unpublished through the unchanged
release owner in rootless Ubuntu 22.04/glibc 2.35: strict Clippy, 55 CLI/MCP release
tests, ABI audit, archive/npm/wheel installs and two Plugin archives pass. Cargo
source installation, scoped old-package upgrades and exact packaged annotations
also pass. The current plan binds artifact hashes and preserves the prior glibc
2.39 ABI refusal, fixture and setup failures.

The maintainer now authorizes stable 2.3.0 push and unattended publication, with
no follow-up monitoring after dispatch is accepted. Finalize version-facing docs,
fast-forward `main` to the reviewed source, push its immutable `v2.3.0` tag and
dispatch the existing release automation there. That owner must obtain fresh
exact-tag four-target distribution/combined-install evidence before publishing;
local `bc8c0fdd` artifacts do not attest this documentation-finalized source.
Dispatch is not publication success or program acceptance. Announcement, full B2,
remaining visual/formula checks, expert/blind review, Graph/Hook/browser and other
Hosts remain outside this handoff.

Use existing canonical content, source/review bindings, native provider/runtime,
project preview/approval/CAS and evaluation owners. One coordinator integrates
bounded independent work; no permanent Agent registry or fixed agent count is
selected. Preserve the configured models. A source-bound answer, successful
transport or local test is not installed-Plugin or program acceptance.

Earlier release, migration, DSH installation and external-Host observations remain
historical evidence in the plan under their exact candidate scope; they are not
new release work or current execution instructions. This increment authorizes
local development and isolated public research observations, with the separately
authorized 2.3.0 publication handoff above. It does not authorize private-library
access, updates to the user's installed Plugin profile or remote rule changes. The program ledger remains authoritative for
task states and accepted evidence; the dated maturity windows below are context.

[ADR 0218](../../architecture/decisions/0218-cli-first-local-host-collaboration.md)
and [ADR 0227](../../architecture/decisions/0227-native-main-cutover-and-stable-release-routing.md)
continue to govern delivery: native CLI, Plugin/Skills and Lite/Full MCP;
`main` for stable releases and `2.x` for development. Codex is the primary
development and verification Host. Retain the user's configured models and
accounts; additional Hosts adapt the shared contracts with scoped observations.
Desktop/ACP remains maintenance/deferred scope.
[ADR 0229](../../architecture/decisions/0229-plugin-v1-transition-and-2-1-cutoff.md)
records the transition boundary: 2.0.1 retained Next/v1; the current 2.1+
line uses channel-specific identities and v2 output. It supersedes ADR 0228's immediate
switch, preserving verified old-receipt migration and recovery. The current plan
owns execution and evidence; the decision does not establish release acceptance.
[ADR 0231](../../architecture/decisions/0231-hosted-three-platform-verification.md)
supersedes ADR 0230 and restores standard hosted macOS/Linux/Windows checks.
Release qualification follows the current four native targets (Linux x64/ARM64,
macOS ARM64 and Windows x64); focused local checks do not establish that gate. The proposed removal of the remote macOS context is withdrawn.

### Baseline and corrections to the earlier recommendation

- The standalone 2.0.0 release has public GitHub and registry evidence. Remaining
  research and Host qualification must name their own scope; do not repeat the
  completed publication or treat the historical Alpha release chain as a new
  development queue.
- The stale pre-cutover branch assertion is repaired, with 57 focused
  evaluation/continuity tests passing. The distribution audit now prunes excluded
  directories before traversal; 38 related checks pass, including the formerly
  interrupted stale-npm test. Full discovery was retried and stopped after other
  failures were visible; it remains incomplete and unqualified. An earlier
  sampled scan stack did not prove an infinite loop.
- The current architecture registry now includes existing ADRs 0226/0227, and
  overview assertions check the CLI-first contract. All 23 architecture checks
  pass; accepted ADRs and the frozen inventory remain unchanged. This closes
  that bounded failure group, not the remaining full-suite or Host gaps.
- The two fixed journeys now bind actual Codex final answers and complete review
  spans to synthetic source/event bytes. Same-answer offline rescoring after a
  projection fix gives 2/2 structural and coordinator-reviewed cases; the first
  1/2 result is preserved. Zero guidance reads were observed. This is not an
  installed-Plugin observation, independent review or model-accuracy estimate.
- The C→F pair now binds an actual C summary to current R2 input and preserves
  IDs, source limits and history. Its first 180-second attempt remains 1/2 after
  F timed out; a separate 360-second-budget attempt is 2/2 structural and
  coordinator-reviewed. Different generated answers/read paths prevent a causal
  budget or quality comparison. No installed session or program gate is accepted.
- Capacity profiles, incremental Portfolio and cancellation owners already
  exist. Reuse them if a measured regression appears; a Rust rewrite alone
  supplies no speed or maintenance-cost result.
- Historical accepted records retain their source and scope. The 249-task
  catalog is not a completion percentage for the standalone 2.0.0 product.

### Ordered implementation

| Order | Bounded outcome | Existing owner and boundary |
|---|---|---|
| **IMPLEMENTED INCREMENT** | Repair the branch assertion and bind/review both fixed synthetic cases, preserving the initial projection failure and later same-answer rescoring. | `CLI-405` remains active; implementation `7c843870`, existing plan and portable observation record. No acceptance promotion. |
| **IMPLEMENTED CONTINUITY** | Bind one C→F pair to actual predecessor and revised source bytes, preserving IDs, limits, stale-review rejection and both real attempts. | `CLI-405` remains active; implementation `7e3de537`, existing plan and portable record. No new store, model change or Host registration. |
| **IMPLEMENTED SCAN FIX** | Prune excluded directories before descent while retaining exact hashes, symlink coverage and failed-read detection; all 38 distribution checks pass. | Implementation `ec3d700b`; existing audit owner and regression tests. Full discovery failures remain separate; no acceptance promotion. |
| **IMPLEMENTED ARCHITECTURE FIX** | Register existing ADRs 0226/0227 and check the current CLI-first overview; all 23 architecture checks pass. | Implementation `c91773e5`; existing registry/tests. Accepted ADRs, frozen ARC-201 records and negative inventory checks are preserved. |
| **IMPLEMENTED PLUGIN MIGRATION** | Select qiongli for stable and qiongli-next for Alpha/Beta; migrate the previous local ID through confirmed Host operations while retaining legacy receipts/caches. | `CLI-403` / `CLI-410`, implementation `dc2500c3` and ADR 0228. Isolated real Codex migration passes; publication, current user installation and session acceptance remain separate. |
| **IMPLEMENTED DELIVERY FIX** | Align the delivery command marker and publisher assertion with their existing native/push-only owners, retaining negative checks. | `e6a89ea0` / `f76b406d`; no workflow or authorization relaxation. |
| **HISTORICAL PATCH CANDIDATE** | Compatible main `370e250f` retains Next/v1 and restores hosted three-platform CI. | Prior `789b0bbe` Mac qualification is historical; the changed candidate needs fresh exact-source three-target, Cargo/public and publication evidence. Identity migration stays on `2.x` for 2.1. |
| **IMPLEMENTED TRANSITION RELEASE** | Require actual v1/Next package observations, reject mixed IDs and missing evidence, and upload only verified packet artifacts. | Executor gpt-6-astra / low; compatible commits `dc4e83f3`–`0d0a6aba`, reviewed development port `60f2cf37`; ADR 0229/current plan. No blocking findings in this patch scope; no acceptance promotion. |
| **RESTORED CI POLICY** | Restore hosted macOS/Linux/Windows builds and release gates; local checks are optional. | `9e1f575d` / compatible main `370e250f`, ADR 0231; 158 development and 140 main checks pass. Local-only maintenance patches and the macOS ruleset-removal proposal are withdrawn. No remote action or fresh release qualification. |
| **IMPLEMENTED LITERATURE** | Relevant discovery → field-preserving BibTeX → receipt-bound Zotero linkage. | `15a8b901` / `423c1cbb`, current plan; maintainer-topic, installed-Host and real-library qualification remain open. |
| **IMPLEMENTED HOST DELEGATION** | Bound native Host observations to the current candidate and exercise actual subagent collection. | `CLI-405` / preliminary `CLI-406`, implementation `2e4a5c1e`; existing candidate, evidence and checkpoint CAS owners. |
| **IMPLEMENTED CODEX TRANSPORT** | Prepare configured `codex exec`, then collect a successful source-bound reply through the same delegation contract. | Current plan; Host-owned launch/cancel/cleanup, actual synthetic complete/cancel/timeout/fresh-run observations, changed-source rejection and registered Full MCP candidate acceptance. No persistent-session reconnection, atomic cross-Host claims or collaboration acceptance. |
| **RELEASED BASELINE** | 2.2.1 is published on GitHub; retain its 2.2 research capabilities and four-target distribution boundary. Earlier release-freeze records are historical. | `CLI-410`, current execution plan and `tooling/release/v2.2.1.md`. Public Release metadata is observed; no new package, Host or academic acceptance is inferred. |
| **IMPLEMENTED RETRIEVAL HISTORY** | Append reviewed per-attempt retrieval rows, bind saved source packets, preserve explicit unknowns and resume from saved bytes. | `CLI-405`, existing project/consolidation/storage and Stage B owners. One gpt-6.1-sol / low verifier; current plan owns exact checks and limits. Installed-package qualification follows separately. |
| **IMPLEMENTED SAVED-DOCUMENT READ** | Read known saved note, source-packet and retrieval-history bindings through one bounded CLI/Full MCP service; refuse stale bytes and preserve Graph/write boundaries. | `CLI-405`, implementation `67a51deb`, canonical content `252663aa`. One actual isolated installed Codex session uses native reads without body snapshots; the current plan owns exact source, checks and limits. Follow-up binding recovery is recorded below. |
| **IMPLEMENTED SAVED BINDINGS** | Recover latest saved paths/digests from validated receipts and captures, exposing read arguments only for current files and binding pagination to history. | `CLI-405`, implementation `af2b3c6a`, canonical content `002559d1`. Focused checks, isolated official install/preflight and one explicitly authorized project-ID-only Codex recovery pass. The current plan preserves the earlier automatic refusal, exact candidate, actual calls and remaining limits. |
| **REMAINING BASELINE** | Diagnose remaining full-suite failures in bounded groups; fix demonstrated content defects before expanding observations. | Existing validation/content owners; preserve permission gates and stable/prerelease negatives. No blanket assertion removal or speculative model matrix. |
| **OBSERVED REVIEWED CONTINUATION** | Complete remaining extracted public-paper passages, append approved source/history/note records and recover them by project ID in a fresh session. | `CLI-405`, unchanged candidate `af2b3c6a` / content `002559d1`; same lightweight verifier. The current plan binds revisions 6–9, exact saved bytes, stale-binding refusal and the one actual recovery. Text coverage does not establish visual, identity or B2 acceptance. |
| **OBSERVED SOURCE REVIEW** | Corroborate the public report identity and selected table layout, preserving the source-internal BLEU discrepancy and prior history. | `CLI-405`, unchanged candidate; same lightweight verifier. The current plan binds original PDF/render/metadata provenance, revisions 9–12 and exact native readback. No new model session or broad academic acceptance. |
| **QUALIFICATION** | Refresh the named installed-package Codex approval/write/restart journey and separately qualify advertised Graph/Hook/browser behavior. | `CLI-403`–`CLI-405`, `SEC-401`–`SEC-403`, `CLI-410`; reuse existing install, approval/CAS and acceptance owners. The previously paused Host-registration lane needs its own resumed scope; independent offline implementation continues. |
| **AFTER THE BASELINE** | Complete local atomic task claims, candidate review, conflict/cancellation/revocation and restart handling with two actual Hosts. | `CLI-406`–`CLI-408`, then `CLI-411`, under their existing dependencies. `CLI-409` qualifies additional Hosts individually. |
| **LATER** | Use observed evidence failures to select a minimum Kernel/Evidence slice, then reproducibility and executable research gates. | M4 precedes dependent M5 schemas; these remain separate expansion decisions. Cross-device `CLI-412`, broad method packs and institutional modes retain their scope gates. |

The answer-bound and longer continuity increments are implemented with focused
checks and retained synthetic observations, including failures. They do not
require a five-domain pilot, every Host, a new graph store,
a general Agent scheduler, or the full Kernel. An unavailable live model or
approval blocks that observation, not unrelated local development. Versions
2.0.x/2.1 are planning categories, not promises to ship all M4/M5 work in 2.1.

### Preserved product boundaries

Graph v1 remains a rebuildable query over canonical research records. A source
anchor and declared support status permit traceability; they do not independently
verify a publication or entailment. Sparse/structural-only results are valid
disclosed outcomes. Preserve stable IDs, source navigation, deterministic rebuild
and truthful missing evidence. The existing offline HTML is a separately tested
presentation; `PLT-322` retains its historical accepted scope.

Reuse ProjectStateService, Capture, task/checkpoint owners, package/content locks,
and preview/approval/CAS. User project writes, private research disclosure,
external Host registration and publication retain their existing authorization
boundaries. Stage summaries preserve sources and decisions; research-file
selection and deletion remain with the user.

Follow AGENTS.md and CONTRIBUTING.md for local feature branch, affected checks,
review, scoped commit and fast-forward integration into `2.x`. Historical
PR-only development instructions elsewhere do not override this current loop.
Retained App code, old 1.x recovery paths and accepted ADRs are not retired by the
CLI release. Preserve historical acceptance gates rather than relabel them as
current blockers.

The previous September 6–13 delivery notes remain in the
[current plan](../plans/2026-09-06-cli-first-closeout-and-extraction.md) and the
[release-source roadmap](https://github.com/jxpeng98/qiongli/blob/4f2107f7fda9d8f6dd8874b7dcffb36f5d7751ba/docs/superpowers/roadmaps/2026-08-02-qiongli-2-research-harness-master-roadmap.md).
They document earlier candidates and decisions, not a second current queue.

## 2. North Star

Qiongli 2 的目标产品定义是：

> A local-first, provenance-first research harness for auditable and
> reproducible scholarly workflows across model hosts.

对应的中文目标是：

> 一个本地优先、来源优先、可审计、可复现，并能跨模型 Host 保持科研语义连续性的
> 学术研究 Agent Harness。

`v2.0.0` 的成功不以“支持更多模型”“有更多 Agent”或“图谱更漂亮”为标准，而以
可靠替代 1.19 为标准：

- CLI、Plugin/Skills、Lite/Full MCP、Zotero 的关键用户旅程无需本产品 App；
- CLI、MCP、Host handoff 与保留的 Desktop 在同一 revision 上表达相同语义；
- Graph v1 在 M2 的代表性 1.19 迁移项目上产生来源绑定的学术语义、可用查询和
  可追溯的文字结果、确定性重建与真实空/稀疏状态；局部可视化按需提供；
- 安装、升级、迁移、修复、回滚和卸载不丢失用户项目或非托管状态；
- macOS、Windows 和 Linux 的公开声明都绑定同一 exact source、包和收据；
- 1.19 保持功能冻结，2.0 Stable 后按既有策略进入 90 天维护倒计时。

Typed Kernel、Graph v2、Evidence/Reproducibility v2、机构研究模式和远程协作
仍是目标产品方向，但不再阻塞 2.0 替代和 1.19 退役。

## 3. Verified baseline updated August 13, 2026

Sections 3.1 and 3.3 preserve the August 13 evidence and gap assessment; their
historical open labels do not override the program ledger. The September 6 horizon and ADR 0218 own the new direction; the maturity rows
below describe historical capabilities rather than new CLI acceptance.

### 3.1 Release state

- exact first-usable 产品 source 为
  `cced60826ac4d7dad596669103a7e15b61868e81`，包含已合并的 App first-use
  与 native Zotero vertical；Native CI run `31438158969` 已通过该 source。
- Community Alpha promotion run `31439930097` 已针对同一 source 完成 exact-head
  verification、三目标 fresh rebuild 与 non-publishing aggregation；其受保护发布
  审批于 2026-08-11 被明确拒绝，因此没有 tag、Release 或公开资产。
- 源码版本是 `2.0.0-alpha.3`，公开标签和 Release 仍只有
  `v2.0.0-alpha.1`。
- 当前 candidate 已达到自动化 `Internally usable`，但原生 CLI 比 28 MiB
  release budget 多 68,832 B；A6 target/manual claim、A7 real-Host/update、
  A8 trust/publication 与 A9 public observation 仍未完成。
- exact macOS package 的自动化 Zotero vertical 已通过；system-profile Codex
  完成了一个 revision-bound handoff transaction，但同时暴露出 Full MCP 的
  `qiongli_orchestrator_route` 错误返回 Marketplace Lite upgrade 指令。聚焦修复及
  `EVAL-401`—`EVAL-407` 由 PR #124 承载；目标分支证据仅在受保护合并且合并后 CI
  成功后成立，且不构成 exact-package 或发布证据。Claude live
  transaction 因外部传输权限未授权而保持 open。
- `cced6082` 的既有包和 Host 证据只属于该 source。当前 route 产品修复改变了
  product/package input；若恢复 Alpha 3 发布，必须冻结并重新资格化新的 exact
  candidate，不能沿用旧候选的 A5/A6 身份。

结论：Alpha 3 的第一个自包含可用主链已有同源三平台内部候选包，但仍是
`publication_allowed=false` 的内部版本，不是已经通过 release qualification
或可公开部署的版本。

### 3.2 Implemented product foundation

| Area | Verified state | Roadmap consequence |
|---|---|---|
| Native product | Rust workspace、Tauri 2、Svelte 5、native CLI 已建立 | 不再重启 Rust migration program |
| Agent boundary | External Hosts own normal execution under ADR 0218; retained App ACP code is deferred | 不恢复 direct-provider default；复用领域任务/候选/收据，聊天历史不作业务权威 |
| Project authority | CLI 与 Desktop 共用 `ProjectStateService` | 不建立第二套 Desktop project format |
| Write safety | revision CAS、file lock、atomic replace、rollback/recovery 已实现 | 并发工作的重点是 UX、时延和失效通知，而不是重写存储层 |
| Research Library | 项目注册、迁移、导入导出、Doctor、portable identity 已实现 | 作为后续 Kernel 的项目容器 |
| Research Capture | intake、delivery、assignment、resolution、lineage、restart recovery 已实现 | 扩展科研语义，不重新设计通用 Inbox |
| Academic Graph v1 | deterministic projection、query、portfolio、timeline、visualization 已实现 | Graph v2 必须由 Kernel 演进，不能从 UI 重做 |
| Frontend contract | versioned App API、Zod、Rust fixture 和 TypeScript tests 已较严格 | 继续收敛 CLI/MCP/public schema，而非否定现有 contract |
| Orchestration | revision-bound handoff、candidate、checkpoint、ToolHost evidence binding 已实现 | 把科研 Gate 接入现有 control plane |

### 3.3 Confirmed gaps

| Gap | Evidence | Severity |
|---|---|---:|
| Native Zotero tool/Skill drift (closed on Alpha 3 integration head) | native Lite/Full registry, dispatch, Companion search/upsert, receipt validation, Skill and import fallback now share one contract | Resolved |
| Full MCP route reported Marketplace Lite during authenticated Codex use | Full server reused Lite route dispatch even while host-orchestration tools were active; PR #124 overrides the shared Full dispatch and updates canonical Skill routing | P0 fixed in PR #124; target integration remains evidence-gated |
| App install stops before official Host activation | packaged control materializes/registers the Plugin, then reports `installed-host-action-required`; the user must still copy Host commands before a later probe can reach Ready | Immediate P0 |
| Evaluation Truth V1 target acceptance is evidence-gated | PR #124 carries executable `EVAL-401`—`EVAL-411`, including six adversarial fixture families, same-case evidence/count mutations and a direct `2.x` CI workflow; acceptance requires protected merge and successful post-merge CI | Integration prerequisite |
| Academic-quality eval (closed in PR #124) | the canonical V1 suite evaluates 12 captured finding cases and reports `12 passed, 0 failed`; target-branch acceptance uses the same integration gate | Resolved in PR; integration evidence-gated |
| Scholarly source verification is mostly syntactic | Capture validates locator shape; ledger extraction trusts declared status | P1 |
| No complete typed research kernel | Graph/Capture types exist, but Study, Dataset, Variable, Outcome, AnalysisRun, Result and protocol objects are incomplete | P1 |
| Reproducibility remains contract-level | Q4 checks structure and path presence, not environment reconstruction or result replay | P1 |
| Desktop external-change visibility | No filesystem watcher or native project-change event; manual refresh remains required | P1 |
| Synchronous IPC and coarse locks | `qiongli_snapshot` and `qiongli_execute` are synchronous; some work happens under global mutexes | P1, benchmark-gated |
| Full snapshot cost | Library snapshot is bounded but scans all registered projects and canonical artifacts | P1, scale-gated |
| Packaged real-IPC E2E coverage | Frontend uses jsdom/unit coverage; real packaged IPC/concurrency/fault journeys remain limited | P1 |

### 3.4 Maturity assessment

| Dimension | Current maturity | Stable target |
|---|---:|---:|
| Local transaction and migration safety | High | Production-qualified |
| CLI/Desktop project semantic parity | Medium-high | High, revision-coherent |
| External Host orchestration control | Medium-high; existing task and evidence owners | High, Gate-integrated |
| App-owned ACP and All Chat | Retained offline lifecycle, App/history and source-candidate integration | Deferred under ADR 0218; not a standalone CLI gate |
| Academic Graph and continuity | Medium-high | Kernel-derived and migration-safe |
| Desktop responsiveness and live invalidation | Medium | Measured, cancellable and coherent |
| Cross-language public schema governance | Medium | Generated and compatibility-gated |
| Scholarly source identity and status | Low-medium | Verified or explicitly unresolved |
| Claim-evidence support integrity | Low-medium | Auditable and blocker-aware |
| Reproducibility and replay | Low | Manifested, replayed and compared |
| Executable scientific evaluation | Medium; PR #124 carries V1 cases, adversarial fixtures, same-case mutation checks and direct CI ownership; target acceptance requires protected merge and successful post-merge CI, while release gates remain open | Release-gating |
| Restricted-data and ethics governance | Early | Policy-enforced local modes |
| Multi-user institutional collaboration | Not a 2.0 foundation | Post-Stable unless separately approved |

## 4. Reclassification of earlier recommendations

此前分析中的方向大体正确，但必须按当前实现重新分类：

| Earlier recommendation | Current finding | Decision |
|---|---|---|
| Make bundled App integrations effective | Existing App-mediated activation and CLI lifecycle are retained | Reuse fixed activation plans and fresh probes in the independent CLI lane |
| Improve bundled Plugin quality | PR #124 repairs the bounded Skill gaps and 12 academic-quality fixtures; canonical CI and mutation evidence are implemented | Integrate the Evaluation Truth slice through its existing evidence gate without broadening the evaluator |
| Fix eval false-green before expansion | Implemented and locally verified in PR #124; target acceptance requires protected merge and successful post-merge CI | Preserve as P1 prerequisite; do not rebuild a second evaluator |
| Build a Typed Research Kernel | Graph/Capture provide partial foundation, not a complete Kernel | Post-2.0 M4 |
| Build Evidence v2 | Locator syntax exists; identity, status and support verification remain incomplete | Post-2.0 M4 |
| Add RunManifest/replay | Orchestration hashes are not research run manifests | Post-2.0 M5 |
| Make Q1-Q4 executable | Contracts and auditors exist, but deterministic semantics are incomplete | Post-2.0 M5 after Evidence/Repro |
| Start R4C Academic Graph | Stale recommendation: Graph v1 and UI already exist | Preserve v1; derive Graph v2 from Kernel |
| Replace unsafe Desktop storage | Incorrect framing: shared service and CAS already exist | Retain storage; improve sync, jobs and E2E |
| Replace one global loading boolean | Active-operation counting and route-level states partly mitigate it | Fix only reproduced 2.0 instability; broader jobs remain post-2.0 M6 |
| Make every Tauri command async immediately | Risk is credible but not yet measured for every operation | Benchmark first; migrate long operations and lock scopes |
| Build real-time team collaboration | Large threat-model and scope expansion | Defer to 2.1 |
| Adopt external research standards internally | Direct adoption would over-constrain the Kernel | Keep internal model; add export adapters post-2.0 M6 |
| Add arbitrary agents/providers/domain packs | Does not close replacement gaps | Qualify selected External Hosts; defer App ACP and broader expansion |

## 5. Product boundary for v2.0.0

### 5.1 In scope for v2.0 replacement

- one local-first Research Library containing portable research projects;
- selected External Hosts through independently qualified native CLI,
  Plugin/Skills and Lite/Full MCP paths;
- source-bound tasks, candidates and receipts; same-device collaboration follows
  the single-Host baseline and does not gate its first independent CLI release;
- native CLI and Zotero Companion; retained App support stays in its own lane;
- the accepted Graph v1 semantic projection plus one representative migrated-
  project query and source-traceability journey in M2; visualization is optional;
- the existing deterministic Evaluation Truth checks and risk-triggered security,
  schema, data-loss and authorization checks;
- auditable export, migration, rollback and recovery for the replacement journey;
- production-qualified macOS, Windows and Linux targets according to the exact
  target claim matrix;
- the existing single-source Workflow/Skill and generated Plugin distribution path.

### 5.2 Explicitly out of scope for v2.0.0

- hosted multi-user synchronization or real-time editing;
- an authenticated remote Capture relay;
- a Qiongli-owned direct model-provider API client or silent transport fallback;
- new App/embedded-chat features, React/Electron migration and a general Agent daemon;
- automatic interpretation of arbitrary research-directory prose as verified facts;
- autonomous ethics, IRB, submission-readiness or causal-validity approval;
- an opaque database as the only authority for research meaning;
- majority vote between agents as proof of correctness;
- a single unexplained “Research Quality 87/100” score;
- unlimited domain-pack, provider or UI-feature expansion before trust gates close.
- Graph v2, a complete Typed Research Kernel, Evidence/Reproducibility v2,
  institutional research modes, submission freeze and external-standard adapters.

## 6. Target authority model

Qiongli must keep four authority layers distinct:

```text
Layer 1: Portable canonical research record
  Markdown / CSV / BibTeX / versioned JSON or JSONL
  + typed IDs, anchors, manifests and explicit human decisions

Layer 2: Immutable receipts and event history
  capture, delivery, resolution, run, gate, approval and migration receipts

Layer 3: Rebuildable projections
  Typed Kernel view, Academic Graph, Portfolio, Timeline, search index,
  Scientific Health and interoperability exports

Layer 4: Presentation caches
  Desktop route state, pagination cursors, layout and transient operation state
```

Rules:

1. Layer 3 and Layer 4 may always be deleted and rebuilt from Layer 1 and Layer 2.
2. Graph or UI state may never silently overwrite a canonical artifact.
3. Every typed object must expose its portable source and anchor.
4. A field must have one declared authority; duplicate representations require an
   explicit reconciliation rule.
5. Model output remains a candidate until schema, evidence, revision and approval
   checks accept it.

## 7. Program workstreams

| ID | Workstream | Outcome | Stable exit condition |
|---|---|---|---|
| `GOV` | Program and contract governance | One roadmap/status/schema authority | No live-state contradiction; accepted items have evidence |
| `REL` | Release and distribution | Exact-source, target-native, reversible releases | Every claim binds CI, package, receipt and trust bundle |
| `CLI` | Standalone native delivery and local collaboration | Window-free installation, research and same-device Host work | Independent package, approval and declared Host journeys have exact evidence |
| `EVAL` | Scientific evaluation | Executable, adversarial, calibrated evals | Zero false-pass blocker fixtures |
| `KRN` | Typed Research Kernel | Versioned scholarly objects and relationships | Every object is portable, anchored and migratable |
| `EVD` | Evidence integrity | Source identity, status, locator and support verification | Central claims are verified or explicit gaps |
| `RPR` | Reproducibility | Inputs-to-results manifest and replay | Reference analyses reproduce within declared tolerance |
| `GATE` | Executable Q1-Q4 | Deterministic, verifier and advisory Gate layers | PASS has complete machine evidence |
| `PLT` | App/CLI/MCP convergence | Coherent revisions, jobs, deltas and public contracts | No cross-surface semantic drift |
| `ORC` | Governed orchestration | Gate-driven candidate review and approved apply | High-risk changes cannot self-approve |
| `SEC` | Security and research-data governance | Untrusted-content isolation and research modes | Restricted/Offline policies fail closed |
| `UX` | Scientific research UX | Explainable health, evidence and recovery views | Every warning has cause, evidence and next action |
| `INT` | Interoperability | Auditable external export/import adapters | Round-trip or declared-loss reports pass |
| `PILOT` | Research validation | Representative projects and expert review | Independent researchers can reproduce the evidence path |

## 8. Dependency and release sequence

```mermaid
flowchart TD
    M0I["M0 internal first-usable spine: closed"] --> M0R["M0 external release qualification: open"]
    M0I --> M1["M1: replacement truth and platform baseline"]
    M1 --> CLI["CLI-401 to CLI-405: standalone single-Host baseline"]
    CLI --> CLIREL["CLI-410: separately authorized CLI release"]
    CLI --> LOCAL["CLI-406 to CLI-408: local collaboration"]
    LOCAL --> LOCALREL["CLI-411: separately authorized collaboration release"]
    CLIREL --> LOCALREL
    LOCALREL --> REMOTE["CLI-412: optional cross-device scope"]
    CLI --> M2["M2: 2.0 product replacement and migrated Graph v1"]
    M2 --> M3["M3: 2.0 RC, Stable and cutover"]
    M0R --> PUB["Optional Alpha 3 publication"]
    M3 --> M4["M4 / 2.1: typed research and evidence kernel"]
    M4 --> M5["M5 / 2.1: reproducibility and executable gates"]
    M5 --> M6["M6 / 2.1: integrated research governance and interoperability"]
    M6 --> M7["M7 / 2.1+: collaboration and institutional expansion"]
```

并行规则：

- `REL`、安全测试和文档治理贯穿所有阶段；
- M0 的 live Host、target-native、trust、update 和 publication 权限门可以继续
  open/deferred；它们不再阻塞不需要这些权限的 M1 代码工作，但也不能被 M1
  的测试或提交替代；
- 保持一个当前集成目标；接口稳定、文件责任清晰的工作可并行，不再用 Trellis
  task 生命周期串行阻塞。master roadmap 的 current horizon 决定 next 顺序，
  program ledger 与 current index 记录 live state、blocker 和 exact evidence；
- `EVAL-401`—`EVAL-411` 由 PR #124 进入受保护 `2.x`，其 target-branch acceptance
  只引用 program ledger 中的合并提交和合并后 CI，且不构成 release acceptance；
- `PLT` 替代链路和 Graph v1 真实项目验证先于 Kernel 实现；
- Evidence 和 Reproducibility 可在 Kernel schema 冻结后并行；
- Graph v2、Scientific Health 和 orchestration Gate integration 必须等待
  Kernel/Evidence/Gate 合约稳定；
- 远程协作、Relay 和大规模领域扩张不得占用 `v2.0.0` 关键路径。

### 8.1 GitHub program mapping

The public [Qiongli 2.x Research Harness Roadmap](https://github.com/users/jxpeng98/projects/1)
is the collaboration and visualization surface for this program. Repository
plans and pull requests are the local execution surface. Neither replaces this
document's long-term ordering or the acceptance ledger's evidence authority:

| GitHub object | Program meaning | Authority rule |
|---|---|---|
| Implementation plan | one current user outcome with bounded increments and checks | reuse existing notes; no mandatory task engine or duplicate backlog |
| Project | cross-release roadmap, forecasts, evidence and workstream views | derived from this roadmap and the program ledger |
| Milestone | one release/phase boundary from M0 through M7 | exit requires this document's Gate, not a due date |
| Epic Issue | bounded, independently reviewable group of task IDs | closing requires accepted evidence for every included task |
| Task ID | smallest program-ledger unit | identity, description and order come from this document; live state comes from the ledger |
| Pull Request | implementation and review evidence | merge alone does not imply Epic, Milestone or Gate acceptance |
| GitHub Release | an exact immutable published candidate | created only through the release authorization in Section 19 |

GitHub forecast dates are rolling planning windows rather than commitments or
publication authorization. M0 release qualification remains an open evidence
lane; this roadmap's current horizon owns the immediate code order, while the
generated current index reports its state and evidence. M2-M3 are the 2.0
replacement and cutover path; M4-M7 remain post-2.0 horizons until their entry
Gates are met.
Project status values mirror the program ledger:
`Proposed`, `Active`, `Accepted`, `Blocked`, `Deferred` and `Superseded`.

The initial GitHub issue population is intentionally limited to 32 Epic Issues.
Repository audit found that those Issues map 232 IDs and omit `REL-300`; remote
reconciliation remains separate work. All 249 repository task IDs, detailed state,
exact-head invalidation and acceptance receipts remain in the machine-readable
ledger and linked evidence rather than being inferred from Issue checkboxes.

## 9. Milestone M0 — v2.0.0-alpha.3 exact-head closure

Purpose: 先闭合 App、native CLI、Plugin/Skills、Lite/Full MCP 与 Zotero 的
first-usable 产品主链，再资格化已经冻结的 Alpha 3 公开发布面；不引入新的科研 Kernel。

Execution authority: completed Trellis tasks record the internal product spine,
App-managed official-Host-CLI activation, and executable Plugin-quality slices.
This roadmap's current horizon owns development order; the generated current
program index reports state and evidence. The existing Alpha 3 plan and
acceptance ledger continue to own release transitions and evidence; none of
these development tasks closes M0 qualification by itself.

Timebox guidance: one release-focused slice; any non-release feature moves to
Alpha 4.

### Entry state

- A0-A4 historical local/source gates are recorded as accepted;
- `cced6082` contains the merged first-use and native Zotero verticals;
- Native CI `31438158969` and promotion `31439930097` produced one exact,
  non-publishing three-target internal candidate;
- protected publication authorization was rejected, and the native CLI remains
  68,832 B over its release budget;
- exact-package Zotero automation passed and one authenticated Codex transaction
  produced local evidence; Claude live execution and all publication actions were
  skipped because their required authority was not granted;
- the Codex run exposed a Full/Lite route-profile mismatch, so `cced6082` cannot be
  promoted after the current product fix without a new exact-head candidate;
- public Alpha 3 tag and Release are absent.

### Checklist

- [x] `REL-300` Close the self-contained App/CLI/Plugin/Skills/MCP/Zotero
  first-usable spine under the completed Trellis task.
- [x] `REL-301` Freeze the exact current candidate commit after release-blocker fixes.
- [x] `REL-302` Re-run all local A5 source, frontend, release-policy and diff gates.
- [x] `REL-303` Require successful Native CI for the exact frozen commit.
- [x] `REL-304` Generate a new Community Alpha candidate from that exact commit.
- [ ] `REL-305` Complete exact-package R5D Zotero, R5E visual, R5F control-plane and R5G workspace acceptance.
  Exact-package R5D Zotero automation and product-control acceptance passed; the
  CLI budget plus R5E/R5F/R5G named manual observations remain open.
- [ ] `REL-306` Complete macOS, Windows and Linux target-native receipts for every claimed capability.
  Fresh packages exist for all three targets; capability-specific target claims
  remain open.
- [ ] `REL-307` Complete independent authenticated Codex and Claude Code revision-bound handoff receipts.
  A local authenticated Codex transaction exists for `cced6082`, but it required
  bypassing the incorrect Lite route result that this task fixes. Claude live
  execution was not authorized. REL-307 therefore remains open, and any future
  acceptance must bind both Hosts to the next exact product candidate.
- [ ] `REL-308` Complete the declared Alpha 1-to-Alpha 3 update/rollback journey or switch truthfully to manual replacement.
- [ ] `REL-309` Generate and independently verify checksums, SBOMs, provenance, detached signatures and update metadata.
- [ ] `REL-310` Publish only after A8 authorization binds source, packages, receipts and trust artifacts.
- [ ] `REL-311` Run public-download, startup, Host and rollback-trigger observation under A9.
- [ ] `REL-312` Record a redacted A8 publication-authorization receipt naming the approving role, exact commit, asset digests, channels, decision, constraints and expiry.
- [ ] `REL-313` Push release state in the declared order: immutable tag, signed assets, update/package metadata, independent public verification, then announcement.
- [ ] `REL-314` Never replace a published tag or asset in place; hold, withdraw or supersede a failed candidate with a new version and an explicit correction notice.
- [x] `GOV-301` Reconcile `CHANGELOG.md`, candidate notes and the acceptance ledger so only one publication state is expressed.

### Exit gate

- the tag, GitHub Release, source commit, CI run, candidate set, receipts,
  checksums, SBOM, provenance, signature and notes identify one immutable release;
- no target borrows evidence from another operating system;
- no receipt contains credentials, host paths, prompts, responses, conversations or
  research content;
- post-release smoke passes or the documented withdrawal/rollback path is activated.

### Non-goals

- no Eval engine redesign;
- no Kernel schema migration;
- no Desktop concurrency refactor;
- no new provider, Host, domain pack or major UI route.

### Code-forward boundary

M0 is no longer a blanket development freeze. Its remaining target-native,
manual, live-Host, update, trust and publication work may remain open when it
requires unavailable authority. Close the App CLI/Plugin activation task first;
only a fixed official Host CLI plan plus a fresh positive probe may report Ready.
PR #124 carries the `EVAL-409`—`EVAL-411` slices. Wider M1 work resumes only
after target integration is accepted or explicitly deferred. Do not mark M0
exited, publish Alpha 3, or reuse
`cced6082` receipts for any changed product source.

## 10. Milestone M1 — v2.0.0-alpha.4 Evaluation Truth and Platform Baseline

Purpose: eliminate false confidence, expose every unverified 1.19 replacement
surface, and establish one measurable platform baseline before product cutover.

Recommended planning size: two to three focused slices.

Entry rule: M0's external/manual release evidence may remain open. Before wider
M1 work resumes, close or explicitly defer the App CLI/Plugin activation gate.
PR #124 carries the Plugin-quality and `EVAL-409`—`EVAL-411` slices. Target
acceptance requires protected merge and successful post-merge CI. These commits
target Alpha 4 development and grant no Alpha 3 release or publication claim.

### 10.0 CLI-first delivery and same-device collaboration

The proposal's `LF-Q01`—`LF-Q12` aliases map one-to-one to the canonical rows
below. Only the program ledger records their state; there is no second tasks.json.
Independent CLI release (`CLI-410`) depends on the single-Host baseline, not on
collaboration or extra Hosts. Cross-device work (`CLI-412`) is last and deferred.
Existing backup/portable-project behavior remains supported during this sequence.

- [ ] `CLI-401` Audit the current branch, GUI dependencies and retained source; adopt the CLI-first direction and close the App development stage (LF-Q01).
- [ ] `CLI-402` Separate a pure native CLI/MCP target from graphical build, test and launch dependencies while preserving command and service behavior (LF-Q02).
- [ ] `CLI-403` Qualify independent resources, package identity, trust, installation, update and rollback without an App bundle (LF-Q03).
- [ ] `CLI-404` Provide window-free Host integration and a verified human approval path using existing preview/apply owners (LF-Q04).
- [ ] `CLI-405` Complete one real Host research journey and same-device handoff with source-bound candidates, approved writes and restart recovery (LF-Q05).
- [ ] `CLI-406` Extend existing task/checkpoint owners with atomic local claims, isolated candidates and exact-digest review contracts (LF-Q06).
- [ ] `CLI-407` Complete two actual local Host sessions performing bounded work and candidate review before human commit (LF-Q07).
- [ ] `CLI-408` Prove local claim conflict, stale sources/reviews, cancellation, duplicate commit, crash recovery and approval revocation cases (LF-Q08).
- [ ] `CLI-409` Qualify additional Hosts independently against the same native contracts and declared capabilities (LF-Q09).
- [ ] `CLI-410` Qualify and separately authorize the standalone CLI baseline release without waiting for local collaboration (LF-Q10).
- [ ] `CLI-411` Qualify and separately authorize the local collaboration release after real two-Host and fault evidence (LF-Q11).
- [ ] `CLI-412` Evaluate optional cross-device migration/synchronization only after local collaboration and a new scope decision (LF-Q12).

### 10.1 Evaluation truth

The checked `EVAL-401`—`EVAL-411` items below mean implemented and locally
verified in PR #124. They establish target-branch evidence only after protected
merge and successful post-merge CI; they do not establish exact-package or
release acceptance.

- [x] `EVAL-401` Mark every expected artifact as `required` or `optional`; missing required artifacts fail.
- [x] `EVAL-402` Replace free-form `validation` strings with versioned typed assertions.
- [x] `EVAL-403` Reject unknown assertion types instead of silently ignoring them.
- [x] `EVAL-404` Require `executed_assertions > 0` for a successful case.
- [x] `EVAL-405` Treat required `SKIP`, `BLOCKED`, parse error and unavailable validator as non-success.
- [x] `EVAL-406` Implement initial validators: schema, field constraint, count conservation, cross-artifact consistency, locator syntax, citation identity and file digest.
- [x] `EVAL-407` Emit deterministic JSON and JUnit receipts with case, assertion, evidence, status and reason code.
- [x] `EVAL-408` Add empty-project, missing-artifact, malformed, keyword-only, contradictory and stale-artifact fixtures.
- [x] `EVAL-409` Convert academic-quality fixtures from declared scores into executable inputs and expected findings.
- [x] `EVAL-410` Make one canonical eval command own CI; legacy Python entry points become tested compatibility shims or are removed.
- [x] `EVAL-411` Add mutation tests proving that deleting evidence or changing a count makes a previously passing case fail.

Mandatory success predicate:

```text
required_missing == 0
executed_assertions > 0
failed_assertions == 0
blocked_assertions == 0
unknown_validation_types == 0
```

### 10.2 Roadmap, ADR and schema governance

- [ ] `GOV-320` Publish the replacement matrix and three-tier verification
  policy; keep unverified user journeys open and preserve exact historical
  evidence for its original scope.
- [ ] `GOV-401` Create a machine-readable program ledger with `id`, `state`, `owner`, `dependencies`, `evidence`, `commit`, `run`, `updated_at` and `blocker`.
- [ ] `GOV-402` Restrict states to `proposed`, `active`, `accepted`, `blocked`, `deferred` and `superseded`.
- [ ] `GOV-403` Require evidence for `accepted`; unchecked boxes in historical plans have no status authority.
- [ ] `GOV-404` Generate the current roadmap index from the program ledger.
- [ ] `GOV-405` Correct the architecture overview to Tauri/Svelte, Rust native and host-driven execution.
- [ ] `GOV-406` repair the ADR registry, resolve the duplicate ADR 0208 identifier and update the machine-readable decision inventory.
- [ ] `GOV-407` Audit the 1.x parity ledger so “classified” is not reported as “implemented”.
- [ ] `GOV-408` Record one schema-authority ADR: Rust domain types generate versioned JSON Schema; TypeScript/Zod, MCP and public CLI schemas consume generated contracts and golden fixtures.
- [ ] `GOV-409` Add compatibility classification for every public schema change: additive, migratable-breaking or unsupported-breaking.
- [ ] `GOV-410` Publish one versioned authorization matrix covering research mutations, restricted-data movement, local repository writes, Git push/PR/merge and release publication.
- [ ] `GOV-411` Encode non-transitive authority: edit does not imply commit, commit does not imply push, push does not imply merge, and green CI does not imply release.
- [ ] `GOV-412` Define a redacted authorization-receipt schema bound to action, object scope, actor role, project/source revision, plan or artifact digest, decision, constraints, issue time and expiry.
- [ ] `GOV-413` Configure protected-branch and CODEOWNER/reviewer policy for security, schema, migration, release, research-Gate and authorization changes.
- [ ] `GOV-414` Add version-controlled pre-commit, pre-push, PR and release checklists with machine-verifiable evidence where possible.
- [ ] `GOV-415` Define exact-head evidence invalidation, feature-branch history-rewrite limits and an absolute no-force-push rule for protected branches, release branches and tags.
- [ ] `GOV-416` Keep merge authorization, release authorization and public-announcement authorization as separate decisions and receipts.
- [ ] `GOV-417` Define authorization denial, expiry, revocation, emergency hotfix and post-incident reconciliation paths.
- [ ] `GOV-418` Add policy-as-code negative tests proving that an Agent, CI job or successful check cannot approve its own privileged action or widen its granted scope.

### 10.3 Retained Desktop/ACP source and deferred follow-ups

- [ ] `PLT-401` Build deterministic small, medium and product-limit fixtures using the actual 512-project, 1,024-capture and graph/portfolio bounds.
- [ ] `PLT-402` Record startup, snapshot, project refresh, Capture load, Graph build/query, Portfolio rebuild, import/export, memory and IPC payload P50/P95.
- [ ] `PLT-403` Add one-over-limit rejection fixtures so bounds remain explicit and fail closed.
- [ ] `PLT-404` Complete the bounded ACP v1 lifecycle for pinned Codex and Claude: participant-scoped session identity, unknown-session rejection, capability/auth negotiation, repeated turns, interactive permission and wakeable cancellation, preserving External Host mode.
- [ ] `PLT-405` Deliver one recoverable single-Agent App research journey: private All Chat persistence, snapshot/control/stream contracts, Workflow/Skills and Full MCP context, source-linked candidates, approved project changes, stale-state rejection and resume.
- [ ] `PLT-406` Extend the deterministic single-Agent research journey to one coordinator and at most two bounded worker/reviewer sessions; project existing task/handoff/evidence transitions and prove child cancellation, adapter loss, crash and restart recovery.
- [ ] `PLT-407` Define latency, memory, UI-blocking and IPC budgets from measured results; do not invent absolute SLOs before this step.
- [ ] `PLT-408` Define the narrow ACP session/job ownership, lock order, permission-response, timeout and cancellation contract before long-running App commands; keep general job-system changes in M6.

### 10.4 External-content threat model

- [ ] `SEC-401` Mark PDF, web, repository, data documentation and imported notes as untrusted content.
- [ ] `SEC-402` Separate research content from control instructions at every Host/Tool boundary.
- [ ] `SEC-403` Prove external content cannot expand ToolHost permissions or satisfy approvals.
- [ ] `SEC-404` Add prompt-injection, embedded-object, oversized-document, archive and path-escape adversarial fixtures.
- [ ] `SEC-405` Add quarantine and safe-inspection states for suspicious or unsupported imported content.

`SEC-401` -> `SEC-402` -> `SEC-403` is the prerequisite chain for enabling
Host research tools and writes in `CLI-404`. Prove that external source text cannot change
instructions, widen adapter/tool permissions, or substitute for project approval.
The full import adversarial corpus and quarantine UX remain `SEC-404`—`SEC-405`;
they do not delay the bounded offline CLI build/entry separation.

### 10.5 1.19-to-2.0 replacement matrix

The 16-row parity ledger remains a bounded classification contract. This matrix
adds the user-visible cutover truth; code presence or historical fixture evidence
does not make a row ready.

| Surface | 1.19 oracle | Current 2.x evidence | 2.0 cutover requirement | Owner |
|---|---|---|---|---|
| CLI lifecycle | `v1.19.0-beta.1` install/setup/doctor/update/remove | Native focused and historical package receipts; current package still unverified | Clean install, upgrade, repair, rollback and uninstall on the frozen candidate | `PLT-320`, `REL-913` |
| Plugin and Skills | 1.19 Host-visible workflow and Skill behavior | Canonical content and generated bundles exist; isolated-client and historical receipts are narrower than migrated use | Same canonical content reaches supported Hosts, reports exact identity/version, and completes one critical workflow | `PLT-320` |
| Lite/Full MCP | 1.19 tool discovery and workflow execution | Native protocol suites exist; earlier authenticated Full route exposed a Lite-profile mismatch | Current supported Hosts discover and execute the declared Lite/Full tools without profile drift | `PLT-320` |
| Zotero | 1.19 discovery/search/write journey | Exact historical automated vertical exists | Frozen candidate proves supported discovery, read and approved write without losing library ownership | `PLT-320` |
| App | 1.19 CLI workflow remains the behavior oracle | App/API tests and historical package evidence exist; reported runtime flow remains unstable | App consumes the same native owners and completes setup, status, recovery and critical workflow without App-only logic | `PLT-321` |
| Research Graph v1 | 1.19 project artifacts plus accepted portable graph contracts | Deterministic fixtures and focused Graph v1 continuity repair exist | In M2, one representative migrated project produces source-bound scholarly nodes/relations, useful query and readable source traces, deterministic rebuild and truthful empty/sparse diagnostics; visualization is optional | `PLT-322` |

Rows remain open until their named candidate evidence exists. Graph v2 and the
Typed Research Kernel cannot be substituted for Graph v1 cutover evidence.

Canonical Workflow/Skill content remains under `content/`; Plugin trees,
installed Skills, embedded packs and release payloads remain generated outputs.
A compatible content improvement is materialized from that source for every
supported line. If a behavior needs a 2.x-only native contract, 1.19 receives an
explicit fallback/non-claim rather than a manually maintained content fork.

### Exit gate

- empty and keyword-only projects cannot pass;
- every required check executes or blocks the run;
- current architecture and roadmap status have one non-contradictory authority;
- performance and concurrency work has a repeatable baseline and frozen budgets;
- real IPC/concurrent-write tests show no silent overwrite;
- external content cannot control tools, approvals or policy.

## 11. Milestone M2 — v2.0.0-beta replacement and migrated-project dogfood

Purpose: close the shared 1.19 replacement path before treating App presentation
or a new research abstraction as product readiness.

Recommended planning size: three independently reviewable business slices.

### Checklist

- [ ] `PLT-320` Prove the shared native CLI -> Plugin/Skills -> Lite/Full MCP ->
  Zotero replacement vertical against current supported Hosts without duplicate
  canonical content or App-owned product logic.
- [ ] `PLT-321` Stabilize App setup, status, recovery and critical workflow as a
  client of the same native contracts, with explicit stale/error states.
- [ ] `PLT-322` Accept Graph v1 on one representative migrated 1.19 project with
  source-bound scholarly semantics, useful query and visualization, deterministic
  rebuild, and truthful empty/sparse diagnostics.

`PLT-322` above preserves its accepted historical scope. September 8's CLI-first
presentation decision governs future qualification: source-traceable query results
remain required, while new visualization is optional and separately qualified.

### Exit gate

- every replacement-matrix row has current Slice evidence or an explicit blocker;
- CLI, Plugin/Skills, MCP and Zotero succeed before App-only evidence is considered;
- Graph v1 semantic acceptance proves source-bound scholarly nodes/relations and
  deterministic rebuild independently of presentation;
- Graph v1 query acceptance proves useful, source-traceable results and truthful
  empty/sparse diagnostics on that same migrated project; any offered visualization
  is qualified separately and is not a CLI baseline or M2 exit prerequisite;
- no open P0/P1 remains in the replacement flow;
- Graph v2 expansion and the Typed Research Kernel remain separate M4 scope and
  cannot satisfy either Graph v1 gate.

## 12. Milestone M3 — v2.0.0 RC, Stable and 1.19 cutover

Purpose: freeze one exact replacement candidate, prove migration and recovery,
ship 2.0, and start the existing 90-day 1.x maintenance countdown.

Stable is evidence-driven and has no fixed calendar date. Ordinary Slice CI does
not authorize this milestone; it requires an explicit Acceptance run.

### 12.1 Contract and migration freeze

- [ ] `REL-901` Freeze public schema IDs, semantic meanings and compatibility window.
- [ ] `REL-902` Prove N-2 supported project and global-state migration with rollback.
- [ ] `REL-903` Prove forward-version files fail closed and remain unmodified.
- [ ] `REL-904` Run disaster recovery for interrupted migration, missing index, corrupted derived state, lost registration and partial update.
- [ ] `REL-905` Publish data ownership, backup, export, uninstall and end-of-support policy, including the existing 90-day post-Stable 1.x support window.
- [ ] `REL-906` Retire legacy 1.x source paths only after packaged replacement, representative migration and rollback acceptance prove no recovery dependency remains; retain the immutable 1.19 oracle.

### 12.2 Security, reliability and performance

- [ ] `SEC-901` Complete threat-model review for Host, MCP, imported content, ToolHost, update, project and classified-data boundaries used by the 2.0 claim.
- [ ] `SEC-902` Run property, fuzz and fault-injection suites for changed schemas, IDs, paths, locks, transactions, archives and network inputs.
- [ ] `SEC-903` Run the bounded release-candidate soak required by the declared 2.0 limits.
- [ ] `PLT-901` Meet frozen P50/P95 latency, memory, payload, cancellation and UI-blocking budgets on supported targets.
- [ ] `PLT-902` Complete packaged real-IPC, crash/restart, concurrent CLI/Desktop and external-file-change matrices for claimed workflows.
- [ ] `UX-901` Complete automated and human WCAG 2.2 AA-oriented acceptance for supported Desktop surfaces.
- [ ] `SEC-904` Confirm zero secret, path, prompt, response, conversation and restricted-content leakage in release artifacts and receipts.

### 12.3 Production distribution

- [ ] `REL-910` Produce reproducible or fully provenance-bound macOS, Windows and Linux artifacts from one accepted source.
- [ ] `REL-911` Complete macOS Developer ID/notarization and Windows Authenticode/timestamping for production claims.
- [ ] `REL-912` Publish Homebrew arm64/Intel, Scoop and WinGet projections from the same immutable asset digests.
- [ ] `REL-913` Prove clean install, upgrade, repair, rollback and uninstall without deleting user projects or unmanaged state.
- [ ] `REL-914` Verify checksums, SBOM, provenance, signatures and public downloads independently.
- [ ] `REL-915` Publish a bounded revocation, withdrawal and replacement process.

### 12.4 Replacement acceptance

- [ ] `PILOT-901` Complete blinded expert review across the five core research types claimed by 2.0.
- [ ] `PILOT-902` Measure expert agreement, unsupported-claim escape rate, correction effort and reproduction success for claimed behavior.
- [ ] `PILOT-903` Complete a representative migrated real-project pilot without storing Host conversations.
- [ ] `PILOT-904` Resolve every critical methodological or evidence disagreement in the 2.0 claim, or document an explicit non-claim.
- [ ] `PILOT-905` Publish a model/Host capability matrix based on observed receipts, not marketing equivalence.

### Stable exit gate

Stable requires a green replacement matrix, one exact packaged three-target
candidate, current supported-Host evidence, representative project migration,
Graph v1 acceptance, rollback/recovery, accessibility, trust artifacts and no
open P0/P1 in the advertised workflows. Release authorization remains separate
from green CI. After Stable, the branch policy starts the 90-day 1.x maintenance
countdown; `REL-906` closes only after that window and its retirement gate pass.

## 13. Milestone M4 — Post-2.0 Typed Research and Evidence Kernel

Purpose: create the minimum typed scientific object model required for evidence
verification, reproducibility and executable quality gates without replacing
portable artifacts with an opaque database.

Recommended planning size: four to six focused slices.

### 13.1 Kernel contract

- [ ] `KRN-501` Publish a Kernel ADR defining authority, migration, projection and extension rules.
- [ ] `KRN-502` Define stable semantic IDs separately from capture, timeline and revision event IDs.
- [ ] `KRN-503` Define versioned objects for `ResearchQuestion`, `Hypothesis`, `Claim`, `Source`, `EvidenceAssertion`, `Locator`, `Decision`, `Method`, `Dataset`, `Variable`, `Outcome`, `AnalysisRun`, `Result`, `Artifact`, `GateResult`, `Approval` and `Waiver`.
- [ ] `KRN-504` Define typed relations including supports, weakens, contradicts, derived-from, uses-method, operationalizes, produced-by, supersedes and bounded-by.
- [ ] `KRN-505` Declare field-level authority when the same object appears in Markdown, CSV, BibTeX and JSONL.
- [ ] `KRN-506` Keep narrative prose portable; only machine-verifiable fields become mandatory typed records.
- [ ] `KRN-507` Provide adapters for all Alpha 3 canonical graph sources and explicit diagnostics for unsupported files.
- [ ] `KRN-508` Add deterministic canonical serialization, stable digest and rebuild tests.
- [ ] `KRN-509` Add forward migration, backup, rollback and read-only downgrade behavior.
- [ ] `KRN-510` Add round-trip tests proving no silent loss of decisions, limitations, citations, anchors or provenance.
- [ ] `KRN-511` Preserve domain extensions through namespaced fields; core validators reject unregistered changes to core semantics.

### 13.2 Evidence identity and verification

- [ ] `EVD-501` Normalize DOI, PMID, PMCID, arXiv, ISBN, Zotero key, URL, citation key and local artifact identities.
- [ ] `EVD-502` Store immutable metadata snapshots with provider, retrieval time, query or lookup identity, content digest and license/access state.
- [ ] `EVD-503` Separate source identity state from availability, version/status, locator validity and claim support.
- [ ] `EVD-504` Support `verified`, `unresolved`, `conflicting`, `corrected`, `retracted`, `unavailable` and `stale` source states.
- [ ] `EVD-505` Verify identifier-to-title/author/venue matching instead of treating a resolvable DOI as sufficient.
- [ ] `EVD-506` Model preprint, version-of-record, correction and retraction relations without overwriting history.
- [ ] `EVD-507` Verify page, section, paragraph, table, figure, dataset row or analysis-output anchors when access permits.
- [ ] `EVD-508` Store support direction, directness, claim-strength limit, independence and limitations for every EvidenceAssertion.
- [ ] `EVD-509` Distinguish citation presence, source authenticity, relevance and actual support.
- [ ] `EVD-510` Put unresolved identity, unavailable full text and unsupported claims into explicit queues; never upgrade them to verified automatically.
- [ ] `EVD-511` Add human adjudication receipts for support/contradiction disputes and waivers.
- [ ] `EVD-512` Propagate correction, retraction and source-version changes to affected claims, gates and submission freezes.

### 13.3 Graph v2 as a projection

- [ ] `KRN-520` Add Study, Dataset, Variable, Outcome, AnalysisRun and Result nodes only after Kernel identities are frozen.
- [ ] `KRN-521` Generate Graph v2 exclusively from Kernel/canonical records plus explicit semantic links.
- [ ] `KRN-522` Preserve asserted, inferred, disputed, superseded and rejected relation states.
- [ ] `KRN-523` Require source anchor and evidence limit for every non-structural scholarly edge.
- [ ] `KRN-524` Produce deterministic Graph v1-to-v2 migration and revision diff.
- [ ] `KRN-525` Prove Graph, Portfolio and Timeline can be deleted and rebuilt without changing canonical research records.

### Exit gate

- every Kernel object has a stable identity, portable authority and source anchor;
- the same inputs generate byte-stable canonical records and graph identities;
- source identity, availability, status, anchor and support are independently represented;
- unverifiable evidence remains non-green;
- migrations are reversible and preserve all accepted Alpha 3 research meaning;
- Graph remains a rebuildable projection, never the only fact store.

## 14. Milestone M5 — Post-2.0 Reproducibility and Executable Gates

Purpose: turn Q1-Q4 from document contracts into evidence-backed, executable
release gates and connect research results to reproducible runs.

Recommended planning size: four to six focused slices after the Kernel schema is
stable.

### 14.1 Reproducibility manifest

- [ ] `RPR-601` Define a native, versioned `ReproducibilityManifest` and immutable `RunReceipt`.
- [ ] `RPR-602` Record input identities, digests, provenance, license/access state and research-data classification.
- [ ] `RPR-603` Record code, notebook, script, configuration and dependency-lock digests.
- [ ] `RPR-604` Record OS, architecture, runtime/tool versions, locale, relevant environment identity and container/lockfile where used.
- [ ] `RPR-605` Record command, arguments, execution order, working-directory class, random seeds and deterministic/nondeterministic declaration.
- [ ] `RPR-606` Record expected and observed outputs, result identity, digest, comparison method and scientific tolerance.
- [ ] `RPR-607` Link every result used by a claim to its producing run and exact output anchor.
- [ ] `RPR-608` Record model Host, workflow/profile/task digests and approvals without storing prompts, responses or conversations.
- [ ] `RPR-609` Distinguish reproducible, partially reproducible, non-reproducible-by-design, blocked and not-attempted states.
- [ ] `RPR-610` Build a bounded replay runner with clean-environment, timeout, cancellation and output-comparison receipts.
- [ ] `RPR-611` Treat unavailable private data, proprietary software and nondeterminism as explicit limits, not automatic failure or invented success.
- [ ] `RPR-612` Add clean-room reference runs for at least one Python, R, Stata-compatible specification or native method path according to declared project support.

### 14.2 Executable Q1-Q4

Each Gate has three layers:

1. deterministic structural and invariant checks;
2. source, evidence or run verification;
3. provenance-bearing human or model advisory review.

Layer 3 may add findings, but it cannot independently convert a failing or
unverified deterministic Gate into PASS.

- [ ] `GATE-601` Define a versioned `GateEvidenceBundle` with checks, evidence refs, digests, findings, blockers, reviewer and waiver lineage.
- [ ] `GATE-602` Q1 verifies RQ/hypothesis -> design -> data -> measurement -> method -> outcome -> analysis mapping and claim-strength compatibility.
- [ ] `GATE-603` Q2 verifies every central claim -> EvidenceAssertion -> source/result -> locator -> limitation path.
- [ ] `GATE-604` Q3 loads a reporting profile by paper type, method, venue and applicable standard; missing required items block or require explicit waiver.
- [ ] `GATE-605` Q4 verifies manifest completeness, input/code/environment presence, result lineage, rerun state and declared limitations.
- [ ] `GATE-606` Recompute all evidence and artifact digests immediately before a PASS or submission freeze.
- [ ] `GATE-607` Reject a Gate bundle when a required verifier is unavailable, stale or based on a different project revision.
- [ ] `GATE-608` Make waivers scoped, expiring, reasoned and bound to a human role; a waiver never rewrites underlying evidence state.
- [ ] `GATE-609` Store Gate history so a later source correction or result change invalidates affected PASS states.
- [ ] `GATE-610` Add deterministic PRISMA conservation, inclusion/exclusion coverage, duplicate screening and retrieval-trace validators.
- [ ] `GATE-611` Add causal-claim/design fit, effect-direction, sample-overlap, missing-anchor, unsupported-page and citation-status adversarial validators.
- [ ] `GATE-612` Add paper-type profiles for systematic review, empirical/causal, qualitative, computational/methods and theory workflows.

### 14.3 Governed orchestration

- [ ] `ORC-601` Separate Proposer, Executor and Verifier responsibilities in handoff metadata and acceptance policy.
- [ ] `ORC-602` Prevent the same role from self-approving high-risk research changes unless an explicit, visible solo-mode policy permits only non-critical work.
- [ ] `ORC-603` Require human approval for research-question scope changes, locked-decision overrides, evidence deletion, inclusion-criteria changes, causal-strength upgrades, ethics claims and submission freeze.
- [ ] `ORC-604` Represent multi-Agent disagreement as factual, methodological, interpretive or scope disagreement with evidence for each position.
- [ ] `ORC-605` Resolve disagreement by evidence and method risk, never by simple majority vote.
- [ ] `ORC-606` Keep candidate creation, Gate review, artifact preview and artifact apply as distinct state transitions.
- [ ] `ORC-607` Bind every transition to run, task, role, generation, project revision, document digest and evidence bundle.
- [ ] `ORC-608` Propagate cancellation through Host handoff, ToolHost, replay runner, validators and owned operations.
- [ ] `ORC-609` Expose recoverable blocked state and next actions when Host, verifier, evidence or approval is missing.

### 14.4 Reference and adversarial projects

- [ ] `PILOT-601` Systematic-review fixture with executable search, screening, PRISMA and retraction cases.
- [ ] `PILOT-602` Causal/DiD fixture with parallel-trend failure, staggered-treatment and overclaim cases.
- [ ] `PILOT-603` Qualitative fixture with codebook, audit trail, reflexivity and contradictory theme cases.
- [ ] `PILOT-604` Computational/NLP fixture with data version, environment, seed, leakage and replay cases.
- [ ] `PILOT-605` Theory fixture with mechanism, boundary condition, citation support and unfalsifiable-claim cases.
- [ ] `PILOT-606` Long-running dissertation/revision fixture for cross-stage and cross-Host semantic continuity.
- [ ] `PILOT-607` Add false DOI, mismatched title, retracted source, preprint/version conflict, nonexistent page, duplicate sample and PDF prompt-injection cases.
- [ ] `PILOT-608` Store expert-judged expected findings and permissible uncertainty rather than one generated “gold answer”.

### Exit gate

- every Q1-Q4 PASS resolves to existing, digest-matching evidence;
- missing data, code, environment, command order or outputs block Q4;
- unsupported high-impact claims block Q2;
- at least one reference analysis replays in a clean declared environment and
  meets a predeclared tolerance;
- high-risk semantic changes cannot be self-approved;
- all adversarial blocker fixtures have zero false-pass results.

## 15. Milestone M6 — Post-2.0 Integrated Research Harness

Purpose: integrate the trust Kernel into the real Desktop/CLI/MCP/Host product,
close responsiveness and synchronization risks, and validate complete research
journeys.

Recommended planning size: four to six focused slices plus an observation period.

### 15.1 Revision-coherent Desktop and CLI

- [ ] `PLT-701` Add a project-change channel with revision, affected object classes and redacted reason.
- [ ] `PLT-702` Combine native change events with revision checks on window focus and reconnect; the revision remains final authority.
- [ ] `PLT-703` Invalidate or reload Capture, Evidence, Graph, Portfolio, Timeline, Gate and artifact views after an external change.
- [ ] `PLT-704` Show “changed outside this Desktop session” and the exact safe recovery action.
- [ ] `PLT-705` Invalidate every pending preview whose project, library, evidence or Gate base revision changed.
- [ ] `PLT-706` Add mixed-revision guards so a page never combines old Graph, new Evidence and stale Gate state.
- [ ] `PLT-707` Add App/CLI/MCP golden journeys for create, capture, consolidate, gate, replay, archive, migrate and export.

### 15.2 Jobs, cancellation and lock scopes

- [ ] `PLT-710` Split short queries/commits from long scan, hash, import/export, graph, portfolio, verification and replay work.
- [ ] `PLT-711` Introduce one bounded job protocol: start, inspect/poll, progress event, cancel, terminal receipt and recover/expire.
- [ ] `PLT-712` Move measured long blocking work outside process-global mutex critical sections.
- [ ] `PLT-713` Use project-scoped or domain-scoped queues where concurrency is safe; freeze and test lock ordering.
- [ ] `PLT-714` Revalidate revision, plan digest and approval at commit after background work completes.
- [ ] `PLT-715` Make cancellation idempotent and prove that cancelled work cannot publish a partial canonical result.
- [ ] `PLT-716` Replace one implicit pending slot with operation identities bound to project, base revision, expiry and state.
- [ ] `PLT-717` Use page/operation-scoped busy state; unrelated read-only work remains available.
- [ ] `PLT-718` Add timeout and status lookup for read/preview operations; never automatically retry apply without an operation receipt.

### 15.3 Snapshot and contract scalability

- [ ] `PLT-720` Cache revision-keyed project overview, health and semantic digest projections.
- [ ] `PLT-721` Use bootstrap snapshot plus revisioned deltas and paginated detail queries for large collections.
- [ ] `PLT-722` Fall back to a complete snapshot when a delta sequence is missing or incompatible.
- [ ] `PLT-723` Generate App API schemas and TypeScript/Zod from the accepted wire authority.
- [ ] `PLT-724` Publish versioned CLI JSON schema only for declared public output; internal debug output is not a compatibility promise.
- [ ] `PLT-725` Validate Full MCP, CLI and Desktop against shared golden fixtures and semantic invariants.
- [ ] `PLT-726` Fail CI on unclassified schema drift or incompatible fixture changes.

### 15.4 Scientific Health UX

- [ ] `UX-701` Separate Software Health from Scientific Health.
- [ ] `UX-702` Show claim-evidence coverage as counts, not one opaque quality score.
- [ ] `UX-703` Show unverified, conflicting, corrected, retracted, unavailable and stale sources separately.
- [ ] `UX-704` Show unsupported claims, claim-strength mismatch, unresolved contradictions and protocol deviations.
- [ ] `UX-705` Show reproducibility state, last replay, output comparison and declared limits.
- [ ] `UX-706` Show pending human decisions, waivers, source changes and submission-freeze validity.
- [ ] `UX-707` For every finding, show trigger, affected object, evidence, severity, next action and waiver/approval authority.
- [ ] `UX-708` Update Graph inspection to reveal Kernel object, source anchor, relation status, limitation and Gate impact.
- [ ] `UX-709` Preserve accessible keyboard, screen-reader, reduced-motion, contrast and narrow-layout behavior in packaged App tests.

### 15.5 Integrated pilots

- [ ] `PILOT-701` Run all six reference projects through App, CLI and Full MCP on the same revisions.
- [ ] `PILOT-702` Exercise qualified local External Hosts through integrated Kernel/Evidence/Gate research journeys, sharing source-bound tasks/candidates while retaining private conversations; build on CLI-411 collaboration acceptance.
- [ ] `PILOT-703` Test cross-Host capture, conflict, decision and evidence continuity over multiple weeks.
- [ ] `PILOT-704` Have domain researchers review claims, evidence paths, method findings and reproduction receipts blind to Host/model identity.
- [ ] `PILOT-705` Track correction rate, unsupported-claim escapes, time-to-understand and manual revision effort.

### Exit gate

- App, CLI and Full MCP return equivalent semantics for the same revision;
- an external CLI change becomes visible within the frozen SLO or the Desktop
  shows an explicit stale state—never silent old truth;
- all measured long tasks are cancellable, recoverable or terminate with a
  structured final failure;
- concurrency and fault injection produce zero unrecoverable canonical-data loss;
- contract drift is zero for declared public surfaces;
- reference projects complete independent human review with no open P0/P1.

### 15.6 Research Governance and Interoperability

Purpose: make the local-first product usable in restricted and institution-aware
research settings without pulling remote collaboration into the 2.0 critical path.

Recommended planning size: four to six focused slices.

#### 15.6.1 Research-data modes

- [ ] `SEC-801` Add portable data classification: `public`, `internal`, `confidential`, `restricted`, `regulated`.
- [ ] `SEC-802` Define Open Research, Restricted Research and Offline Research policy profiles.
- [ ] `SEC-803` Bind classification to allowed Hosts, model/network routes, tools, export, logs, backups and retention.
- [ ] `SEC-804` Require explicit de-identification or approval before classified data can cross a remote-model boundary.
- [ ] `SEC-805` Make Offline mode technically disable network/provider routes and prove it in target-native tests.
- [ ] `SEC-806` Add Restricted mode domain/provider allowlists and fail closed when policy cannot be proven.
- [ ] `SEC-807` Exclude restricted content from ordinary diagnostics, receipts, telemetry and crash bundles.
- [ ] `SEC-808` Add encrypted backup/restore, key-loss and secure-delete policy receipts appropriate to supported targets.

#### 15.6.2 Ethics and human authority

- [ ] `SEC-810` Define typed ethics/IRB identity, status, authority, effective date, expiry and document anchor.
- [ ] `SEC-811` Model consent scope, data-use agreement, permitted purpose, processing region and retention/deletion obligation.
- [ ] `SEC-812` Model de-identification method, residual risk, responsible person and approval evidence.
- [ ] `SEC-813` Prevent Qiongli or an Agent from declaring ethics approval without an explicit institution/human record.
- [ ] `SEC-814` Make expired, withdrawn or scope-incompatible approvals invalidate affected runs and submission freezes.
- [ ] `SEC-815` Add PI, Reviewer, Data Steward and Researcher approval roles locally without implying remote identity federation.
- [ ] `SEC-816` Separate actor identity, local role, capability, object scope, policy decision and human/institutional approval in the authorization model.
- [ ] `SEC-817` Bind every sensitive approval to the exact project revision, operation-plan digest, data classification, permitted destination, constraints and expiry.
- [ ] `SEC-818` Deny expired, revoked, scope-mismatched, revision-mismatched and digest-mismatched authorization; never silently downgrade the requested action.
- [ ] `SEC-819` Add a review surface showing what will change, why approval is required, what data crosses which boundary, rollback implications and the redacted receipt before confirm.
- [ ] `SEC-820` Add adversarial tests for role escalation, confused deputy, approval replay, stale approval, destination substitution and Agent/CI self-authorization.

#### 15.6.3 Submission freeze and audit export

- [ ] `GATE-801` Freeze project revision, Kernel schema, sources/status, Gate bundles, run receipts, artifacts and approvals for submission.
- [ ] `GATE-802` Invalidate the freeze when any bound source, result, decision, waiver or artifact changes.
- [ ] `GATE-803` Generate a human-readable readiness report and machine-verifiable freeze manifest.
- [ ] `GATE-804` Keep “ready for package assembly” distinct from journal acceptance, ethics approval or scientific correctness.
- [ ] `INT-801` Export a self-contained audit package with hashes, schema, migrations, limitations and verification instructions.

#### 15.6.4 External standards as adapters

- [ ] `INT-810` Map provenance to a PROV-compatible export without making external ontology the internal authority.
- [ ] `INT-811` Export a research-object package compatible with RO-Crate concepts and declared omissions.
- [ ] `INT-812` Map resource metadata to DataCite-compatible fields where known.
- [ ] `INT-813` Support CRediT contribution roles, ORCID and ROR identifiers as verified or unresolved identities.
- [ ] `INT-814` Preserve Zotero as reference-library authority while exporting/importing versioned evidence links.
- [ ] `INT-815` Produce a deterministic loss report whenever an external format cannot represent a Qiongli field.
- [ ] `INT-816` Add round-trip and independent-validator fixtures for every advertised adapter.

#### 15.6.5 Extension certification

- [ ] `GOV-801` Define a profile/validator extension contract with namespace, version, dependencies and security capabilities.
- [ ] `GOV-802` Require domain/method/reporting packs to ship positive, negative and near-miss fixtures.
- [ ] `GOV-803` Prevent an extension from weakening core evidence, Gate, safety or privacy rules.
- [ ] `GOV-804` Freeze broad domain-pack expansion until the certification harness is active.

### Exit gate

- Offline and Restricted modes are enforced, not merely labelled;
- no classified research material crosses an undeclared boundary in adversarial tests;
- ethics and submission claims require explicit human/institutional authority;
- audit exports can be verified without an installed Qiongli App;
- external adapters are deterministic and report information loss;
- extension packs cannot bypass core trust contracts.

## 16. Milestone M7 — Post-Stable 2.1+ horizon

These capabilities are valuable but must not block `v2.0.0`:

- [ ] `COL-1001` Signed multi-device events and project-level encryption.
- [ ] `COL-1002` RBAC with researcher, reviewer, PI, data-steward and administrator roles.
- [ ] `COL-1003` Revision-based merge and semantic conflict queue; never last-write-wins for research meaning.
- [ ] `COL-1004` Authenticated remote Capture relay with separate privacy, abuse, deletion and incident-recovery threat model.
- [ ] `COL-1005` Institution-managed identity, policy, keys, retention and audit integration.
- [ ] `COL-1006` Long-term source monitoring for corrections, retractions, version changes and broken links.
- [ ] `COL-1007` Public Plugin/Profile SDK with certification and compatibility tooling.
- [ ] `COL-1008` Additional Hosts, providers and subject packs only through the certified extension path.
- [ ] `COL-1009` Optional remote MCP/cloud execution as an independently secured product boundary.

## 17. Verification-tier matrix

| Evidence | Focused implementation | Frozen business Slice | Explicit Acceptance candidate |
|---|---:|---:|---:|
| Changed behavior and nearest negative cases | Required | Required | Required |
| Affected package and cross-contract checks | When needed to falsify change | Required | Required |
| Three-platform Rust source matrix | No | Required | Required |
| Portable frontend checks | Affected command only | Linux once | Required once |
| Lite runtime compatibility | Affected command only | Required | Required |
| Target-native product packages | No | No | Required |
| Packaged product / Lite candidate acceptance | No | No | Required |
| Live Hosts and representative migrated project | No | Named dogfood only | Required for claimed journeys |
| Migration, rollback, trust and publication evidence | Risk-triggered negative only | No | Required for candidate claims |

Security, authorization, schema compatibility and data-loss checks move left to
Focused whenever the change touches those boundaries. They are never deferred
merely to shorten a run.

## 18. Global metrics

### Scientific trust

- required-artifact missing false-pass rate: `0%`;
- blocker-fixture false-pass rate: `0%`;
- unknown or silently skipped required validators: `0`;
- PASS Gate with complete digest-valid evidence coverage: `100%`;
- fabricated/mismatched/retracted-source adversarial escape rate: `0`;
- reference-result lineage coverage: `100%`;
- reproducible reference runs meeting declared tolerance: `100%` of claimed runs;
- high-impact unsupported claims reaching submission freeze: `0`.

### Platform integrity

- App/CLI/MCP declared contract drift: `0`;
- unrecoverable canonical-data corruption in fault injection: `0`;
- mixed-revision UI acceptance: `0` tolerated cases;
- partial publication after cancellation: `0`;
- receipt leakage of credentials, absolute paths, Host content or restricted research data: `0`;
- deterministic schema, Kernel, Graph and Gate output for identical inputs: `100%`.

### Performance and usability

Absolute budgets are frozen from M1 measurements. Until then, use no invented
performance claim. After freezing:

- P50/P95 startup, snapshot, query, graph, replay and IPC payload stay within the
  accepted regression budget;
- external changes are reflected or marked stale inside the accepted visibility SLO;
- cancellation reaches a safe terminal state inside the accepted cancellation SLO;
- all supported routes pass keyboard, screen-reader, reduced-motion, contrast and
  narrow-layout acceptance;
- researcher time-to-locate evidence and time-to-understand a blocker trend downward
  across pilots.

## 19. Program governance rules

1. One phase may have one release plan; a design spec does not also track live status.
2. `accepted` requires a commit, CI run or acceptance receipt bound to exact inputs.
3. A later source change invalidates exact-head package and release receipts.
4. ADRs record decisions; roadmaps sequence work; plans define batches; ledgers store evidence.
5. Historical checkboxes are not imported as backlog without a current task ID and dependency.
6. Each task declares a primary owner, reviewer, write set, tests, migration and rollback.
7. No phase begins downstream implementation before its prerequisite schema/exit gate is accepted.
8. Parallel work is allowed only where the dependency graph permits it.
9. A blocked external receipt remains open; it is never inferred from local or another-target evidence.
10. Scope expansion requires a named trade-off: what leaves the current release or which gate moves.
11. Every release freezes claims and non-claims before candidate generation.
12. Every research-facing PASS is explainable through objects, evidence and reason codes.

### 19.1 Authorization vocabulary and planes

Authentication, authorization, approval and evidence are different concepts:

- authentication identifies an actor or automation principal;
- authorization permits a specific action on a specific scope under stated
  constraints;
- approval is a human or institutional decision required by policy;
- a receipt is evidence that the decision occurred; it is not a reusable bearer
  credential.

Qiongli maintains three related but independent authorization planes:

1. **Research plane:** canonical project mutations, evidence deletion, Gate waiver,
   submission freeze, ethics claims and classified-data movement.
2. **Repository plane:** local edit, stage, commit, branch push, PR review and merge.
3. **Publication plane:** tag creation, asset/package/update-channel publication,
   withdrawal and public announcement.

An authorization in one plane never grants authority in another. Product approval
does not authorize a Git push; repository merge does not authorize a public release;
and a public release does not certify scientific correctness, ethics approval or
journal acceptance.

### 19.2 Basic authorization principles

1. Default to least privilege and deny unknown, expired, revoked or mismatched scope.
2. Bind authorization to an action, object set, revision/digest, constraints and time
   window; broad conversational intent is not an authorization receipt.
3. Authorization is non-transitive:
   `inspect != edit != stage != commit != push != merge != tag != publish`.
4. On the research plane, `preview != apply`, `install != activate`, model advice is
   not human approval, and one Gate waiver does not waive later revisions or Gates.
5. Agents and CI may propose, execute already-authorized mechanical steps and produce
   evidence; they cannot approve their own output, expand scope or infer authority
   from a successful test.
6. A changed plan, source revision, artifact digest, destination, data classification
   or release asset invalidates the corresponding approval unless the receipt
   explicitly permits that change.
7. Use separation of duties proportionate to risk. A solo maintainer may hold several
   roles, but each decision records the role being exercised; automation never acts
   as the required independent human reviewer.
8. Credentials are managed by the OS, Git host or approved secret store. Tokens,
   private keys, raw credentials and recovery codes never enter commits, receipts,
   logs, roadmap files or research artifacts.

### 19.3 Minimum roles and authorization matrix

The role model is local-first and does not claim institution-wide identity federation.
One person may have multiple roles where policy permits.

| Role | Primary authority | Explicit limits |
|---|---|---|
| Requester / Task Owner | defines requested scope, claims, non-claims and acceptable side effects | cannot turn CI success into merge/release approval |
| Contributor / Agent Operator | edits and tests the authorized write set on a working branch | no implicit push, merge, release or research-ethics authority |
| Maintainer | accepts repository changes and manages protected-branch workflow | cannot self-certify restricted-data or institutional ethics decisions |
| CODEOWNER / Specialist Reviewer | reviews owned security, schema, migration, Gate or release boundaries | approval is limited to owned paths and exact reviewed revision |
| Researcher / Reviewer / PI | approves research scope, scholarly decisions, waivers and submission state as assigned | cannot manufacture institutional ethics authority |
| Data Steward / Ethics Authority | approves classified-data use, destination, consent/IRB compatibility and retention obligations | approval is bound to the recorded purpose and effective scope |
| Release Approver | authorizes exact tag, assets, channels, claims, rollback and announcement | merge or green CI alone is insufficient |
| Agent / CI Principal | runs scoped checks and emits reproducible evidence | cannot self-authorize, self-review or widen capabilities |

| Action | Default rule | Required authorization/evidence |
|---|---|---|
| Read-only inspection | allowed only inside the requester-provided project/repository scope | task scope; diagnostics remain redacted |
| Local edit and test | working branch and explicit write set | task owner scope plus preserved unrelated user changes |
| Stage and commit | explicit paths only; inspect staged diff | contributor/maintainer role and relevant green local checks |
| Push a feature/docs/fix branch | no direct protected-branch push | repository write permission, push intent, clean checkpoint and pre-push checklist |
| Open or update a PR | Draft first for incomplete evidence | exact head, scope/non-claims, tests, risks, migration and rollback notes |
| Merge to `2.x` | protected PR path only | required checks plus non-stale reviewer/CODEOWNER approval |
| Create tag or publish assets | separate from merge | named release approval bound to exact commit and asset digests |
| Apply canonical research mutation | preview before apply | authorized human decision bound to project revision and operation-plan digest |
| Delete evidence, migrate destructively or override a locked decision | deny by default | named owner, backup/rollback proof and specialist approval where policy requires |
| Export restricted/regulated data or call a remote Host | deny unless policy proves permission | Data Steward/ethics record, exact destination, purpose, classification and expiry |
| Waive a Gate | exception, never ordinary PASS | named human authority, reason, evidence, bounded scope, expiry and compensating controls |
| Announce a release/update | only after public verification | publication receipt, truthful claims/non-claims, upgrade/rollback and known-issue notice |

### 19.4 Authorization receipt contract

Every sensitive authorization produces a redacted, immutable receipt with at least:

```yaml
authorization_id: stable opaque identifier
action: exact permitted or denied action
scope: project, paths, objects, channels and destination
actor_role: role requesting or executing the action
authorizer_role: role making the decision
subject_or_object_id: affected project, PR, release or research object
project_or_source_revision: exact revision when applicable
plan_digest: preview or operation-plan digest when applicable
artifact_digests: exact release/research asset digests when applicable
data_classification: public, internal, confidential, restricted or regulated
decision: approved, denied, revoked or expired
constraints: bounded conditions and compensating controls
reason_code: machine-readable decision reason
issued_at: timestamp
expires_at: timestamp or explicit non-expiring policy basis
evidence_refs: redacted review, CI, Gate or institutional references
```

Receipts must not contain credentials, prompts/responses, conversations, raw restricted
research content or unnecessary absolute host paths. A receipt is checked against the
current revision and digest before use; replay against a different object, destination
or revision fails closed. Revocation and expiry remain append-only events so the audit
history is preserved.

### 19.5 Branch, commit and push workflow

While 2.0 is under development, `2.x` is the protected integration branch. Direct
pushes to `2.x`, release branches and tags are prohibited. Normal working branches use
one of the following forms:

```text
feat/<bounded-scope>
fix/<bounded-scope>
docs/<bounded-scope>
test/<bounded-scope>
release/<version>
hotfix/<bounded-scope>
```

The delivery sequence is:

1. Confirm task scope, authorized write set, target branch and whether push/PR work is
   included. Permission to edit locally does not imply permission to push.
2. Fetch and compare with the remote integration branch before branching. If the local
   branch is behind or divergent, reconcile that state as an explicit step; do not hide
   an unrelated pull, merge or rebase inside the task diff.
3. Create a bounded working branch from the accepted `origin/2.x` revision and record
   the base commit for high-risk or release work.
4. Implement one dependency-contiguous slice, preserve unrelated worktree changes and
   run focused tests before broader gates.
5. Stage only explicit paths, review the staged diff, check for whitespace/secrets and
   commit with the repository's Conventional Commit policy and task identifiers.
6. Complete the pre-push checklist, then push the working branch. The first push sets
   the upstream; later pushes target only that branch.
7. Open a Draft PR early when review or CI evidence is still accumulating. The PR owns
   scope, non-claims, tests, compatibility, migration, rollback, risk and evidence.
8. Every new push changes the reviewed head and invalidates stale exact-head CI,
   package, review and release receipts. Re-run the affected gates.
9. Merge only through the protected PR path after required checks and current-head
   approvals. Release receipts reference the resulting integration commit, not an
   earlier feature-branch commit.

Illustrative commands are shown for workflow clarity; this roadmap does **not** grant
permission to run them:

```bash
git status --short --branch
git fetch origin
git switch -c docs/research-harness-roadmap origin/2.x
git add <explicit-paths>
git diff --cached --check
git diff --cached
git commit -m "docs(roadmap): add authorization and delivery policy"
git push -u origin docs/research-harness-roadmap
gh pr create --draft --base 2.x --head docs/research-harness-roadmap
```

Never force-push `2.x`, release branches, tags or a head that owns accepted evidence.
A feature-branch rewrite is exceptional: it requires owner approval, occurs before or
with explicit reviewer notice, uses `--force-with-lease` rather than `--force`, and
invalidates every receipt for the replaced commits. Prefer an ordinary follow-up commit.

### 19.6 Pre-push and PR evidence checklist

Before any push, the operator or Agent records that:

- the current branch is the intended non-protected working branch and its base is known;
- the diff contains only the authorized write set and preserves unrelated user changes;
- staged and unstaged state have both been reviewed; no accidental generated output,
  credential, private path, prompt/response or restricted data is included;
- focused tests and all boundary-appropriate lint, schema, migration, security, docs and
  package checks are green at the commit being pushed;
- compatibility class, migration, rollback and data-loss behavior are stated wherever
  a public schema or persisted format changes;
- documentation, claims, non-claims, changelog and evidence are updated in proportion
  to the change;
- the commit message identifies the bounded change and no stale exact-head evidence is
  represented as current;
- an authorized upstream and PR target are explicit; success of this checklist does
  not itself authorize merge or release.

Each PR must state at minimum:

- problem and bounded outcome;
- in-scope paths and explicit non-goals;
- architecture/schema/security/research-boundary impact;
- tests and exact-head evidence links;
- migration, rollback and compatibility classification;
- known risks, residual limitations and required follow-ups;
- required CODEOWNER, specialist, research or release reviewers.

Changes to authorization policy, ToolHost capabilities, secret handling, persisted
schema, migrations, executable Gates, release automation or restricted-data routing
require the corresponding specialist reviewer. CI and generated review summaries are
evidence, not reviewer approval.

### 19.7 Merge, release publication and update push

For the standalone CLI Alpha GitHub download lane, ADR 0219 supersedes the
App/Community Alpha signing and promotion prerequisites below. Qualify a clean
local `2.x` source, publish its immutable tag and checked CLI assets, and verify
public downloads. Existing signed managed-product/update contracts remain intact;
registry publication and program acceptance are separate claims.

Merge authorization and publication authorization are separate. After merge, release
qualification starts again from the exact integration commit. The release sequence is:

1. freeze version, claims, non-claims, source commit and publication channels;
2. run source gates and target-native builds from the frozen commit;
3. generate immutable packages, checksums, SBOM, provenance, signatures and receipts;
4. obtain a named release decision bound to those exact digests;
5. create the immutable tag and publish signed assets/update metadata to the declared
   channels using protected publication credentials/environment;
6. independently download and verify every advertised target/channel;
7. only then push the public announcement and update notice.

The announcement includes version, supported targets, truthful capability claims and
non-claims, upgrade steps, rollback/replacement path, known issues and verification
links. It must not imply scientific correctness, ethics approval or journal acceptance.

Tags and published assets are immutable. A failed publication is held, withdrawn,
yanked where the channel supports it, or superseded by a new version; assets are never
silently replaced under an existing version. Emergency hotfixes use `hotfix/<scope>`,
retain the narrowest possible diff, repeat applicable review and exact-head release
gates, and publish a new version plus correction notice.

### 19.8 Revocation, emergency and audit behavior

- A denied request records the reason and safe next action without leaking policy or
  classified content.
- Expired or revoked authority immediately blocks future use; in-flight work reaches a
  safe cancelled/blocked state and cannot publish partial canonical state.
- Credential compromise revokes the credential separately from authorization receipts,
  rotates affected secrets and audits actions made during the exposure window.
- Emergency bypass, if repository policy permits one at all, requires a named human
  decision, minimum scope, expiry, full audit trail and immediate follow-up review. It
  never authorizes tag/asset rewriting or concealment of failed checks.
- Authorization decisions, push/PR heads, merge commits, publication channels and
  withdrawal/correction events are exportable as redacted audit evidence.

## 20. Risk register

| Risk | Early signal | Mitigation | Release impact |
|---|---|---|---|
| Roadmap status drift | Multiple files claim different current release/stage | machine-readable ledger and generated index | blocks M1 exit |
| Kernel becomes hidden second authority | edits differ between typed record and portable artifact | field authority registry, rebuild and round-trip tests | blocks post-2.0 M4 exit |
| DOI resolution mistaken for support | verified identifier but irrelevant evidence | separate identity, locator, relevance and support states | blocks Q2 PASS |
| LLM reviewer produces false green | advisory output changes Gate without machine evidence | layered Gate policy and human waiver | blocks post-2.0 M5 exit |
| Desktop deadlock/regression | growing P95 or lock-order failures | fix measured replacement blockers; broader job work stays M6 | blocks 2.0 only when reproduced in the replacement path |
| Snapshot scaling collapses | supported replacement project exceeds budget | freeze a 2.0 limit; broader delta/pagination stays M6 | blocks claimed 2.0 limit |
| Kernel migration loses nuance | limitations/decision rationale disappears | corpus round-trip and diff receipts | blocks post-2.0 M4 exit |
| Restricted data leaks through Host | policy mismatch or diagnostic exposure | exclude unsupported claims; institutional modes stay M6 | blocks any affected 2.0 claim |
| Graph presented as truth | inferred edge appears reviewed | Graph v1 source-bound semantic acceptance | blocks M2 exit |
| Domain expansion hides weak core | more packs but unchanged blocker accuracy | expansion freeze and certification | defer pack release |
| Alpha release loops indefinitely | non-blocker features enter candidate | Alpha 3 release-only freeze | move work to Alpha 4 |
| Institutional scope overwhelms 2.0 | relay/RBAC work enters critical path | defer collaboration to 2.1 | no 2.0 claim |

## 21. Historical 90-day sequence after Alpha 3

This earlier calendar sketch is superseded by the September 6 execution horizon;
it supplies neither current priorities nor promised dates.

The sequence is dependency-based; “day” ranges are planning windows rather than
calendar commitments.

### Days 1-15: freeze replacement truth

- keep 1.19 feature-frozen under the existing critical-fix-only policy;
- reproduce each CLI, Plugin/Skills, Lite/Full MCP, Zotero, App and Graph v1 row;
- record current evidence and blockers without turning code presence into parity;
- use Focused checks during investigation and one Slice when the matrix is frozen.

### Days 16-35: close the shared product vertical

- prove native CLI lifecycle, Host-visible Plugin/Skills, Lite/Full MCP and Zotero
  on current supported clients;
- keep canonical content single-source and generated payloads disposable;
- turn each reproduced gap into one bounded task; do not hide it in App work.

### Days 36-60: App stability and Graph v1 dogfood

- stabilize App setup, status, recovery and the critical workflow on native owners;
- migrate one representative 1.19 project and accept Graph v1 semantics, query,
  visualization, rebuild and empty/sparse diagnostics;
- run one Slice per completed business vertical, not release acceptance.

### Days 61-90: freeze the 2.0 candidate or stay on replacement work

- enter RC only if every replacement row is green and no advertised P0/P1 remains;
- run the explicit Acceptance workflow for exact packages, current Hosts,
  migration/rollback, trust and manual claims;
- otherwise remain in M2 and close replacement gaps; do not start Kernel or Graph v2
  to create the appearance of progress.

## 22. Mapping from existing plans

| Existing authority | New treatment |
|---|---|
| 2026-07-13 accelerated Rust migration roadmap | Frozen migration and acceptance history; post-Alpha-3 sequence superseded here |
| 2026-07-10 Rust-native platform roadmap | Architecture/task catalog reference; direct-provider and old Beta gates superseded by accepted ADRs |
| 2026-08-01 Alpha 3 completion plan | Remains M0 execution authority until A9 closure |
| Alpha 3 acceptance ledger | Remains M0 evidence authority |
| R5C continuity plans | Accepted foundation plus remaining exact-package/live Host receipts feed M0 and Beta E2E |
| R5D Zotero plan | Remaining packaged/manual replacement acceptance feeds M2/M3; evidence identity evolution moves to M4 |
| R5E Graph visualization plan | UI foundation is implemented; representative migrated Graph v1 acceptance feeds M2; Graph v2 belongs to M4 |
| R5F control-plane plan | Local convergence foundation is implemented; exact-package qualification feeds M0 |
| R5G project-centered workspace plan | Local product foundation is implemented; replacement package acceptance feeds M3 and broader Scientific Health work moves to M6 |
| shadcn-svelte migration roadmap | Completed design-system history; future scientific UX belongs to M6 |
| adaptive subject and domain-pack roadmaps | Preserve accepted assets; new expansion waits until after 2.0 and M6 certification |
| September 4–5 App/ACP and embedded-Agent plans | Completed source retained; unfinished App stages deferred under ADR 0218 |
| September 5 CLI-first local proposal | Mapped to CLI-401—CLI-412 here; current bounded execution lives in the September 6 closeout/extraction plan |

## 23. Definition of 2.0 replacement done

The 2.0 replacement phase is complete when:

- every replacement-matrix row is green for one exact candidate;
- the packaged macOS, Windows and Linux candidate passes its declared critical
  CLI, Plugin/Skills, MCP, Zotero and Graph v1 journeys; any still-advertised App
  capabilities retain their separate maintenance evidence;
- one representative 1.19 project migrates, rebuilds, remains usable and rolls
  back without silent loss;
- current supported Hosts, trust artifacts, accessibility and public claims have
  exact evidence and no advertised P0/P1 remains;
- `v2.0.0` passes the Stable exit gate and the existing 90-day 1.x maintenance
  countdown begins;
- `REL-906` retires active legacy maintenance only after that window and its
  recovery gate, while the immutable 1.19 oracle remains available.

The earlier standalone CLI baseline release is governed by `CLI-410`; it does
not claim completion of this full replacement/cutover gate or GUI retirement.

M4-M7 then continue as a separate post-2.0 program. Typed research objects,
Evidence/Reproducibility v2, executable research Gates, institutional modes and
collaboration may advance without reopening the accepted 2.0 replacement claim
unless they change its public contracts or package inputs.
