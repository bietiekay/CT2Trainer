# Code and project review — 2026-12-23

## Scope and baseline

The review started from a clean `main` checkout at `a91b088`. The last
published release remains 0.52.5, build `native-20261127T153032Z-826c36d0`
from `1595bae` (2026-11-27). The 2026-12-11 binary candidate
`native-20261211T131256Z-8fd79efe` from `db1598a` is still **unreleased**;
it does not replace the published release or any original-game observation.

The review covered the post-0.52.5 quality packages (WIN-1, REL-1, RES-1
and MT-35), their review corrections, and the principal state, signing,
publication, scan, build and documentation boundaries. It also checked the
current project status, roadmap and development notes. This review itself
made no code change, cut no release and performed no new catalog or AP-11
measurement.

## Verification performed

| Check | Result | Evidence |
| --- | --- | --- |
| Full native suite on `a91b088` | **Ran 5,305 tests in 683.818 s; `OK (skipped=36)`** | Local log `C:\Users\xboxl\AppData\Local\Temp\opencode\review-full-suite-20261223-long.log`. The PowerShell wrapper returned 1 after native stderr was captured as a PowerShell error record; the unittest summary itself is green. An earlier 600 s attempt timed out and is not used as evidence. |
| Focused review modules | **408 tests, OK, 70.252 s** | Local log `C:\Users\xboxl\AppData\Local\Temp\opencode\review-focused-20261223.log`; covered signing, bundle, Master state/UI, MT-26/35, version display, scan forensics/abort, settings and analysis/notes stores. |
| Syntax and whitespace | `compileall` and `git diff --check` passed | Current working tree before the documentation edits. |
| Version metadata | `VERSION`, `src/ct2trainer/__init__.py` and `pyproject.toml` all report **0.52.5** | `native_build.verify_version_sync()` returned `0.52.5`. |
| Candidate artifacts | Both ZIP hashes and sizes match `build.json` | Source `f29ebe883b7d80b2c0f3b40b1b3ee50bb5e5f8813fc408104f18834e6fb197a7` (14,841,533 bytes); portable `daa9ee1bdc262a0038ece312c3a9a560c43a36f308f0f6f8f766ee1df8ef8c9c` (53,131,330 bytes). |
| Tracked clean-room path scan | No tracked path matching the reviewed CE/reference-source names; 43 tracked `.ct` files and 0 tracked `.exe`/`.dll` files | Name-only scan, not a substitute for the release payload audit or the existing `ce_inputs: []` build evidence. |

The full-suite result is source evidence only. It does not prove trusted
Authenticode execution, Smart App Control acceptance, original-game effects,
clean Windows acceptance or Steam Deck/Proton/touch acceptance.

## Findings

| ID | Severity | Finding | Required follow-up |
| --- | --- | --- | --- |
| R-01 | **High** | Non-finite JSON values escape the named refusal contract in the Master state loaders. `json.loads` accepts `NaN`/`Infinity`; the subsequent `json.dumps(..., allow_nan=False)` raises a raw `ValueError`. This was reproduced in all seven probed parser entry points across `master_state.py`, `table_index.py`, `table_analysis.py`, `table_notes.py`, `table_attach.py` and `table_autoload.py`. A `NaN` in `master-settings.json` also makes `MasterApp(...)` fail with raw `ValueError`, rather than `MasterStateRefusal`. | Use a shared strict JSON boundary that rejects non-finite constants and wraps parsing/canonicalization failures in the module's named refusal. Add NaN, both infinities, deep-nesting and unreadable-file regressions before the next build. |
| R-02 | **High** | `save_master_state` atomically replaces files but does not validate the existing document. A direct probe showed that a corrupted existing `master-settings.json` is overwritten. The startup `strict=True` check does not protect against a file changed after startup or another writer. | Persist through `atomic_write_bytes(..., validate_existing=master_state_from_bytes)` or an equivalent strict existing-document check. Add a save-time corrupted-file test and a change-after-load test; preserve the old bytes and named refusal. |
| R-03 | **Medium** | Strict JSON/error handling is inconsistent across state documents. Duplicate keys are accepted with last-key-wins behavior (reproduced), and several loaders do not convert `OSError` or `RecursionError` into their named refusal. `settings_model.py` already demonstrates the stricter duplicate/non-finite pattern. | Centralize duplicate-key rejection, bounded nesting and I/O error translation. Keep the documented absent-versus-refused policy explicit for each store; add adversarial tests rather than relying only on valid round trips. |
| R-04 | **Medium** | MT-35 does not cover a long recent-table label. `master_ui.py` renders `Recent: <full table key>` without a width bound or truncation, and the status rows are fixed frames rather than a general wrapping layout. A local Tk probe at 1400 px width, scaling 1.0 and a 500-character recent key produced a 1241 px button overlapping the Auto-rescan control and crowding the Retry control. The MT-35 tests contain no recent-table case. | Bound/ellipsize the recent label or move it into More; make status controls genuinely wrap or collapse at measured widths. Add long-recent, narrow-window and 100/150/200% DPI regression tests before calling the responsive layout complete. |
| R-05 | **Medium** | The generated build documentation is stale relative to the implementation and current Microsoft guidance. `tools/native_build.py` still describes SAC's off switch as universally one-way and documents only the PFX route, although the code supports `CT2TRAINER_SIGN_CERT_SHA1`. Microsoft's current FAQ says some updated devices can re-enable SAC without a clean installation. The standalone `build.md` and `usage.md` already describe the newer behavior. | Update the generator's source/portable README strings and add a test for the new thumbprint environment variable in the test-environment strip. A `native_build.py` change is a source change and requires a fresh offline build before any release cut. |
| R-06 | **Low / documentation** | `documentation/native-verification.md` still said in one gate paragraph that the catalog has `2,698 of 117,624` blocked entries, contradicting the current `193 / 117,809` baseline. Several older analysis documents also use the word “current” around historical counts. | Corrected or explicitly dated in this documentation pass. This is a documentation correction only; it does not change the catalog or justify a remeasure by itself. |

### Additional review notes

- The post-signing report hash and the EXE/report rollback paths have direct
  regression coverage and passed the focused suite. This does not make the
  two-file publication a power-loss transaction; the existing REL-1 limitation
  remains documented.
- The PE certificate-directory file-offset interpretation is consistent with
  the PE specification. Microsoft documents SignTool verification exit code 2
  for warnings, and the implementation refuses nonzero results, including
  warnings. Actual certificate provenance and SAC launch remain field gates.
- `memory.py` now checks module-scan progress and deadlines and tests cover
  transient abort behavior. These are bounded source tests, not a Great
  Circle crash-cause proof.
- `verify_executable` is a public helper without its own platform guard; the
  normal signing path is guarded by `sign_executable`. A direct-call platform
  guard would make the named-refusal API uniform (low-priority hardening).

## Measurement and acceptance boundaries

The latest recorded static catalog remains `blocked-catalog-post-0525` on
`1e6dc8c` (2026-12-11): **151/151 paths, 143 distinct hashes, 117,616
supported and 193 blocked of 117,809 plan entries**, with zero aggregate
delta against `blocked-catalog-0523-great-circle`. The synthetic feature
matrix remains **42/42**, and AP-11 observed effects remain **0/6,143**.
No new measurement was made by this review.

The following gates remain open and separate:

1. **GC-1:** Great Circle WER dumps and the pinned 0.31-vs-0.52.5 A/B run.
2. **WIN-2:** a real trusted signed converter, Master and generated trainer,
   plus clean-Windows and actual SAC launch results.
3. **REL-1:** release artifact audit and the documented partial-publication
   limitation; atomic writes are not a two-file power-loss transaction.
4. **RES-1:** owned-target timing, diagnostics and recovery measurements.
5. **UX-1/UX-2:** measured DPI, keyboard, touch/focus behavior, including the
   new long-recent-table layout case.
6. **RT-6/AP-11/Deck:** original-table observations and the separate
   Windows/Deck acceptance protocols. `runtime_unverified` remains set.

## Prioritized next steps

1. **STATE-1 (new P0):** fix R-01 through R-03 with dedicated adversarial
   tests and a save-time refusal-preservation test. This is the first code
   task because corrupted local state can otherwise abort Master startup or
   be overwritten.
2. **UX-2 and signing documentation:** fix R-04 and R-05, including the
   missing `CT2TRAINER_SIGN_CERT_SHA1` environment-strip test. Keep the
   generated README text and `build.md`/`usage.md` consistent.
3. Continue **GC-1**, **WIN-2**, **REL-1**, **RES-1**, **RT-6/AP-11** and
   **Deck** evidence independently; passing synthetic or static checks cannot
   close them.
4. After any code fix, run focused tests and the full suite, then cut a fresh
   offline build only through `scripts/Build-Native.ps1`. Update `STATUS.md`,
   `plans/TRACKING.md` and `documentation/native-progress.md` together. A
   catalog remeasure is required only if table parsing, compilation or plan
   admission changes; this documentation review did not make that change.

## Documentation updated in this pass

The review report is accompanied by updates to `STATUS.md`, `README.md`,
`AGENTS.md`, `plans/TRACKING.md`, `plans/next-implementation-roadmap.md`,
`plans/reference-table-100-roadmap.md`, `plans/README.md`,
`documentation/native-progress.md`, `documentation/native-verification.md`,
`documentation/README.md`, `documentation/reference-gap-assessment.md`,
`documentation/ce-vs-ct2trainer-analysis.md`, `documentation/rt5-api-inventory.md`
and the related current-status/baseline stamps in the native runtime, denominator,
AP-11, derivation, `usage.md`, `build.md` and Deck documents. Historical dated evidence is
retained as history; current claims point to the 2026-12-23 review and the
active next-step roadmap.

## Process note

The standing subagent load gate returned `NO token_usage gauge in metrics ->
defer` (exit 1). No new subagent lane was launched. The review and the
root-owned documentation updates were therefore performed directly; this is
a process limitation, not evidence about code quality.
