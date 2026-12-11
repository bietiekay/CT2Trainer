# Source review — 2026-12-11

## Baseline and scope

The team reviewed the clean `main` checkout at `f165815` against
`STATUS.md`, `plans/TRACKING.md`, the native progress ledger, the Master UI
flow, build/release code and the 0.52.5 build artifacts. The last shipped
source is `1595bae`; build `native-20261127T153032Z-826c36d0` passed
5,271 tests with 36 expected skips and `ce_inputs: []`. The committed ZIP
hashes and build metadata match the release documentation. The four
follow-up implementation packages are committed and pushed on
`codex/post-0525-quality` through `5d99aba`; no ZIP was cut and no
new original-table or game-effect measurement was recorded.

The review covered the principal code boundaries: table/plan admission,
memory scan and Great Circle forensics, Master indexing/persistence/UI,
generated-trainer publication, optional code signing and the build gate.
It also reconciled the release, corpus and AP-11 claims across the active
documents. The full source suite and focused regression tests are the
machine check; original-game behavior, a trusted signed build, Smart App
Control launch and Deck/Proton execution require field evidence.

## Confirmed defects corrected in source

| Severity | Finding and correction | Regression evidence |
| --- | --- | --- |
| High | `native/bundle.py`: a signed generated trainer's `.build.json` used the pre-signature byte buffer for `exe_sha256` and `exe_bytes`. The report now describes the published EXE. | A signer seam appends a certificate tail; the report is compared to the final file (`test_native_bundle.py`). |
| Medium | `native/code_signing.py`: the PE Certificate Table directory address was sometimes mapped as an RVA. The PE specification defines it as a file offset. The parser and fixtures now use the file offset, including when it overlaps a section's virtual range. | `test_native_code_signing.py` includes an overlapping-range case. |
| Medium | `pyproject.toml` declared 0.9.0-rc2 while `VERSION` and the runtime declared 0.52.5. The metadata is corrected and `native_build.verify_version_sync` checks all three. | `test_native_version_display.py` exercises matching and mismatched metadata. |
| Medium | An invalid existing `master-settings.json` silently fell back to defaults and could be overwritten at startup. The Master now preserves the refused file, blocks writes to it for that session and shows the reason; valid saves use a synced temporary file and atomic replace. | Corrupt-state, UI-status and failed-replace tests in `test_native_master_state.py` and `test_native_master_ui.py`. |
| Low | Same relative table names in different roots shared one live-status dictionary key, so one row could display the other's `changed`/`ok` state. Rows now key status by the full table identity. | Two-root same-name status test in `test_native_master_ui_mt26.py`. |

## Implemented follow-ups and open gates

1. **Great Circle cause remains unconfirmed.** The 0.52.5 scan-abort fix
   has source and replay evidence, but no WER dump or controlled field A/B
   result yet. See GC-1 in the [next roadmap](../plans/next-implementation-roadmap.md).
2. **Authenticode execution is unverified in the field.** WIN-1 now runs
   SignTool verification against the final signed file and refuses a
   failure or warning. The optional Windows certificate-store path avoids
   a PFX password in child-process arguments; the legacy PFX path still
   passes that password to SignTool. A real trusted signing identity,
   observed verifier output and clean Smart App Control launch are the
   WIN-2 gate. The 0.52.5 release binaries are unsigned.
3. **Persistence and publication have source-level fault coverage.** REL-1
   stages the remaining Master sidecars and index with atomic replacement
   and preserves refused documents. Generated EXE/report publication rolls
   the EXE back when report publication raises. A process or machine crash
   between the two renames remains a possible partial pair; a release
   needs an artifact audit and the normal build gate.
4. **Waiting-view layout has a source-level MT-35 improvement.** The
   compact header exposes secondary actions through a More menu, the
   status controls can wrap and the 11-column table has horizontal
   navigation. Measured 100/150/200% DPI runs and MT-36/37 blocking,
   focus and touch work remain open.
5. **The 100% reference-table outcome is open.** The latest local static
   run `blocked-catalog-post-0525` (`1e6dc8c`, 2026-12-11) says 151/151
   paths load, 117,616/117,809 plan entries supported and 193 blocked;
   the 42/42 matrix is synthetic, and AP-11 observed effects remain
   0/6,143. Clean Windows and real Deck acceptance are separate gates.

## Verification

The full source suite in the documented Windows environment
(`PYTHONPATH=src;tests`, `CT2TRAINER_NASM` set to the pinned local NASM)
completed on 2026-12-11: **5,278 tests, OK, 36 expected skips** (local
run log `.tools/review-full-suite.log`; no build cut). The focused
six-module run after the fixes passed **223/223 tests** on
2026-12-11 (`test_native_code_signing`, `test_native_bundle`,
`test_native_master_state`, `test_native_master_ui`,
`test_native_master_ui_mt26`, `test_native_version_display`). The
`git diff --check` whitespace check passed. After the four implementation
packages and review fixes were integrated, the full source suite on
`77bc00f` (run `review-full-suite-final`, 2026-12-11) ran **5,305 tests,
OK, 36 expected skips** with the same documented environment. The local
log is `.tools/review-full-suite-final.log`; no in-build or field gate was
run in this review.

Primary Windows references: [PE certificate directory](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format),
[SignTool verification](https://learn.microsoft.com/en-us/windows/win32/seccrypto/using-signtool-to-verify-a-file-signature),
[Smart App Control signing](https://learn.microsoft.com/en-us/windows/apps/develop/smart-app-control/code-signing-for-smart-app-control),
and [Smart App Control FAQ](https://support.microsoft.com/en-us/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions).
