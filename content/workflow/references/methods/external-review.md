# External CLI review transport

### External CLI transports, when available

Use an existing configured CLI only for an authorized bounded assignment. Choose
`codex`, `claude`, `deepseek` (official DeepSeek Harness `dsh`) or `antigravity`
(`agy`) from the user's request and visible executable capabilities. Preserve the
Host's saved authentication, model and reasoning effort; do not install a runtime,
request credentials, add model overrides or silently switch to another Host.
If the CLI or execution tool is unavailable, use the portable fallback and report
that nothing was dispatched. DeepSeek uses its configured `headless` profile;
verify that profile supports `--json` before dispatch, without replacing settings.
The observed npm `@deepseek-ai/dsh@0.1.5-rc.3` lacks that flag; use a configured
build with the documented machine-readable headless protocol or report the lane
unavailable. Never manufacture a session identity from plain text.

1. Prepare JSON with exactly `scope` and `sourceText`, containing only the
   approved source snapshot, IDs, citekeys, anchors and evidence limits. Run
   `qiongli agent <host> prepare --handoff <canonical-handoff.json> --packet <packet.json> --json`.
   It returns `argv`, bounded `stdin`, optional per-process `env` overrides,
   `handoffSha256` and `packetSha256`. Existing Codex usage remains
   `qiongli agent codex prepare`; all four adapters share this contract.
2. Start that argv through the actual Host execution tool in an approved isolated
   working directory. Feed stdin unchanged and merge only the returned `env`
   overrides into this child process's environment; do not save them globally.
   Keep exact stdout JSON/JSONL plus observed process identity, status and exit.
   The Host owns deadlines, waiting, cancellation and cleanup. A prepared command
   alone is not dispatch. Concurrent assignments require separate logs and packets.
3. After observing completion with exit code 0, run
   `qiongli agent <host> collect --handoff <canonical-handoff.json> --packet <packet.json> --events <stdout-file> --status completed --exit-code 0 --json`.
   Keep the original handoff/packet. Collection checks the transport's terminal
   success, actual session identity and final JSON reply acknowledging both
   digests with `resultText`. It emits the existing `HostDelegationResultV1`:
   `adapter: external-agent`, the transport's `dispatchTool` and `executionId`.
   Exact final message bytes, including the digest wrapper, remain in the result.
   Keep the supervising Host's process identity in the trace as well.
4. Recheck current source/candidate bindings and reconcile the findings before
   optional submission. Only the coordinator's authenticated MCP reads establish
   project evidence; external output cannot advance the checkpoint or approve apply.

Use the exact prepared command. Check the adapter's permissions before dispatch.
Codex needs its read-only sandbox and ephemeral session. Claude needs built-in
tools, MCP and session persistence disabled. DeepSeek requires per-process
`DSH_PERMISSION_MODE=read-only`. Antigravity uses one user message in plan mode
with slash-command expansion disabled.

These restrictions do not guarantee isolation from configured hooks,
MCP tools or Host policy. Do not infer permission from configuration or transport
availability. Keep all external proposals read-only; project writes remain in the
existing reviewed preview/approval flow.

On timeout, cancellation, nonzero exit or transport loss, retain the log and gap.
Collection accepts observed `completed` plus exit 0 only; never relabel cancelled,
failed or timed-out execution because a late reply exists. Inspect and reap the
original process before a fresh authorized run with current bindings. No automatic
retry or persistent resume is implemented; do not use `--last` or continue-latest.
