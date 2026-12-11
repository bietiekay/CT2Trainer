# Next implementation roadmap (reviewed 2026-12-11)

This is the active implementation queue after the 0.52.5 release. The
release build `native-20261127T153032Z-826c36d0` came from `main` at
`1595bae`; the review began at `f165815` (documentation-only commits since
the release). The frozen local corpus is 151 paths / 143 hashes, with
117,616 supported and 193 blocked of 117,809 plan entries in source run
`blocked-catalog-post-0525` (`1e6dc8c`, 2026-12-11, zero aggregate delta
vs `blocked-catalog-0523-great-circle`). The synthetic matrix is
42/42; observed AP-11 game effects remain 0/6,143. No review fix or
documentation edit changes these measurements. Re-measure after a code
change that touches table parsing, compilation or plan admission.

## Sequence and exit gates

WIN-1, REL-1, RES-1 and MT-35 have source implementations on
`codex/post-0525-quality` as of 2026-12-11. Their deterministic tests do
not replace the signed-build, original-game, clean-Windows or measured-DPI
gates. Integrated source run `review-full-suite-final` on `77bc00f`
(2026-12-11) ran 5,305 tests, OK with 36 expected skips. The release
remains 0.52.5.

| Priority / package | Prerequisite and implementation | Exit evidence |
| --- | --- | --- |
| P0 / GC-1: Great Circle incident | Obtain the Windows Error Reporting dumps from the 2026-11-24 crashes. Run the pinned 0.31 and 0.52.5 builds against the same game and table bytes, then a Resonance control; record active record IDs, elapsed time, `rearm-scan-start` / `scan-transient-abort` / `rearm-attempt` timeline and target exit. Do not assign a crash cause from a read-only replay alone. | Dump analysis and per-run build SHA, game build, table SHA, run ID and outcome; a reproduced mechanism or an explicitly unresolved finding. A subsequent fix needs an owned-target regression and a repeat field run before release. |
| P1 / WIN-1: signing correctness | Implemented in source: the final EXE hash and size feed the report; PE certificate directory uses its file offset; SignTool `verify /pa /all /tw /v` runs after signing and fails closed on failure or warning. The optional certificate-store thumbprint route avoids a PFX password in child-process arguments. | Deterministic parser and bundle tests are source evidence. A real trusted signed converter, Master and generated trainer, a tamper refusal and certificate provenance remain release evidence. |
| P1 / WIN-2: execution acceptance | With a real trusted signing identity, install no CE/Python on a clean Windows 11 machine and exercise the converter, Master and generated trainer. Separately test the configured Smart App Control state and the actual launch decision; an unsigned build stays marked unverified. | Exact ZIP/EXE SHA, Windows version, SAC state, signature verification output and launch results for all three binaries. Do not infer SAC acceptance from a certificate-table structure check. |
| P1 / REL-1: state and release integrity | Implemented in source: atomic, refusal-preserving writes cover Master settings, remaining sidecars and index; package metadata matches the runtime version. Trainer EXE and report are staged before publication, and a detected report-publish failure rolls back the EXE, including forced replacement. This is exception-safe, not a two-file power-loss transaction. | Corrupt-state/restart, interrupted-write and publish-failure tests; source/frozen version probes and a release artifact audit remain the cut gate. |
| P2 / RES-1: scan and recovery resilience | Implemented in source: module-scan cursor progress and deadline checks are bounded; fault tests cover the 122 MiB final chunk, transient read abort, no writes, close/re-attach and saved-wish replay. | The owned-target run must measure responsiveness, timing, named diagnostics and recovery. Add progress/cancel UI only for a measured blocking operation. |
| P2 / UX-1: Master and standalone usability | MT-35 is implemented in source: compact waiting-view header, wrapping status controls and horizontal access to all table columns. Next measure 100%, 150% and 200% DPI, a long table, keyboard-only navigation, touch and screen-reader focus. MT-36 progress/cancel and MT-37 focus/touch fixes follow recorded task runs. | Before/after screenshots or recordings, task results and UI regression tests at minimum window width and high DPI; no change to the MT-9 load gate or engine attach behavior. |
| P3 / RT-6, AP-11 and Deck | Continue original-table validation by pinned game build and exact table hash; record activation, value/freeze, disable/undo and re-attach as applicable. Run clean Windows and Deck/Proton/touch protocols separately; do not treat the documented Deck route as an attach backend. | Per-action observation and denominator, run IDs and reproducible artifacts. `runtime_unverified` remains until the relevant acceptance gates pass. |

## Release discipline

No version bump or release is implied by this roadmap or the 2026-12-11
source review. Before the next cut, run the full suite and the offline
build, verify source/frozen parity and `ce_inputs: []`, record archive
hashes, and update `STATUS.md`, `plans/TRACKING.md` and
`documentation/native-progress.md` together. The Great Circle field gate,
Windows signature/launch gate and Deck gate have distinct outcomes; a
passing synthetic or static catalog result cannot close them.

Microsoft references for WIN-1/WIN-2: [Smart App Control signing](https://learn.microsoft.com/en-us/windows/apps/develop/smart-app-control/code-signing-for-smart-app-control),
[SignTool verification](https://learn.microsoft.com/en-us/windows/win32/seccrypto/using-signtool-to-verify-a-file-signature),
[PE certificate directory](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format), and
[Smart App Control FAQ](https://support.microsoft.com/en-us/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions).
