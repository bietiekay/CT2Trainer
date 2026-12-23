# CT2Trainer: Native progress ledger

**Central tracking:** all open gaps, goals, work packages, corpus cases and
the measurement snapshot are tracked in one place:
[`plans/TRACKING.md`](../plans/TRACKING.md). This ledger keeps the
confirmed-state detail (builds, suites, acceptance records); when in doubt
about current status, check the tracker first.

## 2026-12-23 code and project review (documentation-only follow-up)

The clean `main` checkout at `a91b088` was reviewed against the current
code, tests, build candidate and documentation. The full native suite
completed **5,305 tests, OK / 36 expected skips** in 683.818 s (local log
`review-full-suite-20261223-long.log`); the focused review modules completed
**408 tests, OK**. The review opened **STATE-1**: non-finite JSON can escape
named refusals in Master state loaders, `save_master_state` can overwrite a
corrupted existing document, and strict JSON/error handling is inconsistent.
It also opened **UX-2** for long recent-table labels in the MT-35 layout and
for stale generated SAC documentation. See
[code-review-2026-12-23.md](code-review-2026-12-23.md) for the reproducible
findings and acceptance gates.

This was a documentation-only review pass. No source file, release version,
catalog count or AP-11 observation changed. The published 0.52.5 release
remains `native-20261127T153032Z-826c36d0` from `1595bae`; the 2026-12-11
candidate remains unreleased. The latest static catalog remains
`blocked-catalog-post-0525` (151/151 paths, 117,616 supported, 193 blocked
of 117,809 plan entries), and AP-11 remains 0/6,143 observed effects.

## 2026-12-11 post-0.52.5 build candidate (unreleased)

`scripts/Build-Native.ps1` completed offline run
`native-20261211T131256Z-8fd79efe` from `main` @ `db1598a` with version
0.52.5. It verified 75 archived Python/BSD/MIT inputs, restored the pinned
NASM, and ran the in-build suite: 5,305 tests, OK with 36 expected skips,
`source_inputs_unchanged: true`, suite log sha256
`36f063c64eca1f1662409fbcfd061efd0876b5386905ec9e0f660cade6511ec1`.
`build.json` reports `ce_inputs: []`, `runtime_unverified: true`, and
Converter/Master `code_signing.signed: false` (`not-configured`). Output
hashes and byte sizes were independently matched to `build.json` (5/5):

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `CT2Trainer-Template.exe` | 18,004,331 | `b677e44ded76e48bbc156050d8e236bc93c47fb08557c7917bf20a456470ee61` |
| `CT2Trainer-Converter.exe` | 35,499,479 | `dca69dc7e0434a8a2387546c87f463fc1c648f4e847c4dbcf7de9c74da665e79` |
| `CT2Trainer-Master.exe` | 18,142,059 | `1dc4d29a727e66e022f52cdb5aca20a73fdebac22ea978bafeb40d1e4121013e` |
| `CT2Trainer-0.52.5-source.zip` | 14,841,533 | `f29ebe883b7d80b2c0f3b40b1b3ee50bb5e5f8813fc408104f18834e6fb197a7` |
| `CT2Trainer-0.52.5-windows-portable.zip` | 53,131,330 | `daa9ee1bdc262a0038ece312c3a9a560c43a36f308f0f6f8f766ee1df8ef8c9c` |

The portable ZIP contains Converter and Master. The Master `--help`
launcher exited 0; the Converter GUI remained running through a bounded
start test and was closed by the test.
Both archives passed `zipfile.testzip()` (549 source entries, 16 portable
entries), and the source archive contains the WIN-1/REL-1/MT-35 files.
This is a new local binary build,
not a release or a trusted-signature/SAC/target-game acceptance result.
The published 0.52.5 build `native-20261127T153032Z-826c36d0` remains
the last release. Static corpus and observed-effect counts are unchanged
from the 2026-12-11 source audit below.

## 2026-12-11 source review and next-work plan (no release cut)

The follow-up source branch `codex/post-0525-quality` contains WIN-1
(final-file SignTool trust/timestamp verification and optional Windows
certificate-store selection), RES-1 (bounded module-scan progress and
deadline checks plus 122 MiB/recovery fault tests), and REL-1 (atomic,
refusal-preserving Master sidecars/index and generated EXE/report staging
with rollback on a detected report-publish failure), and MT-35 (responsive
Master waiting view and 11-column horizontal access; 312 Master-UI tests
OK). Commits: WIN-1 `79d952b`, RES-1 `efa62dd`, REL-1 `42811c6` plus
`92f4775`, MT-35 `5d99aba`; each was pushed after its package completed.
The integrated branch was merged into `main` as `8e2f58d` on 2026-12-11
and pushed to origin and GitHub; this merge did not cut a release.
This is source-level evidence; no new build, original-table
Great Circle effect, trusted signature or SAC launch has been observed.
The follow-up static source audit `blocked-catalog-post-0525` on
`1e6dc8c` (2026-12-11, local input chunks
`catalog-030-details-spec-{1,2,3}.json`) re-read all 151 manifest-matched
table paths (143 distinct hashes; all process bindings matched): 117,809
total / 117,616 supported / 12,974 headings / 104,467 actionable / 193
blocked, zero aggregate delta against `blocked-catalog-0523-great-circle`.
The three spec sha256 values in chunk order were
`2239a48fe6ecc3c47e346458edd3145e82137ff38d32f248e767d83a742450f6`,
`69248991471918d4f5b88aade90595a40e6bacf83658f9910406a0983cfbb82a`,
and `bfba5fdd18cf0a8510af7e688412deba955e47019e38f811288a35410c78d1df`;
the output reports remain local under `.tools/`.
This is original-table static coverage, not an observed game effect. The
release build and AP-11 effect denominators below remain unchanged.

Review input: clean `main` at `f165815`, with 0.52.5 release content
`1595bae` and build `native-20261127T153032Z-826c36d0` as the last
shipped evidence. The review found and corrected working-tree defects in
the signed generated-trainer report (hash/size were taken before signing),
the PE certificate-table file-offset interpretation (the older 0.47
description below recorded an RVA-based assumption), package version
metadata (`pyproject.toml` still said 0.9.0-rc2), Master settings
preservation/atomic writes, and same-name multi-root live-status rows.
The changes await the next offline build and release; they do not revise
the 0.52.5 ZIPs or their hashes. At the initial review, the catalog was
`blocked-catalog-0523-great-circle` (2026-11-26; 151 paths / 143
hashes; 117,616 supported and 193 blocked of 117,809 plan entries), the
synthetic matrix remains 42/42, and observed AP-11 effects remain
0/6,143. No new original-table or game-effect measurement was made by
this review. The detailed implementation and acceptance gates are in
[the next implementation roadmap](../plans/next-implementation-roadmap.md).
Review verification: the focused 2026-12-11 run of
`test_native_code_signing`, `test_native_bundle`, `test_native_master_state`,
`test_native_master_ui`, `test_native_master_ui_mt26` and
`test_native_version_display` completed **223 OK** (source working tree,
no expected skips). This is a focused source test, not an in-build suite
or a Windows protected-device observation.
The full source suite, invoked with the documented `PYTHONPATH=src;tests`
and pinned `CT2TRAINER_NASM`, completed on 2026-12-11 with **5,278 tests,
OK, 36 expected skips** (local log `.tools/review-full-suite.log`). It is
working-tree source evidence; the last in-build suite remains the 0.52.5
5,271/36 result from `1595bae`. The integrated branch source at
`77bc00f` then completed run `review-full-suite-final` (2026-12-11):
**5,305 tests, OK, 36 expected skips**, documented environment, local log
`.tools/review-full-suite-final.log`. This is source evidence only.

The optional signing path now also invokes `signtool verify /pa /all /tw /v`
on the final file and refuses errors or warnings. A trusted-certificate
run and a real Smart App Control launch test are future gates. Microsoft
currently documents the
certificate directory as a file offset, recommends Artifact Signing as
one signing route, and describes Windows-version-dependent Smart App
Control re-enablement; see the linked primary sources in the roadmap.

Status: **2026-12-11 historical snapshot** (0.52.5 released 2026-11-27 - build
`native-20261127T153032Z-826c36d0` cut from `main` @ `1595bae`,
in-build suite 5,271 OK / 36 expected skips, `ce_inputs: []` -
the Great Circle scan-abort fix + widened scan forensics +
widened 0.33 baseline proof; field confirmation pending: the
WER dumps + the 0.31-vs-0.52.5 A/B run; see the 0.52.5 Great
Circle case section + the 0.52.5 release build record below;
documentation refresh 2026-12-08. The 0.35-era status chain
below is kept as a dated historical snapshot -
Master Trainer per-table notes / tags (MT-27) (online-evaluated in
`master_trainer/ROADMAP.md`, the "0.35 per-table notes / tags"
section): the waiting view gains the Note column (the persisted
per-table organization metadata - the note text truncated to one
line plus the tags in brackets, empty while no note exists); the
row context menu offers "Edit note..." between load and pin - the
small Toplevel with the note (multi-line, bounded at 500
characters) and a comma-separated tag entry (bounded at 8 tags x
40 characters); a named refusal at save time is shown in the
dialog's own label - the dialog stays open, the persisted document
is untouched; a table without a content sha (unreadable / never
scanned) is refused in the status line; the notes persist in
`table-notes.json` schema 1, under the state home, keyed by the
table content sha256 - the same identity as the MT-24 analysis
document, so a note survives a rename and follows a
content-identical file across roots; LRU-bounded to 1024 entries;
no master-state schema bump - the MT-24 sidecar precedent; the
waiting-view filter also matches the note text and tags
(`note_lookup`, backward-compatible); the MT-22 details window
shows the note / tag rows; zero load-path effect - the MT-9 gate
re-checks the table independently at load time; +67 tests; full
main suite 4,610 OK / 30 expected skips; in-build suite 4,610 OK /
30 expected skips, `ce_inputs: []`; catalog zero delta
`blocked-catalog-035-notes`; root-direct on `main`, `VERSION` 0.35 +
CHANGELOG entry in the same change); record below.
Superseded 0.34 (build
`native-20261109T024143Z-a5457911` cut from `main` @ `dc00343`,
2026-11-09 -
Master Trainer multi-root table index (MT-26) (online-evaluated in
`master_trainer/ROADMAP.md`, the "0.34 multi-root table index"
section): the Master indexes several table folders at once - every
root keeps the same (size, mtime_ns) + sha256 short-circuit
reconcile contract; the merged surface distinguishes tables by the
absolute table key (index root + relative path) with the
documented relative-path fallback; the "Folders..." header button
opens the folder manager (add / remove / set primary, the primary
marked with a star, every action re-scans the indexed roots, saves
the index and restarts the auto-rescan clock); the waiting view
gains the Folder column; the persisted folder list
(`master-settings.json` schema 7 -> 8, `table_folders`, primary
first, cap 8); the tables index document schema 1 -> 2 (one
checksum-bound root block per indexed folder); `run_master`
multi-root folder resolution: an explicit folder argument wins as
the primary root with the stored folders indexed behind it
(casefold-deduped), a parameterless start keeps the stored list (a
missing stored folder stays visible as a scan problem), only a
genuinely first start shows the picker (cancel exits 0), an
explicit missing folder is the documented exit-2 refusal; zero
load-path effect - the MT-9 gate re-checks the table under its
index root independently at load time; +44 tests; full main suite
4,543 OK / 30 expected skips; in-build suite 4,543 OK / 30 expected
skips, `ce_inputs: []`; catalog zero delta
`blocked-catalog-034-mt26`; root-direct on `main`, `VERSION` 0.34 +
CHANGELOG entry in the same change); record below.
Superseded 0.33 (build
`native-20261108T200230Z-b0167049` cut from `main` @ `6e71739`,
2026-11-08 -
Master Trainer table folder auto-rescan (MT-25) (online-evaluated in
`master_trainer/ROADMAP.md`, the "0.33 table folder auto-rescan"
section): the waiting view re-runs the existing incremental scan
(the same (size, mtime_ns) + sha256 short-circuit contract as the
manual Rescan, one stat pass per interval) on a bounded background
interval (30 s, polling only - no OS file-watcher API,
cross-platform) so added / changed / removed tables show up in the
index and the view without a manual F5; the persisted on/off flag
lives in the master state (`master-settings.json` schema 6 -> 7,
`auto_rescan`, strict bool, documented default on; schema-6
documents promote on load, a schema-6 document carrying the field
is refused as an unknown field) and is toggled by the status-bar
"Auto-rescan: on/off" button (re-persists on every change; a
non-bool change raises the named `ValueError` and lands in the
status line without a state change); the scan pauses on trainer
entry (the poll tick early-returns, exactly like the MT-24 analysis
worker) and while a picker is open; the interval clock restarts on
a manual rescan, a folder change, and the waiting-view rebuild; the
tick runs through `rescan()`, so added / changed tables are also
re-queued for the MT-24 background analysis, and carries no
status-line flash; zero load-path effect - the MT-9 gate re-checks
the table independently at load time; +16 tests; full main suite
4,499 OK / 30 expected skips; in-build suite 4,499 OK / 30 expected
skips, `ce_inputs: []`; catalog zero delta
`blocked-catalog-033-auto-rescan`); record below.
Superseded 0.32 (build
`native-20261108T100731Z-a1d311e5` cut from `main` @
`bfcc3a3`, 2026-11-08 - Master Trainer per-table entry count +
blocked count via background plan analysis (MT-24) (online-evaluated
in `master_trainer/ROADMAP.md`, the "0.32 per-table entry count +
blocked count (background plan analysis)" section): the waiting-view
tree gains two columns between Detail and Size - Entries (the
actionable record count of the plan compile: the supported script /
value records, i.e. the real cheat options) and Blocked (the
blocked record count of the same analysis); the analysis runs in the
background - one daemon thread through the tested `compile_table`
plan path (no Lua execution, no target attach, the same static
proof the corpus audit uses), queue limit 64, dedupe by table
content sha, only tables with a bound process name are queued;
results persist in `table-analysis.json` (schema 1, keyed by table
content sha256, LRU-bounded to 1024 entries, top-8 blocked reasons
per table, 200-char error detail) - a content change re-analyzes,
an unchanged table reuses the cached entry; the pure decision layer
is `master_trainer/table_analysis.py`; the meta line shows the live
"analyzing N table(s)" figure; the details window gains the
analysis block; display-side only - it never blocks, alters, or
delays the MT-9 load gate, which re-checks the table independently
at load time; +69 tests; full main suite 4,483 OK / 30 expected
skips; catalog zero delta `blocked-catalog-032-analysis`; released
as build `native-20261108T100731Z-a1d311e5`); record below.
Superseded 0.31 (build
`native-20261105T080853Z-2e7f50a5` cut from `main` @
`2def12f`, 2026-11-05 - Master Trainer per-table live status +
color coding + status filter (MT-23) (online-evaluated in
`master_trainer/ROADMAP.md`, the "0.31 per-table live status +
color coding + status filter" section): the waiting-view Status
column shows the table's state right now - one bounded stat per
visible row per render against the index entry (ok / running /
changed / missing / unreadable, cheapest fact first, live facts
outrank the cached scan state - the same order the MT-9 gate proves
at load time); row color coding (amber #e5c07b for changed, red
#ff7b72 for missing / unreadable); the persisted "Status: all / ok
/ attention" header cycle (`master-settings.json` schema 5 -> 6,
`view_status`); the pure `table_status.py` decision layer; +28
tests; full main suite 4,414 OK / 30 expected skips; catalog zero
delta `blocked-catalog-031-status`; released as build
`native-20261105T080853Z-2e7f50a5`); record below. Superseded 0.30
(build
`native-20261104T131114Z-11522f68` cut from `main` @ `2fbca94`,
2026-11-04 -
Master Trainer table details + live load-gate preview (MT-22)
(online-evaluated in `master_trainer/ROADMAP.md`, the "0.30 table
details + load-gate preview" section): the waiting-view row context
menu offers "Table details" first - the read-only Toplevel with the
indexed facts for the table (path, folder, size, modified, bound
processes, index status, pin, last used, running PIDs, content sha)
plus the on-demand `gate_table_for_load` re-check - the same pass
MT-9 runs at load time, so a refusal shows the stable named code +
displayable detail (a stale / changed / unreadable table is
explained at inspection time, not only at load time); the pure
`table_details.py` row builder; single window, lift on second open,
closed on trainer entry; the only I/O is the bounded gate re-check
under the load limit; +16 tests; full main suite 4,386 OK / 30
expected skips; catalog zero delta
`blocked-catalog-030-details`; released as build
`native-20261104T131114Z-11522f68`); record below. Superseded 0.29
(build
`native-20261104T094808Z-50af0517` cut from `main` @ `de3e4ff`,
2026-11-04 - Master Trainer UI/UX revamp MT-19/20 (user field
request 2026-11-04): MT-19 trainer-focus mode (the whole waiting
view lives in one container frame destroyed on trainer entry - the
trainer row grid owns the full window, rebuilt whole on the way
back; the trainer-constructor failure path rebuilds the waiting
view before failing the load) + MT-20 discoverability (the
read-only "UI flow" header button - the in-app copy of the
reviewable `master_trainer/UI.md`, F5 re-scan from anywhere in the
waiting view, the initial table-list focus, the "Retry load"
re-arm in the status bar; the reviewable full-flow document ships
in the source ZIP); online-evaluated in `master_trainer/ROADMAP.md`
(the "0.29 trainer-focus + discoverability" section); the deferred
multi-column trainer grid is documented as candidate MT-21
(separate cycle - the single-column canvas grid is the validated
touch-first design shared with the standalone trainer); +13 tests;
full main suite 4,370 OK / 30 expected skips; catalog zero delta
`blocked-catalog-029-trainer-focus`, released as build
`native-20261104T094808Z-50af0517`); record below. Superseded
0.28 (build
`native-20261103T161621Z-ea8fde2f` cut from `main` @ `d7f4cf0`,
2026-11-03 - Master Trainer pinned/favorite tables MT-18
(`master-settings.json` schema 4 -> 5: the persisted pin set -
relative paths, most recent pin first, cap 25; the row context
menu toggle, pinned tables float to the top of the list view and
to the top of their process group, pin marker in the detail
column; pure `pin_tables` layer, named refusals); the adopted
0.28 candidate recorded in `master_trainer/ROADMAP.md` (the 0.27
follow-up research); +15 tests; full main suite 4,357 OK / 30
expected skips; catalog zero delta `blocked-catalog-028-pin`,
released as build `native-20261103T161621Z-ea8fde2f`); record
below. Superseded 0.27 (build
`native-20261103T145543Z-b29b3688` cut from `main` @ `8aa0815`,
2026-11-03 - Master Trainer waiting-view settings persistence
MT-16 + process-grouped waiting view MT-17; +22 tests, full main
suite 4,342 OK / 30 expected skips, catalog zero delta
`blocked-catalog-027-view`, released as build
`native-20261103T145543Z-b29b3688`); record below. Superseded
0.26 (build `native-20261103T112811Z-59a6b3d5` cut from `main` @
`c114ec2`, 2026-11-03 - Master Trainer waiting-view usability
MT-13/14/15: search/filter/sort through the new pure
`table_filter.py` layer, keyboard load flow, rolling recent tables
in `master-settings.json` schema 3 +
Size/Modified/Last-used columns; plus the live-target takeover
field fix; +61 tests, full main suite 4,320 OK / 30 expected
skips, catalog zero delta `blocked-catalog-026-master-ui`,
released as build `native-20261103T112811Z-59a6b3d5`); record
below. Superseded 0.25 (build
`native-20261103T062439Z-f4c16be9` cut from `main` @ `a861bfb`,
2026-11-03 - Master Trainer user control MT-10/11/12: explicit
table load,
process picker + persisted attach mode, detach/user attach; online
feature evaluation in `master_trainer/ROADMAP.md`; Tcl test-harness
hardening; in-build reliability fix; +66 tests, full main suite
4,259 OK / 30 expected skips, catalog zero delta
`blocked-catalog-025-master-ui`, released as build
`native-20261103T062439Z-f4c16be9`); superseded 0.24 (trainer tick
sounds, branch `native-0.24-trainer-sounds`,
+21 tests, full main suite 4,193 OK / 30 expected skips, catalog
zero delta `blocked-catalog-024-sounds`, released as build
`native-20261102T102029Z-fe358e35`); superseded 0.23 (build
`native-20261101T145310Z-a160bae4` cut from `main` @ `6e3ec98`):
full Master Trainer roadmap - MT-6 per-table settings sidecar
(keyed by table content sha256, restore-on-load / save-on-close),
MT-7 documented SteamOS/CheatDeck target route (named fail-closed
non-Windows attach refusals, NOT a Linux attach backend), MT-8
frozen `CT2Trainer-Master.exe` now part of every build, MT-9
load-time table compatibility & size gate (stable named refusals,
fail-closed loop guard, no hot-retry), waiting-view observability
(metadata line, live "Running now" line, running/PID tree markers),
ask-on-first-start table-folder parameter (`master-settings.json`
persisted in the state home, explicit folder argument wins) + the
same-day field fixes (placeholder-heading symbol-dependency skip
`28c9b57` +10 tests; SC2 hotkey-bridge field fix 0.22.1 lane merge
`4e9b95b` +11 tests); branch `native-0.23-master-roadmap` +
`native-0.23-load-gate`, main @ `6e3ec98`, +115 tests, in-build
suite 4,176 OK / 30 expected skips, catalog zero delta
`blocked-catalog-023-field-fixes`.
Superseded 0.22, build `native-20261101T075049Z-f32c112d` cut
from `main` @ `2b24a1c` - the 0.22 FO4 field-fix cycle (bounded
automatic re-arm of ScanMiss enable failures (30 s x 10 attempts,
budget reset per (re-)attach, armed set survives target exit) +
manual Try again / Re-attach actions (branch
`native-0.21-fo4-rearm`, merged `main` @ `a12a0b6`, commit
`5704fd2`, +17 tests, full main suite 4,061 OK / 30 expected skips,
zero catalog delta `blocked-catalog-022-rearm`; SC2 0.19
hotkey-bridge field findings recorded, fixes deferred to the next
field-fix cycle; in-build suite 4,061 OK / 30 expected skips,
`ce_inputs: []`). Superseded 0.21, build
`native-20261031T211046Z-14707e12` cut from `main` @ `9a725a8` - the
0.21 feature release (RT-5 complete: items B + E; 0.21 Master
Trainer; in-build suite 4,044 OK / 30 expected skips,
`ce_inputs: []`). Superseded 0.20.1, build
`native-20261031T104114Z-d64ae4c2` cut from `main` @ `080128c` - the
0.20.1 release-content re-cut of the 0.20 branding-icon release
(corrected 0.20 changelog suite line, `blocked-catalog-020-icons`
cited; no code or asset changes; in-build suite 3,854 OK / 26
expected skips, `ce_inputs: []`); superseded 0.20, build
`native-20261030T184820Z-b9d6dc07` cut from `main` @ `6298803` - the
branding-icon release (user-provided `CT2Trainer_Generator` icon for
the tool EXE, `Standalone_Trainer` icon embedded in the template
stub, 1024x1024 PNG masters committed, multi-size ICOs rebuilt,
`tests/test_native_icons.py` +4, in-build suite 3,854 OK / 26
expected skips, zero catalog delta `blocked-catalog-020-icons`);
superseded 0.19, build `native-20261030T121918Z-c72dbb38` cut from
`main` @ `fbe626f` - the 0.19 field-fix cycle (Sinking City 2
hotkey-bridge Windows AV fix, value-read observability, `describe`
CLI, South of Midnight staged-options support; +24 tests, in-build
suite 3,850 OK / 26 expected skips, zero catalog delta
`blocked-catalog-019-field`); superseded 0.18, released 2026-10-28,
build
`native-20261028T131208Z-55922918` cut from `main` @ `70c5a61` - the
trainer UI row-details window: "Row details" leads the row context menu
(right-click / long-press), one read-only window with the raw script
source, the plain-language assessment and the concrete actions the
trainer performs per entry, +22 tests, in-build suite 3,767 OK / 25
expected skips, `ce_inputs: []`; superseded 0.17, build
`native-20261027T094839Z-ec6c6f55` cut from `main` @ `ee41630` - the
RT-4.2 runtime provider model (last RT-4 package; catalog remeasure
`blocked-catalog-rt42-main`: 1,351 -> 1,053 blocked of 117,634, 298
rows unblocked, zero newly blocked, 28 reason-only changes) plus the
RT-4.3 address-expression & identifier-dialect merge, the RT-4.5 and
RT-4.6 merges, the trainer UI Scripts view and row context menu, and
the RT-5 item G / F gate ratifications on top of the 0.16.4 field fix
(Sinking City 2 trainer crash observability from the
0.16.3 field test: silent hard exit mid wish-restore with zero
follow-up log events; `arm_crash_reporting()` excepthook/threading-hook/
faulthandler sinks into the opt-in debug log, fail-closed poll guard,
`restore-entry-start` markers; state-lock behavior unchanged) on top of
0.16.3 (build
`native-20261023T065015Z-afbc3eba` cut from `main` @ `6a5ba63` - the
0.16.3 field fix (Sinking City 2 activation failure from the
0.16.2 field test: hook-journal `value_data_ranges` accepted by the
recovery assessment + module-snapshot transient retry with correct
Win32 codes, bounded exponential backoff and architecture-aware
fallback flag) on top of 0.16.2 (build
`native-20261022T160328Z-0423fb21` cut from `main` @ `68eeb00` -
RT-4.1 symbol provider fidelity on `main` (keep-first duplicate-
provider policy, `label()` duplicate-name tolerance, wildcard-cleanup
scoping, catalog remeasure 2,698 -> 1,858 blocked of 117,624, zero
unexplained supported regressions) plus the 0.16.2 field fix - WP-57
hook journal `captured_placeholders` accepted by the recovery
assessment, field finding from the 0.16.1 Sinking City 2 startup
block; 0.16.1 released, build
`native-20261021T161241Z-b0566a25` cut from `main` @ `d1c61f2`;
previous 0.16 field-fix re-cut 2
`native-20261021T123801Z-8c5c4e1e` @ `108170b`,
re-cut `native-20261020T150115Z-c426fb92` @ `7616edb` and first
0.16 run `native-20261020T103508Z-0e3f9d90` @ `809666a` superseded —
0.16.1: Sinking City 2 table-load warnings made accurate (table-version
reference 45 → 46, accurate `{$LUA}`/external-action wording) under the
new versioning rule (every build gets a new version number), on
`main` @ `d1c61f2`;
reference-corpus closure cycle: **Wave 4 complete** — all twelve W4 lanes
(WP-43/44/45/46p1/46p2/47/48/49/50/51/52/53/54/55/56/57 + WP-58 UI)
merged into `main` @ `0a38213`, cases 26 + 27 + 31 + 28 + 29 + 30
pinned as the 25th–30th corpus tables, 7475/7475 action-weighted over
6143 expected actions; historical plan
`plans/archive/reference-closure-continuation.md`). This is the binding result list:
confirmed state, measured numbers, and the prioritized open work. The
active plan lives in
[`plans/reference-table-100-roadmap.md`](../plans/reference-table-100-roadmap.md);
code/build boundaries in
[`native-runtime.md`](native-runtime.md) and
[`native-verification.md`](native-verification.md).

## 1. Goal and acceptance contract

- **Feature-matrix goal: 100% coverage of the in-scope 0.9 feature set
  (AP-11 excluded) — REACHED 2026-10-10 and closed, extended by WP-14 on
  2026-10-11, extended by WP-27/32/33/34 (W2-A) on 2026-10-14, extended
  by WP-30/36 (W2-C) on 2026-10-15 and by WP-28/29/31/35 (W2-B) on
  2026-10-16, extended by WP-39/40 (W3 batch 1), WP-38 (W3 batch 2),
  WP-41 (W3 batch 3) and WP-37 (W3 batch 4) on 2026-10-18, and by
  WP-43/44/45/47/48/51/52/55/56 (Wave 4 batches 1–3) on
  2026-10-19 and by WP-46 part 2, WP-49/50, WP-53/54, WP-57 +
  WP-58 (Wave 4 batch 4) on 2026-10-20.**
  42/42
  in-scope features covered (39 gap classes + 3
  gates); 100% feature-weighted; 7475/7475
  action-weighted over the pinned 6143-action corpus (30
  tables, run `w4b4-case30-20261020081722Z`). The 2026-10-19 state
  (7446/7446 over the 6119-action corpus, 27 tables, run
  `w4-case31-20261019061339`), the 2026-10-18 state
  (7426/7426 over the 6100-action corpus, 24 tables, run
  `w3e-case24-20261018051230`), the 2026-10-18 state (7416/7416 over
  the 6092-action corpus, 23 tables, run
  `w3d-case22-20261018040510`), the 2026-10-18 state (7413/7413 over
  the 6088-action corpus, 22 tables, run
  `w3b-case21-20261018023823Z`), the 2026-10-18 state (7411/7411 over
  the 6083-action corpus, 21 tables, run
  `w3-case23-20261018012531Z`), the 2026-10-16 state (7408/7408 over
  the 6080-action corpus, 20 tables, run
  `w2b-case18-20261016142912Z`), the 2026-10-15 state (7387/7387 over
  the 6062-action corpus, 19 tables, run
  `w2c-case15p2b-20261015144326Z`), the 2026-10-14 state (7381/7381 over
  the 6057-action corpus, 19 tables, run
  `w2a-case17-20261014112532Z`), the 2026-10-14
  state (7376/7376 over the 6047-action corpus, 18 tables, run
  `w1a-case15-20261014011543Z`), the 2026-10-14 state (7371/7371 over
  the 6031-action corpus, 17 tables, run
  `w1a-case16-20261014003107Z`), the 2026-10-13 state (7369/7369 over
  the 6025-action corpus, 16 tables, run
  `w1e-case20-20261013234642Z`), the 2026-10-13 state (7365/7365 over
  the 6019-action corpus, 15 tables, run
  `w1d-case19-20261013192913Z`), the 2026-10-11 state (7361/7361 over
  the 6011-action corpus, 14 tables, run
  `wp14-staged-20261011T093320Z`) and the 2026-10-10 39/39 over the 5967
  action corpus are superseded; the earlier 90% hurdle is subsumed.
- **Gates 1–3 are closed with real, tested evidence:**
  1. `gate:1` per-table completeness for all 30 pinned tables (Forms, Lua
     lifecycle, Custom Types, Assets) —
     `tests/test_native_table_completeness.py`.
  2. `gate:2` Source-to-Frozen parity of the 0.9 feature set —
     `tests/test_native_source_frozen_parity.py`, plus the binary
     CLI/GUI adapter for the static IL2CPP parser
     (`src/ct2trainer/native/il2cpp_static_probe.py`; frozen launcher
     flags `--il2cpp-static-pe/--il2cpp-static-metadata/--il2cpp-static-report`;
     source CLI `ct2trainer native il2cpp`;
     `tests/test_native_il2cpp_static_probe.py`).
  3. `gate:3` end-to-end reproducibility chain across all features with
     exact commands and pinned inputs —
     `tests/test_native_repro_chain.py` (denominator → feature matrix →
     AP-11 manifest, byte-identical per fixed run-id).
- **AP-11 (observed real-game effect for all 6143 pinned actions)
  remains a separate end goal** — 0 confirmed so far — and is excluded
  from the 100% feature metric.
- **Final product acceptance** is separate on Windows (clean PC/VM, no
  CE/Python) and on a real Steam Deck under Proton with touch operation.
  `runtime_unverified` stays set until both pass.

## 2. Confirmed state (0.9.0-rc2 + WP-14..58 + 0.16 field-fix re-cut 2 + 0.16.1/0.16.2/0.16.3/0.16.4 field fixes + RT-4.1 + RT-3 + RT-4.4 + RT-4.6 + RT-4.5 + RT-4.3 + RT-5 inventory + RT-5 items A/C/C2/D + 0.19 field fixes + 0.20/0.20.1 branding icons + RT-5 items B/E (RT-5 complete) + 0.21 Master Trainer, 2026-10-31 + 0.22 FO4 re-arm field-fix cycle, 2026-11-01 + 0.23 Master Trainer roadmap complete (MT-6/7/8/9), 2026-11-01 + 0.23 release build `native-20261101T145310Z-a160bae4`, 2026-11-01 + 0.24 trainer tick sounds, 2026-11-01 + 0.25 Master Trainer user control (MT-10/11/12), 2026-11-02 + 0.26 Master Trainer waiting-view usability (MT-13/14/15) + live-target takeover field fix, 2026-11-03 + 0.26 release build `native-20261103T112811Z-59a6b3d5`, 2026-11-03 + 0.27 Master Trainer waiting-view settings + process groups (MT-16/17), 2026-11-03 + 0.27 release build `native-20261103T145543Z-b29b3688`, 2026-11-03 + 0.28 Master Trainer pinned/favorite tables (MT-18), 2026-11-03 + 0.28 release build `native-20261103T161621Z-ea8fde2f`, 2026-11-03 + 0.29 Master Trainer UI/UX revamp (MT-19/20), 2026-11-04 + 0.29 release build `native-20261104T094808Z-50af0517`, 2026-11-04 + 0.30 Master Trainer table details + load-gate preview (MT-22), 2026-11-04 + 0.30 release build `native-20261104T131114Z-11522f68`, 2026-11-04 + 0.31 Master Trainer per-table live status + color coding + status filter (MT-23), 2026-11-05 + 0.31 release build `native-20261105T080853Z-2e7f50a5`, 2026-11-05 + 0.32 Master Trainer per-table entry count + blocked count (background plan analysis) (MT-24), 2026-11-06 + 0.32 release build `native-20261108T100731Z-a1d311e5`, 2026-11-08 + 0.33 Master Trainer table folder auto-rescan (MT-25), 2026-11-08
+ 0.33 release build `native-20261108T200230Z-b0167049`, 2026-11-08
+ 0.34 Master Trainer multi-root table index (MT-26), 2026-11-09
+ 0.34 release build `native-20261109T024143Z-a5457911`, 2026-11-09
+ 0.35 Master Trainer per-table notes / tags (MT-27), 2026-11-09
+ 0.35 release build `native-20261109T054146Z-c5f18494`, 2026-11-09
+ 0.36 Master Trainer multi-column trainer grid (MT-21), 2026-11-09
+ 0.36 release build `native-20261109T114726Z-15c3d9ab`, 2026-11-09
+ 0.37 Master Trainer per-table process binding persistence (MT-28), 2026-11-09
+ 0.37 release build `native-20261109T154005Z-4ad8e339`, 2026-11-09
+ 0.38 --force forced start for the documented SteamOS state-lock dead end, 2026-11-09
+ 0.38 release build `native-20261109T211151Z-03e89050`, 2026-11-09
+ 0.39 Master Trainer per-table auto-load policy (MT-29) + state folder / debug log quick access (MT-30) + the bounded transient-read retry, 2026-11-10
+ 0.39 release build `native-20261110T051241Z-57bf7d47`, 2026-11-10
+ 0.40 Master Trainer process identification in picker + details (MT-31) + the bounded zero-transfer transient-write retry, 2026-11-10
+ 0.40 release build `native-20261110T093203Z-82c49872`, 2026-11-10
+ 0.41 the AA typed-constant package + the digit-leading-label CE 7.5 parity fix, 2026-11-10
+ 0.41 release build `native-20261110T210856Z-5811040c`, 2026-11-10
+ 0.42 the CE 7.5 cleanup parity + the API-export registry extension, 2026-11-11
+ 0.42 release build `native-20261111T044023Z-04112d15`, 2026-11-11
+ 0.43 the Master Trainer minimize-to-tray + window-geometry persistence (MT-32/33) + the TGC field fix, 2026-11-11
+ 0.43 release build `native-20261111T184600Z-3bf9d8aa`, 2026-11-11
+ 0.44 the deferred compatibility-lane cycle (Lane A/B/C), 2026-11-12/13
+ 0.44 release build `native-20261112T233337Z-1dc678c6`, 2026-11-13
+ 0.45 the per-session hotkey switch (MT-34) + the trainer-tick-sound field fix, 2026-11-13
+ 0.45 release build `native-20261113T144426Z-572d5b30`, 2026-11-13
+ 0.46 the AA extended-register `l` alias + `dqword` size-keyword parity, 2026-11-13
+ 0.46 release build `native-20261113T185658Z-e543af1a`, 2026-11-13
+ 0.47 the optional code signing for the frozen and generated trainer executables, 2026-11-14
+ 0.47 release build `native-20261114T011046Z-ee5cecee`, 2026-11-14
+ 0.48 the CE 7.5 trailing-offset parity, 2026-11-14
+ 0.48 release build `native-20261114T133842Z-8ee6999f`, 2026-11-14
+ 0.49 the FO4 "Player Editor" shape-3 Lua symbol provider + the remaining class-d user-symbol import ratification, 2026-11-14
+ 0.49 release build `native-20261114T184922Z-4b721a9e`, 2026-11-14
+ 0.50 the Provider-21 parity lane, 2026-11-14
+ 0.50 release build `native-20261114T223759Z-086989d6`, 2026-11-14
+ 0.51 the post-0.50 residual-census ratification lane, tests only, 2026-11-15
+ 0.51 release build `native-20261115T023110Z-4ed2835e`, 2026-11-15
+ 0.52 the owned luacall binding + the Windows scan-fixture lane, 2026-11-15
+ 0.52 release build `native-20261115T070952Z-14405931`, 2026-11-15
+ 0.52.1 the global-gate frozen-trainer launcher pair + the string-fixture re-pin + the release allowlist fix, 2026-11-15
+ 0.52.1 release build `native-20261115T181026Z-00f5dfe8`, 2026-11-15
+ the code-signing pipeline field-verification lane (2026-11-21, no release cut) + the full documentation / README refresh to the 0.52.1 state (2026-11-23, no release cut) + 0.52.2 the RT-7 in-build suite determinism + the six-family fixture rebuild / re-pin + the frozen gate re-runs on the 0.52.2 template stub, 2026-11-24 + 0.52.2 release build `native-20261124T033652Z-1da5b40e`, 2026-11-24 + the Great Circle field fix D1 (direction-aware prefix-cut close validation) + D2 (bounded startup re-assessment), 2026-11-26 + 0.52.3 release build `native-20261126T030208Z-a082e323`, 2026-11-26 + 0.52.4 the Great Circle crash re-analysis (byte-level 0.41 vs 0.52.3 window + steady-tick-path proof) + the entry-applied / rearm forensics instrumentation, 2026-11-26 + 0.52.4 release build `native-20261126T125152Z-c8a75b03`, 2026-11-26 + 0.52.5 the Great Circle scan-abort fix (scan paths abort on first transient read) + the widened scan forensics + the widened 0.33 baseline replay proof, 2026-11-27 + 0.52.5 release build `native-20261127T153032Z-826c36d0`, 2026-11-27 + the 2026-11-29 field observation + the 2026-12-08 documentation refresh)

| Item | Value |
| --- | --- |
| Repository baseline | `main` @ `b6c48cc` "initial 0.9 version" (self-contained clean-room tree) |
| Version | `0.52.5` (root `VERSION` file - the Great Circle scan-abort fix + widened scan forensics + widened 0.33 baseline proof, 2026-11-27, build `native-20261127T153032Z-826c36d0` cut from `main` @ `1595bae`, in-build suite 5,271 OK / 36 expected skips, `ce_inputs: []`); previously `0.52.4` (root `VERSION` file - the Great Circle crash re-analysis + forensics-only patch (the user-overruled 0.52.3 "game-side" attribution re-analyzed at byte level: the 0.41 -> 0.52.3 window is byte-identical in activation AND steady-state tick-path target traffic, no statically provable trainer-side crash mechanism; ships the crash-forensics `entry-applied` / rearm instrumentation, the git-tracked replay proof and the documented field test protocol), 2026-11-26, build `native-20261126T125152Z-c8a75b03` cut from `main` @ `7585cc8`, in-build suite 5,255 OK / 36 expected skips, `ce_inputs: []`); previously `0.52.3` (root `VERSION` file - the Great Circle field fixes D1 close-path prefix-cut validation + D2 bounded startup re-assessment, 2026-11-26, build `native-20261126T030208Z-a082e323` cut from `main` @ `421d7c7`, in-build suite 5,250 OK / 36 expected skips, `ce_inputs: []`); previously `0.52.2` (root `VERSION` file - the RT-7 in-build suite determinism + the six-family fixture rebuild / re-pin + the frozen gate re-runs on the 0.52.2 template stub, 2026-11-24, build `native-20261124T033652Z-1da5b40e` cut from `main` @ `cbbd386`, in-build suite 5,235 OK / 36 expected skips, `ce_inputs: []`); previously `0.52.1` (root `VERSION` file - the global-gate frozen-trainer launcher pair + the string-fixture re-pin + the release allowlist fix, 2026-11-15, build `native-20261115T181026Z-00f5dfe8` cut from `main` @ `dc138e0`, in-build suite 5,203 OK / 36 expected skips, `ce_inputs: []`); previously `0.52` (root `VERSION` file - the owned luacall binding + the Windows scan-fixture lane, 2026-11-15, build `native-20261115T070952Z-14405931` cut from `main` @ `26e6ebc`); previously `0.51` (root `VERSION` file - the post-0.50 residual-census ratification lane, tests only, 2026-11-15, build `native-20261115T023110Z-4ed2835e` cut from `main` @ `35542f4`); previously `0.50` (root `VERSION` file - the Provider-21 parity lane, 2026-11-14, build `native-20261114T223759Z-086989d6` cut from `main` @ `4f747ce`); previously `0.49` (root `VERSION` file - the FO4 "Player Editor" shape-3 Lua symbol provider + the remaining class-d user-symbol import ratification, 2026-11-14, build `native-20261114T184922Z-4b721a9e` cut from `main` @ `20c63c1`); previously `0.48` (root `VERSION` file - the CE 7.5 trailing-offset parity compatibility lane (the post-0.47 residual against the 210-blocked census) 2026-11-14 on `main` (content commit `5d467dc`, build record below): the five "Unexpected trailing address expression tokens." rows of the 210-blocked post-0.47 census - the four `[mats]20` / `[mats]28` value-record addresses of qt-ds-1 + qt-ds-2 (records 130674 + 130675 each, next to their supported `[mats]` / `[mats]+8` / `[mats]+10` / `[mats]+18` siblings) plus the raymanlegends_dvt `Made by` string address - are closed by the bounded grammar extension in `address_expression.parse_expression` (one value atom directly after a `]` token takes an implicit `+` operand - the CE `TSymhandler` contract: symbolhandler.pas L3073-3140 tokenize, L5516-5553 `]` pointer dereference, L5603-5655 arithmetic accumulation with `+` as the default operation, hex default; a `(` after `]` (CE record-by-description lookup path), 0x/$/#-prefixed numbers and explicit operators stay refused; byte stability: no supported expression can contain `]` followed by a value atom); +19 tests, full main suite 5,127 OK / 36 expected skips; catalog remeasure `blocked-catalog-048-trailing`: 117,809 total / 117,603 supported / 12,974 headings / 104,454 actionable / 206 blocked (net -4 vs the 0.47 baseline: exactly the four qt-ds rows unblocked, zero newly blocked, zero reason changes, the other 149 tables byte-identical; the rayman row stays blocked by design); previously `0.47` (root `VERSION` file - the optional code signing for the frozen and generated trainer executables 2026-11-14 on `main` (content commits `b764697` + `6e1940e`, build record below): the Smart App Control handling (the field block observed 2026-11-14 on the 0.46 trainer - SAC refuses unsigned binaries by hash, has no per-app allow and is a one-way off on Win11; the durable fix is an Authenticode signature from a trusted-CA code-signing certificate): the new pure `code_signing.py` layer (env-only config `CT2TRAINER_SIGN_PFX` / `CT2TRAINER_SIGN_PFX_PASSWORD` / `CT2TRAINER_SIGNTOOL` / `CT2TRAINER_SIGN_TIMESTAMP_URL`, never persisted; signtool sign step with the bounded 300 s timeout; the pure PE security-directory `certificate_table` walk re-proving the WIN_CERTIFICATE revision 0x0200 / type 0x0001 / declared length after a reported success; fail-closed named refusals `sign-not-win32` / `sign-signtool-unavailable` / `sign-certificate-missing` / `sign-failed` / `sign-verification-failed` - a configured signing that fails never ships an unsigned binary) wired into `tools/native_build.py` (converter + master signed after freezing, the template stub deliberately unsigned) and into `bundle.build_trainer` (every generated trainer signed before publication through the injectable `sign` seam; the trainer `.build.json` gains the `signed` flag); `bundle.read_embedded_plan` no longer assumes the footer at EOF - a bounded backwards `CT2NATV1` magic scan (1 MiB certificate-tail window) where every candidate is proved against the plan checksum, so the plan survives the certificate table signtool appends after the footer; without `CT2TRAINER_SIGN_PFX` nothing is signed and every produced byte is identical to the unsigned flow (this build: unsigned, reason not-configured - no certificate on this machine); +37 tests, full main suite 5,108 OK / 36 expected skips; catalog unchanged at `blocked-catalog-046-regsize`: 117,809 total / 117,599 supported / 210 blocked - no table-parsing path touched; previously `0.46` (root `VERSION` file - the AA
extended-register `l` alias + `dqword` size-keyword parity
compatibility lane 2026-11-13 on `main` (content commits
`7616218` + `b348184`, build record below): `r8l`..`r15l`
join the register set and `dqword` the size-keyword set (CE
`getreg` accepts the `l` 32-bit alias R8L..R15L; CE `dqword`
is the 128-bit operand size), and the NASM source generation
normalizes the CE spellings to `rXd` / `oword` via the
bounded `_CE_TO_NASM_SPELLING` table - byte-identical through
the pinned NASM 3.02 (`mov r13l, eax` == `mov r13d, eax`;
`movdqu dqword [rsp], xmm0` == `movdqu oword [rsp], xmm0`);
+9 tests in `tests/test_native_aa_register_aliases.py`; full
main suite 5,071 OK / 36 expected skips; catalog remeasure
`blocked-catalog-046-regsize`: 117,809 total / 117,599
supported / 12,974 headings / 104,450 actionable / 210
blocked (net -11 vs `blocked-catalog-lane-b`: the 9 direct
register / size rows + 2 provider cascades unblocked, zero
newly blocked, zero reason changes); previously `0.45` (root
`VERSION` file - the per-session hotkey switch (MT-34) + the trainer-tick-sound field fix 2026-11-13 on `main` (content commit `58d6c8f`, build record below): the trainer header gains "Hotkeys: on/off" in every trainer (standalone + Master, like Re-attach) - off releases every published hotkey binding for the session (model controller + OS bridge mirror reconciled to an empty live set, nothing new published), on re-publishes the table-declared hotkeys of the live records (the table's defaults - no per-record override surface); the plan-level bindings are never mutated, the state is session-scoped and never persisted; the 0.24 on / off / attach tick sounds were silently dead in the field (the stdlib winsound `PlaySound` wrapper raises RuntimeError("Cannot play asynchronously from memory") for `SND_MEMORY | SND_ASYNC`) and now play through `winmm.PlaySoundW` directly via ctypes with the named refusals "winmm unavailable" / "PlaySoundW failed (Win32 <code>)"; full main suite 5,062 OK / 36 expected skips; catalog zero delta at `blocked-catalog-lane-b`: 117,809 total / 117,588 supported / 12,974 headings / 104,439 actionable / 221 blocked (MT-34 and the sound fix touch no table-parsing path); previously `0.44` (root `VERSION` file - the deferred compatibility-lane cycle against the 537-blocked post-0.43 census 2026-11-12/13 on `main`: all three lead cases closed - Lane C (class d, test-only) proves the documented `<UserdefinedSymbols>` `BaseAddress` import path end-to-end while the 80 rows stay blocked by design until the import, Lane A (182 rows) adopts the dynamic Lua symbol registration shapes (Witcher3 returned-define + GoW literal name-list), Lane B (134 rows) stages the Octopath2 relative-address census through the `__ct2_rtbase_<anchor_id>` runtime-base placeholder; catalog remeasure `blocked-catalog-lane-b`: 117,809 total / 117,588 supported / 12,974 headings / 104,439 actionable / 221 blocked (net -316 vs `blocked-catalog-043-tgc`, exactly the 4 lane tables changed, the other 147 byte-identical); previously `0.43` (root `VERSION` file - the 0.43 content set on `main`: the Master Trainer minimize-to-tray + window-geometry persistence (MT-32/MT-33) + the TGC field fix 2026-11-11, root-direct on `main` - MT-32: the persisted "Minimize to tray" toggle (master-state schema 9 -> 10, `tray_minimize`) drives the Win32 tray icon behind a bounded, named fail-closed guard (a missing `Shell_NotifyIconW` export or a refused `RegisterClassExW` is the named `tray-platform-unavailable` / `tray-icon-missing` /
`tray-setup-failed` refusal in the status line, never a crash and never a dialog; restore on tray double-click; the tray balloon reports the trainer's attach success / failure through the new `ui.py` `attach_observer` - the standalone trainer header stays byte-identical); MT-33: window size / position persisted in the same master-state document (`window_geometry`), saved on the bounded `<Configure>` cadence and on close, an invalid persisted geometry is the named `window-geometry-invalid` refusal; TGC: transient target-memory reads no longer block the engine (Win32 299 joins the bounded snapshot transient retry set, the transient set {299, 119, 1116, 24} is never treated as an observed change, a real mismatch or a non-transient error blocks immediately, the bounded verify-skip streak limit of 30 ticks names the condition instead of looping) - zero catalog delta; catalog remeasure `blocked-catalog-043-tgc`: 117,809 total / 117,272 supported / 12,974 headings / 104,123 actionable / 537 blocked (zero delta vs `blocked-catalog-042-cleanup`) previously `0.42` (root `VERSION` file - the 0.42 content set on `main`: the CE 7.5 cleanup parity + the API-export registry extension 2026-11-11, root-direct on `main` - a disable-phase cleanup name that NO program owns is a silent no-op matching CE `unregistersymbol` / `dealloc` (read-only reference: `autoassembler.pas` L2492-2525 / L2625-2669); the name is dropped from the program and recorded in `unowned_cleanup_dropped` instead of refusing, while a name live-registered by another supported record keeps the named WP-37 handover refusal (a plan-level re-check re-blocks a first-pass-supported record whose dropped name is a handover name or in another supported record's entry-level `provides`, with the single-form reason "Program may not unregister or deallocate the externally owned symbol X (owned by record N)."); the bounded Windows API export registry (RT-4.2 R7) gains `sleep` (kernel32.dll) and `showwindow` (user32.dll) so the corpus thread idioms (HorizonForbiddenWest `call Sleep`, APlagueTaleRequiem / Resonance `call ShowWindow`) resolve with the exact `api_exports` marker + link-time PE export resolution - 268 rows unblock, zero newly blocked; catalog remeasure `blocked-catalog-042-cleanup`: 117,809 total / 117,272 supported / 12,974 headings / 104,123 actionable / 537 blocked (vs 117,004 / 805 after 0.41)) previously `0.41` (root `VERSION` file - the 0.41 content set on `main`: the AA typed-constant package (the CE `StrToQWordEx` contract) + the digit-leading-label CE 7.5 parity fix 2026-11-10, root-direct on `main` - the full typed family `(int|float|double|dword|qword|word|byte)` as instruction operand, data literal and `define` value, the integer family following the CE `StrToQWordEx` contract (read-only reference): a `0x`/`$`-prefixed or pure-hex literal parses as an integer, a decimal / exponent form parses as a float and truncates toward zero, an out-of-range value is the named refusal "Typed constant exceeds the {type} representation." instead of a silent wrap; the float / double family stays finite-only with the named `Inf` / `-Inf` / `NaN` spellings, a hex literal over a float / double type keeps the pre-existing cast no-op; the deliberate dialect boundary - a typed constant parses pure digits DECIMAL (the CE contract) while the unsized AA dialect keeps its hex-by-default reading - 41 corpus rows now assemble with the CE-correct bytes (byte-changing parity fixes, every record stays supported, incl. the Borderlands3 `cmp [flag],(byte)2` byte-compare) and the two decimal-form DS `(int)0.00` rows assemble for the first time; the define flow needed no code change (corpus census: 164 `define(` calls, exactly 7 `(float)` idioms - the APlagueTale `define(movespeedmultiplierdefault,(float)0.64)` stays byte-stable as `0AD7233F`); the CE 7.5 label-name contract (`autoassembler.pas` `getPotentialLabels` L707-730 + the main path L2843-2900, read-only reference) - a `name:` line is a positional label definition iff `trystrtoint64('$'+name)` fails - implemented as the `_symbol_name_token()` predicate (the `_LABEL_NAME` / `_HEX_NAME` / `_LITERAL_TOKEN` shapes) at all eight cursor / symbol sites in `aa_program.py`: letter-starting names byte-stable against the pre-fix behavior (incl. letter-leading all-hex like `ABC`), a digit-leading name a program-local label only while it is not fully hex-parseable and not a value literal (the `0x`/`$`-hex and `#N`-decimal spellings the typed-constant substitution emits into operand streams), so `0CurrentWeight:` keeps the owned allocation region for the following `resb 8` padding while `0078:` / `11105:` keep the classic externally-provided symbol cursor and the `0x...` literal tokens never enter the program's requirements; the link walk's `key not in resolved` guard keeps digit-leading SCAN symbols (the Octopath1 `8PathBattleResult` / `8PathSteal` aobscanmodule pairs) on the classic resolution path (corpus census: 267 distinct digit-leading label names, 262 all-hex unchanged, 5 non-hex: the DS trio + the Octopath pair, both regression-guarded); +38 tests (23 in `tests/test_native_aa_typed_constants.py` + 15 in `tests/test_native_aa_digit_labels.py`); full main suite 4,917 OK / 35 expected skips (4,879 from the 0.40 content + 38 new); catalog remeasure `blocked-catalog-041-digit-labels` (the 3-chunk delta audit vs the 0.40 chunks, 2026-11-10): 117,809 total / 117,004 supported / 12,974 headings / 103,855 actionable / 805 blocked (-248 vs 0.40: zero newly blocked, 248 unblocked (the DS pair 122+121=243 rows, root record 130605 + the "no unique supported provider" cascade) plus 5 x `dq (double)Inf` records (AtomicHeart / HellPie / Oregon / Scorn / Callisto), zero reason changes); previously `0.40` (the 0.40 content set on `main`: the Master Trainer process identification in picker + details (MT-31) + the bounded zero-transfer transient-write retry in `memory.py` 2026-11-10, root-direct on `main` - the optional identification fields `path` / `creation_time` / `pointer_size` on `ProcessSnapshotEntry`, all default `None` (refused / unavailable - fail-closed, the row keeps the byte-stable name + PID form, the `pid` / `name` decision fields are never touched); the snapshot listers stay cheap (name + PID only, the 30 s auto-rescan tick keeps its contract); the bounded per-candidate enrichment runs only where the user asks for it - the process picker rows and the table-details "Running now" row, never per poll tick: `enrich_candidates` applies the platform `default_process_enricher` (the injectable test seam) to each entry of the bounded candidate set, every per-entry failure fails closed (the entry stays unenriched, a non-entry result is refused as well); the Windows backend opens the process with `OpenProcess(PROCESS_QUERY_INFORMATION)` only and asks `QueryFullProcessImageNameW` / `GetProcessTimes` (FILETIME ticks -> Unix seconds via the 11644473600 s epoch delta) / `IsWow64Process2` (I386 -> 4, AMD64 -> 8, anything else unknown), the handle closed in a finally, a refused handle / query / missing export keeps the entry unenriched; the Linux/SteamOS backend takes the `/proc/<pid>/exe` link target (under Proton the compatibility-prefix path of the bound Windows EXE) and the `starttime` field 22 of `/proc/<pid>/stat` plus the system `btime` at `SC_CLK_TCK` (the bitness is not provable from `/proc` and stays `None`); the picker rows render through `candidate_display_text` (name + PID always, byte-stable while unenriched, the proved facts appended, a refused fact never renders) and the table-details "Running now" row renders the enriched candidates (the bare name + PID row while refused); the waiting-view "Running now" line keeps its cheap name + PID form (never enriched); zero load-path effect - the MT-9 gate re-checks the table independently at load time, the attach decision (the PID pin) is unaffected by the enrichment; the write-side symmetry of the 0.39 transient-read retry - a `WriteProcessMemory` call that FAILED with the transient set {299, ERROR_MORE_DATA=119, ERROR_BAD_LENGTH=1116, ERROR_INVALID_ID=24} and transferred NOTHING is retried in `memory._write_checked` with the bounded exponential backoff (exactly 4 attempts, backoff 0.05 -> 0.25 s, the sleep under the caller's lock); a partial transfer or any non-transient code is never retried, the original error is raised unchanged after the budget (completing the read / write transient pair); +46 tests (12 in `tests/test_native_master_ui_mt31.py` + 7 in `tests/test_native_memory_write_retry.py` + 23 in `tests/test_native_master_process_watch.py` + 4 in `tests/test_native_master_process_picker.py`) + the baseline pinning updates in the MT-12 / MT-22 / MT-28 UI tests; full main suite 4,879 OK / 35 expected skips (4,833 from the 0.39 content + 46 new); catalog zero delta `blocked-catalog-040-process-id` (the 3-chunk audit byte-identical vs `blocked-catalog-039-autoload`, 2026-11-10): 117,809 total / 116,756 supported / 60,161 staged / 103,607 actionable / 12,974 headings / 1,053 blocked; previously `0.39` (the 0.39 content set on `main`: the Master Trainer per-table auto-load policy (MT-29) + state folder / debug log quick access (MT-30) + the bounded transient-read retry in `memory.py` 2026-11-10, root-direct on `main` - the per-table auto-load policy (`table-autoload.json` schema 1 under the state home, keyed by the table content sha256 - the same identity as the MT-24/27/28 sidecars, so a policy survives a rename and follows a content-identical file to another root; only the non-default manual-only policy persists, the absence of an entry is the documented automatic default); a manual-only table is never auto-loaded (no auto-load request and no picker - the waiting line shows the stable named detail, an open choice dropped back to waiting), while every explicit load path (double-click / Enter, "Load this table", the "Load table" picker, `Recent:`) keeps working unchanged; the policy set is a zero-arg callable re-evaluated on every orchestrator tick (a policy change applies from the next tick); the row context menu toggle ("Auto-load: manual only" / "Auto-load: automatic" - the label names the action) + the MT-22 details row + the waiting-view filter match the persisted policy text; the two master-only header buttons "State folder..." and "Debug log..." open the persisted state home and the trainer debug log at its exact `debug_log.default_log_path()` in the platform file manager / default handler (the pure `state_access.py` layer, named `StateAccessRefusal` codes, every refusal in the status line - never a dialog, never a crash); the field-observed Win32 299 transient read failure (0.22 / 0.30 / 0.31 field logs, Proton) is now retried in `memory._read_exact` with the bounded exponential backoff (transient set {299, 119, 1116, 24}, exactly 4 attempts, backoff 0.05 -> 0.25 s, partial never retried, the original error raised unchanged after the budget - closing the documented open issue of the 0.38 ledger); +73 tests (33 in `tests/test_native_master_autoload.py` + 14 in `tests/test_native_master_ui_mt29.py` + 20 in `tests/test_native_master_ui_mt30.py` + 6 in `tests/test_native_memory_read_retry.py`) + the 7 baseline updates; full main suite 4,833 OK / 30 expected skips (4,760 from the 0.38 content + 73 new); catalog zero delta `blocked-catalog-039-autoload` (the 3-chunk audit byte-identical vs `blocked-catalog-038-force`, 2026-11-10): 117,809 total / 116,756 supported / 60,161 staged / 103,607 actionable / 12,974 headings / 1,053 blocked; previously `0.38` (the 0.38 content set on `main`: the --force forced start for the documented SteamOS state-lock dead end 2026-11-09, root-direct on `main` - the `--force` startup parameter (accepted by the frozen trainer EXE (`launcher.py`), the source CLI `run` + `master` commands (`__main__.py`) and the frozen `CT2Trainer-Master.exe` (`tools/native_master.py`)) skips the state-lock safety prompts: a recoverable stale state (`StaleStateRecoverable`, the state-lock owner proven dead) or unfinished receipts (`StaleArtifactsRecoverable`) is archived through the tested `perform_stale_recovery` path without the confirmation dialog; the fence dead end (the plain `StateError` "A recovery transaction owns this state", incl. the "state.lock already exists" probe fallback) triggers the new bounded forced reclaim in the pure `state_force.py` layer (`force_reclaim`): every recorded trainer-side owner (the state lock, the recovery fence, the session record, the matching shared process claims under `_process_sessions`) is probed with the tested process probe (one observation, one retry on a transient "unknown"); a proven-alive trainer-side owner is still refused with its named reason - the one hard data-safety boundary that stays even under `--force` (the `LiveStateConflict` path now refuses without the termination prompt); every other case (proven-dead owner, unprovable owner: transient probe failure, legacy lock without a creation identity, unparseable document) quarantines the blocking artifacts (`state.lock`, `recovery.lock`, `session.json`, `state.json.tmp`, `oneshot.json.tmp`, the hook receipts / global-pool, this trainer's shared claims) into a timestamped `forced-recovery/<UTC stamp>-<trainer id>/` archive next to the state folder with a full evidence document (`ct2trainer-forced-reclaim/v1`: owner observations, moved files with size + sha256; the saved `state.json` always preserved); the engine default state directories are factored out as `default_state_dirs` (single fact shared by the engine claim and the reclaim path); the master `_start_load` loop honours `MasterApp.force` (auto recovery without prompt, forced reclaim via `default_state_dirs(plan, app.state_dir_for(plan))`, live-conflict refusal, the `except StateError` clause before the generic `except Exception`; status line + fail-closed loop guard unchanged); debug-log events `state-force-recovered` / `state-force-reclaimed` / `state-force-refused` / `state-force-failed`; on Steam / SteamOS: `--force` in the launch options (Properties -> Launch Options) so the Proton-wrapped trainer starts without any dialog; previously `0.37` (the 0.37 content set on `main`: Master Trainer per-table process binding persistence MT-28 2026-11-09, root-direct on `main` - the user's explicit process choice (every picker origin: auto-load, explicit load, table choice, re-attach after a detach - the `attach` origin addresses the loaded table through the sidecar sha) is remembered per table against the table content sha256 (the same identity as the MT-24 analysis and the MT-27 notes documents, so a remembered choice survives a rename and follows a content-identical file to another root); the persisted document is `table-attach.json` (schema 1, under the state home; strict key-set / field validation of the master-state discipline - an unknown field is a named `AttachRefusal`, never a silent drop; checksummed canonical-JSON envelope; `ATTACH_ENTRIES_LIMIT` = 1024 entries, `evict_oldest` by `updated_at`, ties by sha256 - deterministic; a refused document is treated as absent, documented, never a silent reset); the pure layer is `table_attach.py` (`binding_entry` / the document bytes / load / save / `evict_oldest` / `AttachStore` / `binding_target` - honour the stored PID only while it is one of the live candidates whose name still matches the bound process - case-insensitive, the same rule the picker and the memory factory use; a stale or foreign PID yields the documented fallback; `details_attach_lines` - the MT-22 details-window "Remembered process" row); `master_ui.py`: `MasterApp.attach_store`; the process picker gains `preselect_pid` (the remembered row is preselected - the picker still opens in `ask` mode, the documented contract); `_binding_candidate` (the persisted binding for a table's content sha, or None - a table without a content sha cannot carry a binding, the documented MT-27 identity rule); the binding is consulted in `_auto_load` (a live binding outranks the documented smallest-PID rule in `auto` mode; preselected in the picker in `ask` mode), `_load_selected_table`, `_picker_chosen` (the table-choice path) and `_detach_or_attach` (the `attach` origin addresses the loaded table through the sidecar sha); `_remember_attach_choice` persists the explicit choice before the picker state is torn down (a refused choice is not persisted, no status-line noise on the hot pick path); zero load-path effect - the MT-9 gate re-checks the table independently at load time; the game launch integration (needs install-path data) remains the documented candidate; +68 tests (`tests/test_native_master_attach.py` 53, `tests/test_native_master_ui_mt28.py` 15, the baseline details-line assertion updates in `tests/test_native_master_ui_mt22.py` 2, `tests/test_native_master_notes.py` 2, `tests/test_native_master_ui_mt24.py` 2); full main suite 4,733 OK / 30 expected skips (4,665 from the 0.36 content + 68 new); catalog zero delta `blocked-catalog-037-attach` (3-chunk deep-equal audit over the 151 reference tables, 2026-11-09): 151/151 loaded, 0 load errors, 117,809 total / 116,756 supported / 60,161 staged / 103,607 actionable / 12,974 headings / 1,053 blocked); previously `0.36` (the 0.36 content set on `main`: Master Trainer multi-column trainer grid MT-21 2026-11-09, root-direct on `main` - the trainer row grid can run in up to three side-by-side columns (the requested column count (1 / 2 / 3, default 1) persists in the master state (master-settings.json schema 8 -> 9, `grid_columns`; strict int validation in 1..3; a schema-8 document carrying the field is refused as an unknown field; schema-1..8 documents promote with the documented default 1) and is handed to the trainer window on table load); the trainer header gains the "Columns: N" cycle button (master only - the standalone trainer header stays byte-identical and always renders the single column): 1 -> 2 -> 3 -> 1, immediate re-render, the requested count persisted through the callback on every change; the pure grid layer lives in `ui_rows.py`: `build_grid` (per-column row lists; `columns == 1` byte-stable against `build_rows`; otherwise the reference rows are emitted at the full width, split into top-level units (`row_units` - a section with its children never splits across columns; an indented row without a top-level unit is a named refusal), the width-independent unit heights flow shortest-column-first (`flow_units`, ties to the lower column index) and each column is re-emitted at its own width with the column x0 baked into every row rectangle (`column_layout` - equal widths, the leftover pixels to the leftmost columns; the columns always fill the width exactly)); `effective_columns` clamps the requested count to what fits (two columns need 652 px, three need 984 px; a column never falls below the 320 px floor); `ui.py`: `TrainerWindow(..., columns=1, on_columns_changed=None)` with named kwarg validation, per-column pagination and per-column hit-testing (x picks the column, y the row inside that column with its own page offset), the right-anchored renderer positions derive from the baked `row.hit` rectangles; `master_ui.py`: the app loads / persists the preference and the handoff carries `columns` + the cycle callback (the named app-level refusal is swallowed by the window handler - the window can only produce 1 / 2 / 3 by construction); the standalone trainer is untouched beyond the new default-valued constructor arguments; zero load-path effect - the MT-9 gate re-checks the table independently at load time; +55 tests (`tests/test_native_ui_grid.py` 37, `tests/test_native_master_ui_mt21.py` 14, the grid tests in `tests/test_native_master_state.py` 4, the baseline handoff assertion updates in `tests/test_native_master_ui.py` 4); full main suite 4,665 OK / 30 expected skips (4,610 from the 0.35 content + 55 new); catalog zero delta `blocked-catalog-036-grid` (3-chunk deep-equal audit over the 151 reference tables, 2026-11-09): 151/151 loaded, 0 load errors, 117,809 total / 116,756 supported / 60,161 staged / 103,607 actionable / 12,974 headings / 1,053 blocked); previously `0.35` (the 0.35 content set on `main`: Master Trainer per-table notes / tags MT-27 2026-11-09, root-direct on `main` - the waiting view gains the Note column (the persisted per-table organization metadata - the note text truncated to one line (an ellipsis marks a cut, `NOTE_COLUMN_MAX` = 60 characters) plus the tags in brackets (`note [tag-a, tag-b]`); note-only and tag-only entries both render; empty while no note exists); the row context menu offers "Edit note..." between "Load this table" and the pin toggle - the small Toplevel with the note (multi-line text, bounded at `NOTE_MAX_LEN` = 500 characters) and a comma-separated tag entry (bounded at `TAGS_LIMIT` = 8 tags x `TAG_MAX_LEN` = 40 characters, stripped, casefold-deduped first-spelling-wins; a named refusal at save time - note over the limit, a tag too long, too many tags - is shown in the dialog's own label: the dialog stays open, the persisted document is untouched; single window, lift on second open, closed on trainer entry with the rest of the waiting view); a table without a content sha (unreadable / never scanned) is refused in the status line, no dialog opens; the pure layer is `table_notes.py` (`parse_tags` / `note_entry` / the document bytes / load / save / `evict_oldest` / `NotesStore` / `note_column_text` / `details_note_lines`, the named `NotesRefusal` with `.reasons`) - the persisted `table-notes.json` document (schema 1, under the state home) is keyed by the table content sha256 (the same identity as the MT-24 analysis document, so a note survives a rename within a root and follows a content-identical file to another root), one entry per noted table (`{"note", "tags", "updated_at"}`), strict key-set / field validation of the master-state discipline (an unknown field is a named refusal, never a silent drop), checksummed canonical-JSON envelope, `NOTES_ENTRIES_LIMIT` = 1024 entries, `evict_oldest` by `updated_at` (ties by sha256 - deterministic), a refused document is treated as absent (documented, never a silent reset); no master-state schema bump (the MT-24 sidecar precedent - the notes live in their own checksum-bound document); the waiting-view filter also matches the note text and every tag (the pure `filter_tables` gains the optional `note_lookup`, keyed by the table content sha - a table matches when ANY of them matches; `note_lookup=None` is the exact pre-0.35 behavior); the MT-22 table-details window gains the note / tag rows after the entry-analysis block (`none` while the table carries no organization metadata); no index mutation, no table-file access, zero load-path effect - the MT-9 gate re-checks the table independently at load time; the MT-21 multi-column trainer grid and the game launch integration (needs install-path data) remain documented candidates; +67 tests; full main suite 4,610 OK / 30 expected skips; catalog zero delta `blocked-catalog-035-notes` (3-chunk deep-equal audit over the 151 reference tables, 2026-11-09: 151/151 loaded, 0 load errors, 117,809 total / 116,756 supported / 60,161 staged / 103,607 actionable / 12,974 headings / 1,053 blocked); previously `0.34` (the 0.34 content set on `main`: Master Trainer multi-root table index MT-26 2026-11-09, root-direct on `main` - the Master indexes several table folders at once (every root keeps the same `(size, mtime_ns)` + sha256 short-circuit reconcile contract; the MT-25 auto-rescan covers every indexed folder); the merged surface distinguishes tables by the absolute table key (index root + relative path, native separators; `table_key()`), the relative path remains the documented single-root identity, key lookups resolve casefolded with the documented relative-path fallback (`TableIndex.get_by_key` / `RootIndexSet.get_by_key`); the folder list persists in `master-settings.json` schema 7 -> 8 (`table_folders`, primary first, capped at `TABLE_FOLDERS_LIMIT` = 8; strict non-empty unique casefolded strings; schema-7 documents promote on load - the list is filled from the single stored last folder and the relative table references (last table, recents, pins) are re-anchored to absolute table keys under it, so pins / recents survive the upgrade; a schema-7 document carrying the field is refused as an unknown field; a schema-8 document with a set last folder but an empty list self-heals to the single folder); the tables index document carries one checksum-bound root block per indexed folder (schema 1 -> 2; `save_index_set` / `load_index_set`; schema-1 single-root documents promote on load); the folder lifecycle is `MasterApp.add_folder` / `remove_folder` / `move_folder_front` (named `ValueError`s; `set_folder` keeps its replace-all contract), managed by the "Folders..." header button - the folder manager window (the indexed folders in user order, the primary marked with a star; "Add folder..." / "Set primary" / "Remove" / "Close"; every action re-scans the indexed roots, saves the index, restarts the auto-rescan clock and refreshes the view; a failed change lands in the status line, fail-closed); the waiting view gains the Folder column (the entry's index root), and the row key becomes the absolute key in a multi-root session (picker, details, pins, recents and the MT-24 analysis queue are all key-based); `run_master` multi-root folder resolution: an explicit folder argument wins as the primary root with the stored folders indexed behind it (casefold-deduped), a parameterless start keeps the stored folder list as-is (a missing stored folder stays visible as a scan problem, fixed through the folder manager), only a genuinely first start / no stored folders shows the directory picker (a cancelled first start exits 0), every stored folder gone shows the picker (the pick is prepended as the new primary, a cancel keeps the missing list), an explicit missing folder is the documented exit-2 refusal; zero load-path effect - the MT-9 gate re-checks the table file under its index root independently at load time; zero catalog effect (no table-parsing change); the per-table notes / tags (organize metadata) is the documented 0.35 candidate, the MT-21 multi-column trainer grid and the game launch integration (needs install-path data) remain documented candidates; +44 tests; full main suite 4,543 OK / 30 expected skips; catalog zero delta `blocked-catalog-034-mt26` (3-chunk deep-equal audit over the 151 reference tables, 2026-11-09: 151/151 loaded, 0 load errors, 117,809 total / 116,756 supported / 60,161 staged / 103,607 actionable / 12,974 headings / 1,053 blocked); previously `0.33` (the 0.33 content set on `main`: Master Trainer table folder auto-rescan MT-25 2026-11-08, root-direct on `main` - the waiting view re-runs the existing incremental scan (the same `(size, mtime_ns)` + sha256 short-circuit contract as the manual Rescan, one stat pass per interval) on a bounded background interval (`AUTO_RESCAN_INTERVAL_SECONDS` = 30 s, polling only - no OS file-watcher API, cross-platform) so added / changed / removed tables show up in the index and the view without a manual F5; the persisted on/off flag lives in the master state (`master-settings.json` schema 6 -> 7, `auto_rescan`, strict bool, documented default on; schema-6 documents promote on load, a schema-6 document carrying the field is refused as an unknown field) and is toggled by the status-bar "Auto-rescan: on/off" button (next to the attach-mode toggle; re-persists on every change; a non-bool change raises the named `ValueError` and lands in the status line without a state change); the scan pauses on trainer entry (the poll tick early-returns, exactly like the MT-24 analysis worker) and while a picker is open; the interval clock restarts on a manual rescan, a folder change, and the waiting-view rebuild (trainer round-trip); the tick runs through `rescan()`, so added / changed tables are also re-queued for the MT-24 background analysis, and the tick carries no status-line flash (the waiting line keeps its cadence); zero load-path effect - the MT-9 gate re-checks the table independently at load time; zero catalog effect (no table-parsing change); the per-table notes / tags (organize metadata) vs. the multi-root index (several table folders in one Master window) are documented as the 0.34 candidate (decided at the next release), the MT-21 multi-column trainer grid and the game launch integration (needs install-path data) remain documented candidates; +16 tests; full main suite 4,499 OK / 30 expected skips; catalog zero delta `blocked-catalog-033-auto-rescan`; previously `0.32` (the 0.32 content set on `main`: Master Trainer per-table entry count + blocked count (background plan analysis) MT-24 2026-11-06, root-direct on `main` - the waiting-view tree gains two columns between Detail and Size (Entries = the actionable record count of the plan compile: the supported script / value records, i.e. the real cheat options; Blocked = the blocked record count of the same analysis); the analysis runs in the background - one daemon thread (`master_trainer/analysis_worker.py`, queue limit 64, dedupe by table content sha, only tables with a bound process name are queued) through the tested `compile_table` plan path (no Lua execution, no target attach, the same static proof the corpus audit uses); the columns show "..." while pending and "-" on a named compile failure, the counts once analyzed; a blocked count > 0 appends the bounded "N blocked" note to the detail column after the pin marker; results persist in `table-analysis.json` (schema 1, under the state home, keyed by table content sha256, LRU-bounded to 1024 entries, top-8 blocked reasons per table, 200-char error detail) - a content change re-analyzes, an unchanged table reuses the cached entry; the pure decision layer is `master_trainer/table_analysis.py` (`counts_from_plan` / `blocked_reasons_from_plan` / `ok_analysis` / `failed_analysis` / `AnalysisStore` with strict key-set + checksum + timestamp + count validation, `AnalysisRefusal`); the worker is not auto-started - the waiting view owns the lifecycle (start / resume + queue at the end of the view build, pause on trainer entry after the attach gate, stop + clear on close); the meta line shows the live "analyzing N table(s)" figure; the MT-22 table-details window gains the analysis block (`table_details.py` `analysis` kwarg); display-side observation only - never blocks, alters, or delays the MT-9 load gate, which re-checks the table independently at load time; zero catalog effect (no table-parsing change); the deferred MT-21 multi-column trainer grid is documented as an unchanged candidate; the cross-module test-isolation fix (live-worker registry in `analysis_worker.py` + the shared Tk test teardown stops every live plan-analysis worker, so window tests no longer leak worker threads into the later engine/timing modules); +69 tests; full main suite 4,483 OK / 30 expected skips; catalog zero delta `blocked-catalog-032-analysis`; previously `0.31` ( the 0.31 content set on `main`: Master Trainer per-table live status + color coding + status filter MT-23 2026-11-05, root-direct on `main` - the waiting-view Status column shows the table's state right now (one bounded stat per visible row per render against the index entry: ok / running / changed / missing / unreadable, cheapest fact first, live facts outrank the cached scan state - the same order the MT-9 gate proves at load time); row color coding (amber #e5c07b for changed, red #ff7b72 for missing / unreadable); the persisted "Status: all / ok / attention" header cycle (`master-settings.json` schema 5 -> 6, `view_status` - schema-5 documents promote with `view_status=""`, a schema-5 document carrying the field is refused as an unknown field); `set_view_settings` gains the 4th parameter `status_filter` (validated + re-persisted, every change point passes the current mode through, so sort/view/filter changes never reset it); the status filter applies between the query filter and the pin float; the meta line gains the active `status filter: X` part + the live `attention: N` count (only when N > 0); the pure `table_status.py` decision layer; the deferred MT-21 multi-column trainer grid and the entry-count / blocked-count columns are documented as unchanged candidates (they need background plan-analysis infrastructure); +28 tests; full main suite 4,414 OK / 30 expected skips; catalog zero delta `blocked-catalog-031-status`; previously `0.30` (the 0.30 content set on `main`: Master Trainer table details + live load-gate preview MT-22 2026-11-04, root-direct on `main` - the waiting-view row context menu offers "Table details" first (the read-only Toplevel with the indexed facts for the table - path, folder, size, modified, bound processes, index status, pin, last used, running PIDs, content sha - plus the on-demand `gate_table_for_load` re-check: the same pass MT-9 runs at load time, named refusal code + displayable detail; the pure `table_details.py` row builder; single window, lift on second open, closed on trainer entry; the only I/O is the bounded gate re-check under the load limit); the deferred MT-21 multi-column trainer grid, the entry-count / blocked-count columns and the per-table status / color-coding are documented as unchanged candidates; +16 tests; full main suite 4,386 OK / 30 expected skips; catalog zero delta `blocked-catalog-030-details`; previously `0.29` (the 0.29 content set on `main`: Master Trainer UI/UX revamp MT-19/20 2026-11-04, root-direct on `main` - MT-19 trainer-focus mode (the whole waiting view lives in one container frame `MasterWindow._waiting_frame` destroyed on trainer entry - the trainer row grid owns the full window, rebuilt whole on the way back; the trainer-constructor failure path rebuilds the waiting view before failing the load so the waiting loop and its loop guard stay consistent), MT-20 discoverability (the module function `ui_flow_text()` - the plain-language UI-flow document, the same content as the reviewable `master_trainer/UI.md` in the package, shipped in the source ZIP; the read-only "UI flow" header button - single Toplevel, lift on second click, closed on trainer entry; F5 re-scan from anywhere in the waiting view, guarded no-op in trainer mode; the initial table-list focus so arrow keys / Enter work immediately; the "Retry load" re-arm moved into the status bar); the deferred multi-column trainer grid is documented as candidate MT-21, separate cycle (the single-column canvas grid is the validated touch-first design; `ui_rows.py` + `ui_layout.py` are pure, exhaustively tested and shared with the standalone trainer); +13 tests; full main suite 4,370 OK / 30 expected skips; catalog zero delta `blocked-catalog-029-trainer-focus`; previously `0.28` (the 0.28 content set on `main`: Master Trainer pinned/favorite tables MT-18 2026-11-03, root-direct on `main` - `master-settings.json` schema 4 -> 5 (`pinned_tables` - relative table paths, most recent pin first, capped at `PINNED_TABLES_LIMIT` = 25; schema-4 documents promote on load with `pinned_tables=[]`, a schema-4 document carrying the field refused as an unknown field), the pure `table_filter.pin_tables` reshaping + the row context menu "Pin to top" / "Unpin" toggle + the top float in the list view and per process group + the detail-column pin marker (the first column stays the bare row identity); +15 tests; full main suite 4,357 OK / 30 expected skips; catalog zero delta `blocked-catalog-028-pin`; previously `0.27` (the 0.27 content set on `main`: Master Trainer waiting-view settings persistence MT-16 + process-grouped waiting view MT-17 2026-11-03, root-direct on `main` - MT-16 `master-settings.json` schema 3 -> 4 (`view_filter` at most 200 characters, "" = no filter; `view_sort`; `view_mode`; schema-1/2/3 documents promote on load, a schema-3 document carrying a view_* field refused as an unknown field; the format-level constants mirror `table_filter`), `MasterApp.set_view_settings` validates (named `ValueError`s) + re-persists immediately, the window restores all three at construction and every UI change re-persists; MT-17 the pure `group_tables_by_process` reshaping + the "View: list/process" cycle button + display-only group rows (`_is_table_row` gates all load points); +22 tests; full main suite 4,342 OK / 30 expected skips; catalog zero delta `blocked-catalog-027-view`; previously `0.26` (the 0.26 content set on `main`: Master Trainer waiting-view usability MT-13/14/15 2026-11-03, root-direct on `main` - MT-13 search/filter/sort (the new pure `table_filter.py` layer; casefolded substring over the table name AND any bound process name; name/process/status sort; session-only state), MT-14 keyboard flow (double-click/Return/KP_Enter load through the MT-10 path, "/" focuses the filter, Esc clears it), MT-15 recent tables (`master-settings.json` schema 3: `recent_tables` capped at ten, UTC timestamps, schema-1/2 promotion) + Size/Modified/Last-used columns + the "Recent: <path>" one-click load button; plus the live-target takeover field fix (owner proven dead + only target-side identities unproven -> user-confirmed attach to the still-running game; state archived byte-for-byte; wishes re-applied; code on `main` at `3ffa8fa`); +61 tests; full main suite 4,320 OK / 30 expected skips; catalog zero delta `blocked-catalog-026-master-ui`; previously `0.25` (the 0.25 content set on `main`: Master Trainer user control MT-10/11/12 2026-11-02, root-direct on `main` - MT-10 explicit table load (waiting-view "Load table" button + per-row "Load this table"; loads while the bound process is not running yet; `last_table` persisted in `master-settings.json` schema 2), MT-11 process picker + persisted attach mode (`process_picker.py` pure decision layer; "auto" smallest-PID default vs "ask" picker for every attach; schema-2 promotion), MT-12 detach / user attach (engine `pause_attach`/`resume_attach`/`attach_paused`, gated poll attach branch, "Detach"/"Attach" header button in Master mode only, standalone header byte-identical); online feature evaluation in `master_trainer/ROADMAP.md` (MT-10/11/12 adopted; global hotkeys / auto-update / concurrent multi-table sessions deliberately deferred); Tcl test-harness hardening (test-only `tests/native_tk_teardown.py`); in-build reliability fix (state-home isolation in the `run_master` cancel test + explicit-master Tk variables in `master_ui.py`, first in-build run `native-20261102T181843Z-ddfb63f0` exposed the dependence); +66 tests; full main suite 4,259 OK / 30 expected skips; catalog zero delta `blocked-catalog-025-master-ui`; previously `0.24` - the 0.24 content set on `main`: trainer tick sounds 2026-11-01, branch `native-0.24-trainer-sounds` - clean-room in-code tick synthesis (on/off/attach), `ui.py` rewired (row switch + group heading toggle + attach-success transition in `TrainerWindow.poll()`), `engine.py` `pop_hotkey_ui_toggles()` surfaces confirmed hotkey activation toggles, +21 tests (`tests/test_native_trainer_sounds.py`; supersedes `tests/test_native_ui_tone.py`, 4 tests, removed); full main suite 4,193 OK / 30 expected skips; catalog zero delta `blocked-catalog-024-sounds`; previously `0.23` - full Master Trainer roadmap 2026-11-01, branch `native-0.23-master-roadmap` merged `main` @ `b2d0344` + MT-9 load-gate branch `native-0.23-load-gate` merged @ `98a9226` + same-day field fixes (placeholder-heading `28c9b57`, SC2 hotkey-bridge 0.22.1 lane merge `4e9b95b`) - MT-6 per-table settings sidecar (content-sha keyed, restore-on-load / save-on-close) + MT-7 documented SteamOS/CheatDeck target route (named fail-closed non-Windows attach refusals, NOT a Linux attach backend) + MT-8 frozen `CT2Trainer-Master.exe` in every build + MT-9 load-time table compatibility & size gate + waiting-view observability + ask-on-first-start table-folder parameter, +115 tests; full main suite 4,176 OK / 30 expected skips; catalog zero delta `blocked-catalog-023-field-fixes` (all three 0.23 remeasures); the 0.23 build `native-20261101T145310Z-a160bae4` was cut from this content set (build record below); previously `0.22` - FO4 field-fix cycle 2026-11-01, branch `native-0.21-fo4-rearm` merged `main` @ `a12a0b6` - bounded automatic re-arm of ScanMiss enable failures (30 s x 10 attempts) + manual Try again / Re-attach actions, +17 tests; full main suite 4,061 OK / 30 expected skips; catalog zero delta `blocked-catalog-022-rearm`; the 0.22 build `native-20261101T075049Z-f32c112d` was cut from this
content set (build record below); previously `0.21` - RT-5 complete (items B + E) plus the 0.21 Master Trainer feature release (branch `native-0.20-master-trainer`, merged `main` @ `322ae22`); the 0.21 build was cut from `main` @ `9a725a8` as run `native-20261031T211046Z-14707e12` (in-build suite 4,044 OK / 30 expected skips, fully green at the canonical path); previously `0.20.1`, 2026-10-31, was the latest verified build; 0.9.0-rc2 was the last user-tested release, 0.16 user-tested 2026-10-20 with the WP-58 startup crash, fix in the re-cut; 0.16.1/0.16.2/0.16.3 field-tested 2026-10-21/22/23, 0.16.4 crash-observability field fix 2026-10-23/24; 0.17 released 2026-10-27, 0.18 released 2026-10-28, 0.19 field-fix release 2026-10-30 - Sinking City 2 hotkey-bridge AV + value-read observability, South of Midnight staged-options support; 0.20 branding icons 2026-10-30 - user-provided icon sets for the tool EXE and the generated trainers, 0.20.1 release-content re-cut 2026-10-31 - corrected 0.20 changelog suite line, cited `blocked-catalog-020-icons` remeasure) |
| Test suite | **5271 OK / 36 expected skips, 0 failures** (full main suite on `main` @ `1595bae`, canonical path, 2026-11-27 - the 0.52.5 Great Circle scan-abort fix + widened scan forensics: 5,255 from the 0.52.4 content + 16 new tests (10 in `tests/test_native_scan_transient_abort.py` + 6 in `tests/test_native_scan_forensics.py`); in-build suite on the 0.52.5 build run `native-20261127T153032Z-826c36d0` identical at 5,271/36; previously **5255 OK / 36 expected skips, 0 failures** (full main suite on `main` @ `7585cc8`, canonical path, 2026-11-26 - the 0.52.4 Great Circle crash re-analysis + forensics instrumentation: 5,250 from the 0.52.3 content + 5 new forensics tests in `tests/test_native_entry_forensics.py`; in-build suite on the 0.52.4 build run `native-20261126T125152Z-c8a75b03` identical at 5,255/36; previously **5250 OK / 36 expected skips, 0 failures** (full main suite on `main` @ `421d7c7`, canonical path, 2026-11-26 - the Great Circle field fixes D1 + D2 (+7 tests: 5 in `tests/test_native_debug_coordinator.py`, 2 in `tests/test_native_stale_lock.py`); in-build suite on the 0.52.3 build run `native-20261126T030208Z-a082e323` identical at 5,250/36; previously **5235 OK / 36 expected skips, 0 failures** (full main suite on `main` @ `cbbd386` (0.52.2 content set), canonical path, 2026-11-24 - the RT-7 in-build suite determinism release: 5,232 + the 3 env-strip tests; in-build suite on the 0.52.2 build run `native-20261124T033652Z-1da5b40e` identical at 5,235/36; previously **5232 OK / 36 expected skips, 0 failures** (full main suite on `main` @ `9a16d86`, canonical path, 2026-11-21 - the code-signing pipeline field-verification lane: the two production re-proof fixes add +5 tests in `tests/test_native_code_signing.py`; previously **5203 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.52.1 content set), canonical path, 2026-11-15 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,197 from the 0.52 content + 6 new global-gate launcher tests in `tests/test_native_global_launcher.py`; in-build suite on the 0.52.1 build run `native-20261115T181026Z-00f5dfe8` identical at 5,203/36; previously **5197 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.52 content set), canonical path, 2026-11-15 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,184 from the 0.51 content + 13 new owned luacall binding tests in `tests/test_native_luacall_binding.py`; in-build suite on the 0.52 build run `native-20261115T070952Z-14405931` identical at 5,197/36; previously **5184 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.51 content set), canonical path, 2026-11-15 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,171 from the 0.50 content + 13 new post-0.50 residual-census ratification tests (6 clusters in `tests/test_native_residual_ratification.py`); in-build suite on the 0.51 build run `native-20261115T023110Z-4ed2835e` identical at 5,184/36; previously **5171 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.50 content set), canonical path, 2026-11-14 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,155 from the 0.49 content + 16 new Provider-21 parity lane tests (14 in `tests/test_native_provider21_ratification.py` + 1 in `tests/test_native_aa_named_refusals.py` + 1 in `tests/test_native_rt42_runtime_provider.py`) + 2 in-place parity re-pins (`tests/test_native_assembler.py`, `tests/test_native_global_engine.py`); in-build suite on the 0.50 build run `native-20261114T223759Z-086989d6` identical at 5,171/36; previously **5155 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.49 content set), canonical path, 2026-11-14 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,127 from the 0.48 content + 28 new shape-3 dynamic-variable Lua symbol provider + class-d user-symbol import ratification tests (15 in `tests/test_native_lua_variable_symbol_providers.py` + 13 in `tests/test_native_user_symbol_import_remaining.py`); in-build suite on the 0.49 build run `native-20261114T184922Z-4b721a9e` identical at 5,155/36; previously **5127 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.48 content set), canonical path, 2026-11-14 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,108 from the 0.47 content + 19 new trailing-offset parity tests in `tests/test_native_trailing_offsets.py`; in-build suite on the 0.48 build run `native-20261114T133842Z-8ee6999f` identical at 5,127/36; previously **5108 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.47 content set), canonical path, 2026-11-14 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,071 from the 0.46 content + 37 new code-signing tests (32 in `tests/test_native_code_signing.py` + 5 in `tests/test_native_bundle.py`); in-build suite on the 0.47 build run `native-20261114T011046Z-ee5cecee` identical at 5,108/36; previously **5071 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.46 content set), canonical path, 2026-11-13 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,062 from the 0.45 content + 9 new register / size-keyword parity tests in `tests/test_native_aa_register_aliases.py`; in-build suite on the 0.46 build run `native-20261113T185658Z-e543af1a` identical at 5,071/36; previously **5062 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.45 content set), canonical path, 2026-11-13 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,049 from the 0.44 content + 13 new MT-34 + tick-sound tests (10 in `tests/test_native_hotkey_session_switch.py` + 3 in the reworked `tests/test_native_trainer_sounds.py` PlaybackTests); in-build suite on the 0.45 build run `native-20261113T144426Z-572d5b30` identical at 5,062/36; previously **5036 OK / 36 expected skips, 0 failures** (full main suite on `main` after the Lane A merge `ff6e8d6`, canonical path, 2026-11-12 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,020 from the Lane C content + 16 new dynamic Lua symbol registration tests (7 in `tests/test_native_lua_define_providers.py` + 9 in `tests/test_native_lua_name_list_providers.py`); previously **5020 OK / 36 expected skips, 0 failures** (full main suite on `main` after the Lane C merge `7d92482`, canonical path, 2026-11-12 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 5,011 from the 0.43 content + 9 new `BaseAddress` user-symbol import proof tests in `tests/test_native_baseaddress_import.py`; previously **5011 OK / 36 expected skips, 0 failures** (full main suite on `main` (0.43 content set), canonical path, 2026-11-11 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,926 from the 0.42 content + 85 new tray / geometry / TGC tests (62 in `tests/test_native_master_tray_geometry.py` incl. the session-skipped Shell_NotifyIconW smoke test + 17 in `tests/test_native_tgc_field_fix.py` + 6 in the `tests/test_native_architecture.py` / `tests/test_native_master_state.py` updates); in-build suite on the 0.43 build run `native-20261111T184600Z-3bf9d8aa` identical at 5,011/36; previously **4926 OK / 35 expected skips, 0 failures** (full main suite on `main` (0.42 content set), canonical path, 2026-11-11 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,917 from the 0.41 content + 9 new cleanup-parity / API-export tests in `tests/test_native_aa_cleanup_parity.py` + the deterministic MT-24 race guard in `tests/test_native_master_ui.py`; in-build suite on the 0.42 build run `native-20261111T044023Z-04112d15` identical at 4,926/35; previously **4917 OK / 35 expected skips, 0 failures** (full main suite on `main` (0.41 content set), canonical path, 2026-11-10 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,879 from the 0.40 content + 38 new typed-constant / digit-label tests (23 in `tests/test_native_aa_typed_constants.py` + 15 in `tests/test_native_aa_digit_labels.py`); in-build suite on the 0.41 build run `native-20261110T210856Z-5811040c` identical at 4,917/35; previously **4879 OK / 35 expected skips, 0 failures** (full main suite on `main` (0.40 content set), canonical path, 2026-11-10 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,833 from the 0.39 content + 46 new MT-31 / write-retry tests (12 in `tests/test_native_master_ui_mt31.py` + 7 in `tests/test_native_memory_write_retry.py` + 23 in `tests/test_native_master_process_watch.py` + 4 in `tests/test_native_master_process_picker.py`) + the baseline pinning updates in the MT-12 / MT-22 / MT-28 UI tests; in-build suite on the 0.40 build run `native-20261110T093203Z-82c49872` identical at 4,879/35; previously **4833 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.39 content set), canonical path, 2026-11-10 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,760 from the 0.38 content + 73 new MT-29 / MT-30 / read-retry tests (33 in `tests/test_native_master_autoload.py` + 14 in `tests/test_native_master_ui_mt29.py` + 20 in `tests/test_native_master_ui_mt30.py` + 6 in `tests/test_native_memory_read_retry.py`) + the 7 baseline updates (3 in `tests/test_native_master_notes.py`, 2 in `tests/test_native_master_ui_mt22.py`, 2 in `tests/test_native_master_ui_mt24.py`); in-build suite on the 0.39 build run `native-20261110T051241Z-57bf7d47` identical at 4,833/30; previously **4760 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.38 content set), canonical path, 2026-11-09 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,733 from the 0.37 content + 27 new --force tests (13 in `tests/test_native_state_force.py` + 8 in `tests/test_native_master_force.py` + 6 in `tests/test_native_ui_recovery_flow.py`); in-build suite on the 0.38 build run `native-20261109T211151Z-03e89050` identical at 4,760/30; previously **4733 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.37 content set), canonical path, 2026-11-09 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,665 from the 0.36 content + 68 new MT-28 tests (53 in `tests/test_native_master_attach.py` + 15 in `tests/test_native_master_ui_mt28.py`) + the baseline details-line assertion updates (2 in `tests/test_native_master_ui_mt22.py`, 2 in `tests/test_native_master_notes.py`, 2 in `tests/test_native_master_ui_mt24.py`); in-build suite on the 0.37 build run `native-20261109T154005Z-4ad8e339` identical at 4,733/30; previously **4665 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.36 content set), canonical path, 2026-11-09 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,610 from the 0.35 content + 55 new MT-21 tests (37 in `tests/test_native_ui_grid.py` + 14 in `tests/test_native_master_ui_mt21.py` + 4 in `tests/test_native_master_state.py`); in-build suite on the 0.36 build run `native-20261109T114726Z-15c3d9ab` identical at 4,665/30; previously **4610 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.35 content set), canonical path, 2026-11-09 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,543 from the 0.34 content + 67 new MT-27 tests in `tests/test_native_master_notes.py`; in-build suite on the 0.35 build run `native-20261109T054146Z-c5f18494` identical at 4,610/30; previously **4543 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.34 content set), canonical path, 2026-11-09 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,499 from the 0.33 content + 44 new MT-26 tests (7 schema-8 state + 37 in `tests/test_native_master_ui_mt26.py`); in-build suite on the 0.34 build run `native-20261109T024143Z-a5457911` identical at 4,543/30; previously **4499 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.33 content set), canonical path, 2026-11-08 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,483 from the 0.32 content + 16 new MT-25 tests (4 schema-7 state + 12 in `tests/test_native_master_ui_mt25.py`); in-build suite on the 0.33 build run `native-20261108T200230Z-b0167049` identical at 4,499/30; previously **4483 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.32 content set), canonical path, 2026-11-08 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,414 from the 0.31 content + 69 new MT-24 tests (57 in `tests/test_native_master_analysis.py` + 12 in `tests/test_native_master_ui_mt24.py`); in-build suite on the 0.32 build run `native-20261108T100731Z-a1d311e5` identical at 4,483/30 (the first 0.32 build attempt `native-20261108T090044Z-5b70a3af`, preserved, failed one mt23 window test on the MT-24 worker holding a fixture file open, WinError 32; fixed with the test-only worker-guard commit `bfcc3a3`); previously **4414 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.31 content set), canonical path, 2026-11-05 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,386 from the 0.30 content + 28 new MT-23 tests (4 schema-6 state + 24 MT-23 pure-layer/UI); in-build suite on the 0.31 build run `native-20261105T080853Z-2e7f50a5` identical at 4,414/30; previously **4386 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.30 content set), canonical path, 2026-11-04 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,370 from the 0.29 content + 16 new MT-22 tests (all in `tests/test_native_master_ui_mt22.py`); in-build suite on the 0.30 build run `native-20261104T131114Z-11522f68` identical at 4,386/30; previously **4370 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.29 content set), canonical path, 2026-11-04 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,357 from the 0.28 content + 13 new MT-19/20 tests (all in `tests/test_native_master_ui_mt19.py`); in-build suite on the 0.29 build run `native-20261104T094808Z-50af0517` identical at 4,370/30; previously **4357 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.28 content set), canonical path, 2026-11-03 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,342 from the 0.27 content + 15 new MT-18 tests (4 schema-5 state + 4 pure pin + 7 MT-18 UI); in-build suite on the 0.28 build run `native-20261103T161621Z-ea8fde2f` identical at 4,357/30; previously **4342 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.27 content set), canonical path, 2026-11-03 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,320 from the 0.26 content + 22 new MT-16/17 tests (4 schema-4 state + 8 pure process-grouping + 10 MT-16/17 UI); in-build suite on the 0.27 build run `native-20261103T145543Z-b29b3688` identical at 4,342/30; previously **4320 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.26 content set), canonical path, 2026-11-03 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,278 from the live-target takeover content + 42 new MT-13/14/15 tests (17 pure filter/sort + 13 recent/state + 12 MT-13/14/15 UI); previously **4259 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.25 content set), canonical path, 2026-11-02 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,193 from the 0.24 content + 66 new MT-10/11/12 + reliability tests (16 process picker + 13 explicit load + 5 attach pause + 24 master UI MT-12 + 7 schema-2 master state + 1 state-home isolation); previously **4193 OK / 30 expected skips, 0 failures** (full main suite on `main` (0.24 content set), canonical path, 2026-11-01 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,176 from the 0.23 content - 4 removed `test_native_ui_tone.py` tests + 21 new `test_native_trainer_sounds.py` tests; previously **4176 OK / 30 expected skips, 0 failures** (full main suite on `main` @ `6e3ec98`, canonical path, 2026-11-01 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; in-build suite on the 0.23 build run `native-20261101T145310Z-a160bae4` identical at 4,176/30; 4,133 after the 0.23 roadmap content + 22 MT-9 load-gate tests (16 gate + 2 orchestrator + 4 UI) + 10 placeholder-heading + 11 SC2 hotkey-bridge field-fix tests; previously **4133 OK / 30 expected skips, 0 failures** (full main suite on `main` @ `b2d0344`, canonical path, 2026-11-01 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; 4,061 from the 0.22 build + 72 new master-trainer tests: 8 frozen entry + 17 settings sidecar + 13 SteamOS route + 15 master state + 13 master UI + 6 orchestrator tick-running; previously **4061 OK / 30 expected skips, 0 failures** (in-build suite on the 0.22 build run `native-20261101T075049Z-f32c112d` from `main` @ `2b24a1c`, canonical path, 2026-11-01 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; identical dev suite on `main` @ `a12a0b6` after the 0.22 FO4 re-arm merge, 2026-11-01; previously **4044 OK / 30 expected skips, 0 failures** (in-build suite on the 0.21 content set, build run `native-20261031T211046Z-14707e12` from `main` @ `9a725a8`, canonical path, 2026-10-31 - fully green, incl. the 3 path-dependent baseline-reproducibility tests; previously **4011 OK / 30 expected skips, 0 non-environmental failures** (full dev suite on branch `native-0.20-master-trainer` after the 0.21 Master Trainer work + the RT-5 B/E and ce-analysis merges, 4,044 run; the only 3 failures are the known worktree path-dependent baseline-reproducibility tests, which pass at the canonical build path; previously **3902 OK / 26 expected skips, 0 failures** (full local dev suite on `main` after the RT-5 item B/E merges - CheatCodes code-patch plan path (`tests/test_native_rt5_code_patch.py` +26, catalog `blocked-catalog-020-rt5-be`: 117,634 -> 117,809 total, 116,581 -> 116,756 supported (+175), zero newly blocked, zero reason changes) and the messageDialog safe logged no-op (`tests/test_native_rt5_message_dialog.py` +22, zero catalog delta `blocked-catalog-rt5e-iteme`); RT-5 now complete, verified 2026-10-31 at the canonical path with CT2TRAINER_NASM set; previously 3854 OK / 26 expected skips, 0 failures (in-build suite on `main` @ `080128c` after the 0.20.1 release-content re-cut - branding-icon release with the corrected 0.20 changelog suite line, verified 2026-10-31 in build run `native-20261031T104114Z-d64ae4c2` at the canonical path; the 0.20 content was already verified at the identical 3854/26 in-build on 2026-10-30, run `native-20261030T184820Z-b9d6dc07`, +4 tests from `tests/test_native_icons.py`; previously 3850 OK / 26 expected skips, 0 failures (in-build suite on `main` after the 0.19 field-fix cycle - hotkey-bridge AV fix, value-read observability, describe CLI, staged-options support (South of Midnight), +24 tests, verified 2026-10-30 at the canonical path with CT2TRAINER_NASM set; previously 3826 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-5 item D onOpenProcess/onTableLoad callback dispatch merge - CE-sequence table-scope dispatch after a clean table-Lua bootstrap (onOpenProcess with the attached target PID, onTableLoad with the Lua literal false - documented bounded deviation: no before-load phase), pcall-wrapped dispatch chunks with literal argument injection, 'absent'/'ok'/'error: <msg>' -> no event / table-callback / table-callback-error, throwing-callback containment with plan byte-identity, idempotent per confirmed attach, re-attach re-fire, `tests/test_native_rt5_table_callbacks.py` +9, verified 2026-10-29 at the canonical path with CT2TRAINER_NASM set; previously 3817 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-5 item C2 dynamic addresslist records + custom AA directives merge - createMemoryRecord session journal, CE MemoryRecord runtime surface, journal + plan OnActivate/OnDeactivate callbacks, getCEVersion number 7.5 pin, registerAutoAssemblerCommand custom directive expansion, `tests/test_native_rt5_dynamic_records.py` +27, verified 2026-10-29 at the canonical path with CT2TRAINER_NASM set; previously 3790 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-5 item C bounded process-info Lua API family merge - 11 APIs under the clean-room single-target model (getProcessIDFromProcessName, getProcessList, getAutoAttachList, getOpenedProcessID, getSettings, integerToUserData, targetIs64Bit, enumModules, disassemble, stringlist_add, getCEVersion), `tests/test_native_rt5_process_info.py` +23, verified 2026-10-28 at the canonical path with CT2TRAINER_NASM set; previously 3767 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the 0.18 trainer UI row-details window - "Row details" leads the row context menu, one read-only window with the raw script source + plain-language assessment + concrete actions per entry, new pure builders `entry_actions` / `row_details` / `lua_apis_used` in `ui_script_view.py`, `tests/test_native_ui_row_details.py` +22, verified 2026-10-28 at the canonical path with CT2TRAINER_NASM set; previously 3692 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-4.2 runtime provider model merge - keep-first duplicate-provider scope fallback, mixed-dialect `unregistersymbol` release evidence, bounded API-export registry with link-time resolution; `tests/test_native_rt42_runtime_provider.py` +21 plus the R7 pin migration in `tests/test_native_undefined_provider_report.py`, verified 2026-10-27 at the canonical path with CT2TRAINER_NASM set; the 0.17 in-build suite is identical: 3692/25; previously 3670 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-5 item F no-effect register ratification - tests only, `tests/test_native_rt5_no_effect_register.py` +22, verified 2026-10-26; previously 3479 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-4.4 value-semantics merge - O6/O8 dropdown width truncation + expression choices per the CE SetValue conclusions, O7 ShowAsHex strings staged as byte_array profiles, O26 empty/placeholder-only read-only dropdowns staged as display-only views, O11 custom-type gate kept by design (`tests/test_native_value_semantics.py` +18 plus pin updates in dropdown/value/compiler/engine modules), verified 2026-10-23 at the canonical path with CT2TRAINER_NASM set; previously 3450 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-3 legacy-binary CT loader merge — clean-room parser `src/ct2trainer/legacy_ct.py`, +28 `tests/test_native_legacy_ct.py`, updated legacy pins in `tests/test_native_table_robustness.py`, verified 2026-10-23 at the canonical path with CT2TRAINER_NASM set; previously 3421 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the 0.16.3 field fix - hook-journal `value_data_ranges` accepted by the recovery assessment + module-snapshot transient retry with backoff (`tests/test_native_architecture.py` +4, `tests/test_native_recovery.py` +2), verified 2026-10-23 at the canonical path with CT2TRAINER_NASM set; previously 3415 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the RT-4.1 symbol provider fidelity merge — keep-first duplicate-provider policy, `label()` duplicate-name tolerance, wildcard-cleanup scoping (nine focused modules, 167 tests, incl. `tests/test_native_provider_selection_dedupe.py`), verified 2026-10-22 at the canonical path with CT2TRAINER_NASM set; previously 3414 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the 0.16.2 field fix — WP-57 hook journal `captured_placeholders` accepted by the recovery assessment (`tests/test_native_recovery.py`, +2 tests), verified 2026-10-22 at the canonical path with CT2TRAINER_NASM set; previously 3412 OK / 25 expected skips, 0 failures (full local dev suite on `main` after the 0.16.1 SC2 table-load warning fix — table-version reference 45 → 46 + accurate `{$LUA}`/external-action warnings (`tests/test_native_sc2_table_warnings.py`, version assertion in `tests/test_native_compiler.py`), verified 2026-10-21 at the canonical path with CT2TRAINER_NASM set; previously 3405 on `main` after the 0.16 field-fix round 2 — state-lock self-repair and reliable restart (`tests/test_native_stale_lock_selfheal.py`, updated variant-close assertion in `tests/test_native_engine.py`), verified 2026-10-21 at the canonical path with CT2TRAINER_NASM set; previously 3398 on `main` after the 0.16 field-fix cycle — WP-58 UI startup crash fix + Sinking City 2 runtime chain evidence (`tests/test_native_ui_button.py`, `tests/test_native_sc2_attach_chain.py`), verified 2026-10-20 at the canonical path with CT2TRAINER_NASM set; previously 3393 on `main` after the W4 B4 merges and the case-28/29/30 pins, verified 2026-10-20 at the canonical path; previously 3233 on `main` after the W4 cycle merge and the case-26/27/31 pins, verified 2026-10-19 at the canonical path; previously 3057 on `native-0.15` after the W3 batch 1 + batch 2 + batch 3 + batch 4 merges (WP-39/40/38/41/37) and the case-23 + case-21 + case-22 + case-24 pins, verified 2026-10-18; previously 3046 after the W3 batch 3 merge (WP-41) and the case-22 pin; previously 3001 after the W3 batch 1 + batch 2 merges (WP-39/40/38) and the case-23 + case-21 pins, verified 2026-10-18 at the canonical path; previously 2943 after the 0.15 prefix-cut field fix at `d15268a`, 2026-10-17; previously 2932 on `native-0.14` after the per-wish restore isolation and program-scan debug logging, verified 2026-10-17 at the canonical path; previously 2927 on `native-0.13` after the optional debug-logging feature incl. attach-failure dedupe and the module-snapshot fallback, verified 2026-10-16; previously 2925 after the debug-logging feature; previously 2910 after the W2-C + W2-B merges and the case-15 part 2 + case-18 pins; previously 2840 after the W2-A merge and the case-20 + case-16 + case-17 + case-15 pins, verified 2026-10-14; previously 2805 after the W1-A + W1-E merges and the case-20 + case-16 + case-15 pins; previously 2769 after the W1-D + W1-C + W1-B integration; previously 2710 after the WP-18 merge `9a76eb8`; previously 2698 after the WP-17 merge `557b2ac`; previously 2688 after the WP-15 merge `d3316aa`; previously 2679 on `native-l5-19` after the WP-16 merge `38a830d`; previously 2671 on `native-0.9-staged` after the WP-14 gate-test merge `54b172e`); in-build suite 2932/25 passed (0.14 build `native-20261017T115850Z-1ebb48b7`); previously 2927/25 (0.13 build `native-20261016T190005Z-b3139b30`); previously 2925/25 (superseded 0.13 build `native-20261016T181516Z-b8ae88de`); previously 2910/25 (0.12 build `native-20261016T163910Z-d047f2d2`); previously 2710/25 (0.11 build `native-20261012T092729Z-2d8aaf12`); previously 2698/25 (0.11 build `native-20261011T182033Z-f3317337`); previously 2671/25 (0.10 build `native-20261011T121914Z-bfc5fc11`) |
| Feature matrix | **42/42 covered** (100% feature-weighted, 7475/7475 action-weighted; run `w4b4-case30-20261020081722Z`; previously 7446/7446, run `w4-case31-20261019061339`; previously 7426/7426, run `w3e-case24-20261018051230`; previously 7416/7416, run `w3d-case22-20261018040510`; previously 7413/7413, run `w3b-case21-20261018023823Z`; previously 7411/7411, run `w3-case23-20261018012531Z`) — `gap_inventory/feature-coverage.json` |
| AP-11 manifest | 30 tables, 6143 expected actions, 0 confirmed, all consistency gates `all_ok` (run `w4b4-case30-20261020081722Z`; previously 27 tables / 6119 actions, previously 24 tables / 6100 actions, previously 23 tables / 6092 actions) — `gap_inventory/ap11-campaign.json` |
| Latest verified build | `native-20261127T153032Z-826c36d0` (0.52.5)
via `scripts/Build-Native.ps1` from `main` @ `1595bae`
(2026-11-27): in-build suite 5,271 OK / 36 expected skips,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate; both ZIPs (`CT2Trainer-0.52.5-source.zip` sha256
`3389b89b880642fc7f972cce03337f15361e24dd07fc9aff2f95d90eef2b7cec`,
14,829,450 bytes,
`CT2Trainer-0.52.5-windows-portable.zip` sha256
`644883c867554633f037d3a4bec35bf3a760d31c266262eefb7490751ad8d1f5`,
49,960,185 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `204e3a8f`,
17,077,588 bytes) next to the converter, the payload
inventory and the source ZIP. 0.52.5 ships the Great Circle
scan-abort fix (the scan paths abort on the first transient
read - the `retry_transient` opt-out in the `memory.py` scan
loops) + the widened scan forensics (`rearm-scan-start` +
`scan_transient_abort` / `bytes_scanned`, the named
`scan-transient-abort` event) + the widened 0.33 baseline
replay proof (the git-tracked diff at
`documentation/evidence/gc-0525-baseline-033/`, TOTAL
DIFFERENCES: 0 vs 0.41 and vs main); field confirmation
pending: the WER dumps + the 0.31-vs-0.52.5 A/B run; see
the 0.52.5 Great Circle case ledger section above; the build ran unsigned
by default (`code_signing` report: signed false /
not-configured - no certificate on this machine, the signed
path activates with a user-supplied trusted-CA PFX).
Superseded 0.52.4 build: `native-20261126T125152Z-c8a75b03`
(0.52.4) via `scripts/Build-Native.ps1` from `main` @
`7585cc8` (2026-11-26): in-build suite 5,255 OK / 36 expected
skips, `ce_inputs: []`; both ZIPs
(`CT2Trainer-0.52.4-source.zip` sha256
`6438cf8138af3fde79bc9123bf4a6a1031cbcde8d621a3c387506b45690960d4`,
14,819,531 bytes,
`CT2Trainer-0.52.4-windows-portable.zip` sha256
`d083ba7ec55f8c124ab91a947dbc1dfb1e2c5a643f7a417dce9f2d5d76771420`,
49,952,762 bytes; the frozen `CT2Trainer-Master.exe` sha256
`5181c505`, 17,076,611 bytes) - the Great Circle crash
re-analysis + forensics instrumentation (the `entry-applied`
+ rearm timing / scan-range events, the +5 tests, the
git-tracked replay proof at
`documentation/evidence/gc-0524-replay/`). Superseded 0.52.3 build: `native-20261126T030208Z-a082e323`
(0.52.3) via `scripts/Build-Native.ps1` from `main` @
`421d7c7` (2026-11-26): in-build suite 5,250 OK / 36 expected
skips, `ce_inputs: []`; both ZIPs
(`CT2Trainer-0.52.3-source.zip` sha256
`d9643b3c847b6b109ddb2f924df9200e80594082775be5b3092fa2351815a7c5`,
14,814,477 bytes, `CT2Trainer-0.52.3-windows-portable.zip`
sha256 `0ea6e59e38e62bbab4da87c348a957b41867c453809623f335bb98f6eb3e50d8`,
49,951,182 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `74e1548a`, 17,076,637 bytes)
next to the converter; see the 0.52.3 release build record in
the ledger above.
Superseded 0.52.2 build: `native-20261124T033652Z-1da5b40e` (0.52.2)
via `scripts/Build-Native.ps1` from `main` @ `cbbd386`
(2026-11-24): in-build suite 5,235 OK / 36 expected skips,
`ce_inputs: []`; both ZIPs (`CT2Trainer-0.52.2-source.zip`
sha256 `e372b142f40a026826212ce7f40e30ef5906a0e590dc116e4680db86b167757a`,
14,809,824 bytes, `CT2Trainer-0.52.2-windows-portable.zip` sha256
`219db7e96b84958158ce1a26dd817393b3f887897969e381b2cdefbfea369727`,
49,942,786 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `74550f1f`, 17,072,404 bytes)
next to the converter; see the 0.52.2 release build record in
the ledger above.
Superseded 0.52.1 build: `native-20261115T181026Z-00f5dfe8` (0.52.1)
via `scripts/Build-Native.ps1` from `main` @ `dc138e0`
(2026-11-15): in-build suite 5,203 OK / 36 expected skips,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate; both ZIPs (`CT2Trainer-0.52.1-source.zip` sha256
`c65883bf5a5161a0e4846ba4ed9a5c1725678ec363b94728f4d1dbbe603723a6`,
14,763,924 bytes,
`CT2Trainer-0.52.1-windows-portable.zip` sha256
`35b43cc56da28fc29b7663ee3efb61a953f4b085496176b21016365a1f26056e`,
49,918,368 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `bd0388cb`,
17,074,203 bytes) next to the converter, the payload
inventory and the source ZIP. 0.52.1 ships the global-gate
frozen-trainer launcher pair + the string-fixture re-pin +
the release allowlist fix (the
`--global-fixture-target`/`--global-fixture-report` pair in
`launcher.py` + the 6-test
`tests/test_native_global_launcher.py`; the global gate CTs +
the `tests/windows/global_fixture` directory join the source
ZIP allowlist; the string re-pin run
`native-string-fixture-20261115T174324Z-45f4` with both string
gates re-verified 14/14 in the source runtime; and the
frozen re-runs of the string (x64 + x86), x86 debug-hook,
hook + Lua-record and global (x64 + x86) gates at the
release cut on the 0.52.1 template stub - all seven frozen
trainers passed with `frozen_runtime: true`; see the 0.52.1
ledger section below; the build ran unsigned by
default - no certificate on this machine, the signed path
activates with a user-supplied trusted-CA PFX).
Superseded 0.52 build: `native-20261115T070952Z-14405931` (0.52)
via `scripts/Build-Native.ps1` from `main` @ `26e6ebc`
(2026-11-15): in-build suite 5,197 OK / 36 expected skips,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate; both ZIPs (`CT2Trainer-0.52-source.zip` sha256
`4ab1445befb795a40387d6ab69b0bf7b5f333b73cd62d2769b3083cab6969a7b`,
14,729,777 bytes,
`CT2Trainer-0.52-windows-portable.zip` sha256
`2009c3f1a959766ab793c6b6b57d89dcfb27143b4b1a8c03b78665d450fbd2cf`,
49,899,983 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `29f99e7a`,
17,072,825 bytes) next to the converter, the payload
inventory and the source ZIP. 0.52 ships the owned luacall
binding + the Windows scan-fixture lane (the production
`luacall_binding_factory` behind the engine's
`_require_luacall_binding` gate, wired at the trainer /
Master / scan-gate construction sites, engine default stays
fail-closed; the scan fixture re-pin run
`native-scan-fixture-20261115T043627Z-cfea6da9` + the owned
process/nth scan gate verified in the source runtime and the
frozen scan gate re-run at the release cut on the 0.52
template - both the x64 and x86 reports
`ct2trainer-owned-scan/v1` passed, 8/8 checks each; see the
0.52 ledger sections above; the build ran unsigned by
default - no certificate on this machine, the signed path
activates with a user-supplied trusted-CA PFX).
Superseded 0.51 build: `native-20261115T023110Z-4ed2835e`
(0.51) via `scripts/Build-Native.ps1` from `main` @
`35542f4` (2026-11-15): in-build suite 5,184 OK / 36 expected
skips, `ce_inputs: []`, `runtime_unverified` deliberately kept
per gate; both ZIPs (`CT2Trainer-0.51-source.zip` sha256
`a1cc1b3eb33aca8ff7a041d999f5714a84aec238e782f396f5e6eb7385d4f525`,
14,717,423 bytes,
`CT2Trainer-0.51-windows-portable.zip` sha256
`53923298adf229d526995274c98f3bd7476d124ca2d0fc13577392571395a675`,
49,894,393 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `1dff59f0`,
17,071,049 bytes) next to the converter, the payload
inventory and the source ZIP. 0.51 ships the post-0.50
residual-census ratification lane (the five remaining
unrated residual classes of the 193-row census pinned as
blocked by design with counter-proofs, see the 0.51 ledger
section below; the build ran unsigned by default - no
certificate on this machine, the signed path activates with
a user-supplied trusted-CA PFX).
Superseded 0.50 build: `native-20261114T223759Z-086989d6`
(0.50) via `scripts/Build-Native.ps1` from `main` @
`4f747ce` (2026-11-14): in-build suite 5,171 OK / 36
expected skips, `ce_inputs: []`, `runtime_unverified`
deliberately kept per gate; both ZIPs
(`CT2Trainer-0.50-source.zip` sha256
`79c841e9bd7978fdc954a783f7f6989b79d82da9d10a95c35e66a20b7ee6520b`,
14,709,622 bytes,
`CT2Trainer-0.50-windows-portable.zip` sha256
`fc89315877b0c60b53db8bde568e0c751002f0912e9ad1726f6373eb50f59187`,
49,891,552 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `417708d9`,
17,071,577 bytes) next to the converter, the payload
inventory and the source ZIP. 0.50 ships the Provider-21
parity lane (the CE 7.5 comment-to-EOF + shared-globalalloc
keep-first parity fixes + the 17-row ratification, see the
0.50 ledger section below; the build ran unsigned by
default - no certificate on this machine, the signed path
activates with a user-supplied trusted-CA PFX).
Superseded 0.49 build:
| Latest verified build | `native-20261114T184922Z-4b721a9e` (0.49)
via `scripts/Build-Native.ps1` from `main` @ `20c63c1`
(2026-11-14): in-build suite 5,155 OK / 36 expected skips,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate; both ZIPs (`CT2Trainer-0.49-source.zip` sha256
`e2adfb4d6153d0293e1be70e43d15f71a5b8ecd6889b7ecb74ec79cc9179ce24`,
14,699,553 bytes,
`CT2Trainer-0.49-windows-portable.zip` sha256
`4139bf2079f11ca7fba8c41b1d0c1bd201d146abdd3f8171bbafa18a7a931675`,
49,888,023 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `d3ada53a`,
17,070,681 bytes) next to the converter, the payload
inventory and the source ZIP. 0.49 ships the FO4 Player
Editor shape-3 dynamic-variable Lua symbol provider + the
remaining class-d user-symbol import ratification (see the
0.49 ledger section below; the build ran unsigned by
default - no certificate on this machine, the signed path
activates with a user-supplied trusted-CA PFX).
Superseded 0.48 build:
| Latest verified build | `native-20261114T133842Z-8ee6999f` (0.48)
via `scripts/Build-Native.ps1` from `main` @ `5d467dc`
(2026-11-14): in-build suite 5,127 OK / 36 expected skips,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate; both ZIPs (`CT2Trainer-0.48-source.zip` sha256
`feb962e5628027f1ee79acbc16cb10a4dfe36ef5a3de7f4cf4f3681d9cc37f0b`,
14,682,168 bytes,
`CT2Trainer-0.48-windows-portable.zip` sha256
`352069d184e93f19f6ec56ce9236bedc168b09e66da7c3ac2af15b13615d3a85`,
49,879,644 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `9843d6dc`,
17,066,255 bytes) next to the converter, the payload
inventory and the source ZIP. 0.48 ships the CE 7.5
trailing-offset parity (see the 0.48 ledger section
below; the build ran unsigned by default - no
certificate on this machine, the signed path activates
with a user-supplied trusted-CA PFX). Superseded 0.47 build:
| Latest verified build | `native-20261114T011046Z-ee5cecee` (0.47)
via `scripts/Build-Native.ps1` from `main` @ `6e1940e`
(2026-11-14): in-build suite 5,108 OK / 36 expected skips,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate; both ZIPs (`CT2Trainer-0.47-source.zip` sha256
`436a330aeceb70a51c2fc5585085a133b25ea6f05aedcdfa25353aa9042d436d`,
14,675,788 bytes,
`CT2Trainer-0.47-windows-portable.zip` sha256
`146ee9cd99a12865779ba1daff9e66fa0855be20a7a847d0bd47a513e74bc3a5`,
49,879,105 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `a770f968`,
17,066,832 bytes) next to the converter, the payload
inventory and the source ZIP. 0.47 ships the optional code
signing for the frozen and generated trainer executables
(Smart App Control handling, see the 0.47 ledger section
below; this build ran unsigned by default - no certificate
on this machine, the signed path activates with a
user-supplied trusted-CA PFX). Superseded 0.46 build:
`native-20261113T185658Z-e543af1a` (0.46)
via `scripts/Build-Native.ps1` from `main` @ `b348184`
(2026-11-13): in-build suite 5,071 OK / 36 expected skips,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate; both ZIPs (`CT2Trainer-0.46-source.zip` sha256
`c49323d56d8feab0652f676d86a739fb6204cff6ddeed8e4b326e43020ee4d62`,
14,661,247 bytes,
`CT2Trainer-0.46-windows-portable.zip` sha256
`1b130db71508e42b98c4127ebcec766bc79cd65aabdd563ed59d4b058bfc9fe9`,
49,857,331 bytes); the portable ZIP carries the frozen
`CT2Trainer-Master.exe` (sha256 `18306034`,
17,069,499 bytes) next to the converter, the payload
inventory and the source ZIP. 0.46 ships the AA
extended-register `l` alias + `dqword` size-keyword parity
(see the 0.46 ledger section below). Superseded 0.45 build:
`native-20261113T144426Z-572d5b30` (0.45)
via `scripts/Build-Native.ps1` from `main` @ `58d6c8f` (2026-11-13): in-build suite 5,062 OK / 36 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.45-source.zip` sha256 `3bdd783359623d273de15e90f4f0acc524d3ecbda64f925c3cf59de9d4e27416`, 14,657,388 bytes, `CT2Trainer-0.45-windows-portable.zip` sha256 `58bac73098b219e3049668b55877e8a3e4fd758e6e1917b058da128e416eb4e2`, 49,854,120 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `f882add6`, 17,069,125 bytes) next to the converter, the payload inventory and the source ZIP. 0.45 ships the per-session hotkey switch (MT-34) + the trainer-tick-sound field fix (see the 0.45 ledger section below). Superseded 0.44 build: `native-20261112T233337Z-1dc678c6` (0.44) via `scripts/Build-Native.ps1` from `main` @ `ab11893` (2026-11-13): in-build suite 5,049 OK / 36 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.44-source.zip` sha256 `026886a700282a56c40568f30d2a4ebc57d6390a59cd59c42fd3f7f5dc8d49ff`, 14,648,668 bytes, `CT2Trainer-0.44-windows-portable.zip` sha256 `656bf7106fd86a5a21532cf476b91f82cfafe2287ef5bf3d3ba41b6d2d9d6f36`, 49,885,729 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `02e4731e`, 17,084,284 bytes) next to the converter, the payload inventory and the source ZIP. 0.44 ships the deferred compatibility-lane cycle (Lane C `BaseAddress` import proof, Lane A dynamic Lua symbol registration, Lane B nested relative-address staging) closing all three lead cases of the 537-blocked census (see the 0.44 ledger section below). Superseded 0.43 build: `native-20261111T184600Z-3bf9d8aa` (0.43) via `scripts/Build-Native.ps1` from `main` @ `0df2607` (2026-11-11): in-build suite 5,011 OK / 36 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.43-source.zip` sha256 `c0011d10a5a60b78067b0cdd1a622a134088fee325ac4d544efd3ec8101438ca`, 14,617,762 bytes, `CT2Trainer-0.43-windows-portable.zip` sha256 `dc7a4062b56be99ea887a77ffd23e7c2c1ff38935e471d7f124ed4d775a022e9`, 49,849,139 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `4846d756`, 17,072,494 bytes) next to the converter, the payload inventory and the source ZIP. 0.43 ships the Master Trainer minimize-to-tray + window-geometry persistence (MT-32/MT-33) and the TGC field fix (transient target-memory reads no longer block the engine) (see the 0.43 ledger section below). Superseded 0.42 build: `native-20261111T044023Z-04112d15` (0.42) via `scripts/Build-Native.ps1` from `main` @ `377f760` (2026-11-11): in-build suite 4,926 OK / 35 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.42-source.zip` sha256 `f44d248303b302b8621e80efc7c6faff476d0f27887b729546bf42c639839415`, 14,589,013 bytes, `CT2Trainer-0.42-windows-portable.zip` sha256 `305832ddc03487542c9a889e150b96f45c1576fa5e56819276da54b9388a5c40`, 49,821,481 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `35389c76`, 17,051,026 bytes) next to the converter, the payload inventory and the source ZIP. 0.42 ships the CE 7.5 cleanup parity (unowned cleanup names are a silent no-op, recorded in `unowned_cleanup_dropped`; live cross-record names keep the named handover refusal) and the API-export registry extension (`sleep` / `showwindow`) (see the 0.42 ledger section below). Superseded 0.41 build: `native-20261110T210856Z-5811040c` (0.41) via `scripts/Build-Native.ps1` from `main` @ `c724a7e` (2026-11-10): in-build suite 4,917 OK / 35 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.41-source.zip` sha256 `05ef6cabca08adcca8a084722581b7d553966e480e28274a4a72f4b31b9c1964`, 14,580,191 bytes, `CT2Trainer-0.41-windows-portable.zip` sha256 `533bee676d0ed5c487741cb4919af8f4370f2bee1c5c26181ed5f3f0c3753a77`, 49,814,303 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `ce07c42c`, 17,049,435 bytes) next to the converter, the payload inventory and the source ZIP. 0.41 ships the AA typed-constant package (the CE `StrToQWordEx` contract) and the digit-leading-label CE 7.5 parity fix (see the 0.41 ledger section below). Superseded 0.40 build: `native-20261110T093203Z-82c49872` (0.40) via `scripts/Build-Native.ps1` from `main` @ `e611e9e` (2026-11-10): in-build suite 4,879 OK / 35 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.40-source.zip` sha256 `46ad5dd9f9adc872e320dd4aec2362e007020ae879bba0cc8fe0621e44c34c40`, 14,569,029 bytes, `CT2Trainer-0.40-windows-portable.zip` sha256 `5075586c7b0f3251749c8e3e60ec0db7fea251db39190b59b63273a4e9b10bd6`, 49,809,535 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `52f6da1c`, 17,048,910 bytes) next to the converter, the payload inventory and the source ZIP. 0.40 ships the Master Trainer process identification in picker + details (MT-31) and the bounded zero-transfer transient-write retry in `memory.py` (see the 0.40 ledger section below). Superseded 0.39 build: `native-20261110T051241Z-57bf7d47` (0.39) via `scripts/Build-Native.ps1` from `main` @ `17a22f7` (2026-11-10): in-build suite 4,833 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.39-source.zip` sha256 `14163e7475477c177be339d06fd5ba7b9a7016667405669b084faed25035a923`, 14,549,960 bytes, `CT2Trainer-0.39-windows-portable.zip` sha256 `7d5d7903f1be5df0eac0f1067d5c2ca596321a41ea37381e033e5deb175ec8b6`, 49,800,752 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `e0db5b2e`, 17,042,819 bytes) next to the converter, the payload inventory and the source ZIP. 0.39 ships the Master Trainer per-table auto-load policy (MT-29), the state folder / debug log quick access (MT-30) and the bounded transient-read retry in `memory.py` (see the 0.39 ledger section below). Superseded 0.38 build: `native-20261109T211151Z-03e89050` (0.38) via `scripts/Build-Native.ps1` from `main` @ `da1e68f` (2026-11-09): in-build suite 4,760 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.38-source.zip` sha256 `e2b466adc7abfb191bbd2b50f8304739a1e82cbf487099d4ecd6fd77cc3f3d0c`, 14,521,497 bytes, `CT2Trainer-0.38-windows-portable.zip` sha256 `df5ccfa373c8f5deb6be85f36e75941a1c0b3a9f13afae23c03f1644f9290fc4`, 49,781,948 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `5d2cc554`, 17,026,316 bytes) next to the converter, the payload inventory and the source ZIP. 0.38 ships the --force forced start for the documented SteamOS state-lock dead end (see the 0.38 ledger section below). Superseded 0.37 build: `native-20261109T154005Z-4ad8e339` (0.37) via `scripts/Build-Native.ps1` from `main` @ `27dbf0d` (2026-11-09): in-build suite 4,733 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.37-source.zip` sha256 `a49bdd7d738de9551a1d971430ed9f7b0a212ec0d4a2afd8667e1f87ec61d301`, 14,506,715 bytes, `CT2Trainer-0.37-windows-portable.zip` sha256 `5cdb23b24c0757cb047ddd72ae673614fc6bccee960747079849fe325785c3ce`, 49,762,223 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `c2a1a694`, 17,017,090 bytes) next to the converter, the payload inventory and the source ZIP. 0.37 ships the Master Trainer per-table process binding persistence (MT-28; see the 0.37 ledger section below). Superseded 0.36 build: `native-20261109T114726Z-15c3d9ab` (0.36) via `scripts/Build-Native.ps1` from `main` @ `d071884` (2026-11-09): in-build suite 4,665 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.36-source.zip` sha256 `79464f02cd71492763656ca0ff3283a240c3579b9f52df3bcc18857dabb3d1be`, 14,490,858 bytes, `CT2Trainer-0.36-windows-portable.zip` sha256 `089fc92b0c5758ba758fdc88bb92e11d8e3b3e36c28d04231f27b3eeaecceac0`, 49,751,886 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `07ebef31`, 17,006,463 bytes) next to the converter, the payload inventory and the source ZIP. 0.36 ships the Master Trainer multi-column trainer grid (MT-21; see the 0.36 ledger section below). Superseded 0.35 build: `native-20261109T054146Z-c5f18494` (0.35) via `scripts/Build-Native.ps1` from `main` @ `65d8fbe` (2026-11-09): in-build suite 4,610 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.35-source.zip` sha256 `575ee8ad6f0864bd8ff39f3ae547bb629d5c128938cff792e9c4fb7362fbcdac`, 14,474,384 bytes, `CT2Trainer-0.35-windows-portable.zip` sha256 `488d7453ca0433f843c1e46a2241142347aa2ee41390ed334d6068ed30e42d34`, 49,737,899 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `0c53908c`, 16,999,124 bytes) next to the converter, the payload inventory and the source ZIP. 0.35 ships the Master Trainer per-table notes / tags (MT-27; see the 0.35 ledger section below). Superseded 0.34 build: `native-20261109T024143Z-a5457911` (0.34) via `scripts/Build-Native.ps1` from `main` @ `dc00343` (2026-11-09): in-build suite 4,543 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.34-source.zip` sha256 `0d0a0849a90171f64eaf5b55ec06ec1d9117d02d5330895dcb4279e26f73b0f5`, 14,455,170 bytes, `CT2Trainer-0.34-windows-portable.zip` sha256 `ade1ecc520ddbeaf6886e1b195fc6e2886a5f9cbeaa64b15f9ac5679420f5054`, 49,719,386 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `606ea228`, 16,983,514 bytes) next to the converter, the payload inventory and the source ZIP. 0.34 ships the Master Trainer multi-root table index (MT-26; see the 0.34 ledger section below). Superseded 0.33 build: `native-20261108T200230Z-b0167049` (0.33) via `scripts/Build-Native.ps1` from `main` @ `6e71739` (2026-11-08): in-build suite 4,499 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.33-source.zip` sha256 `4528d1d0f2ee269fb2ee7ec470d9e9711b3c284bffe6cf582f7dafa7431756f2`, 14,433,388 bytes, `CT2Trainer-0.33-windows-portable.zip` sha256 `5e0244791b6f31a2e2219d5c33541c978ca4c0d399c8e7a234cb0c16e8ccb3d7`, 49,703,149 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `59961d51`, 16,968,879 bytes) next to the converter, the payload inventory and the source ZIP. 0.33 ships the Master Trainer table folder auto-rescan (MT-25; see the 0.33 ledger section below). Superseded 0.32 build: `native-20261108T100731Z-a1d311e5` (0.32) via `scripts/Build-Native.ps1` from `main` @ `bfcc3a3` (2026-11-08): in-build suite 4,483 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.32-source.zip` sha256 `f6cae57590d083e37308bc4a03b1046b8186617bdb0f98c88c9bc324404493d9`, 14,426,224 bytes, `CT2Trainer-0.32-windows-portable.zip` sha256 `3a7980ba04f60f7cb93edce3cf5c723ba609ff55a00b1f866079101d3b7bc986`, 49,699,633 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `6dc34408`, 16,966,114 bytes) next to the converter, the payload inventory and the source ZIP. 0.32 ships the Master Trainer per-table entry count + blocked count (MT-24; see the 0.32 ledger section below). Superseded 0.31 build: `native-20261105T080853Z-2e7f50a5` (0.31) via `scripts/Build-Native.ps1` from `main` @ `2def12f` (2026-11-05): in-build suite 4,414 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.31-source.zip` sha256 `3bab9648208f6ed4cbafa919991cab19c7921597ac2075c5c8b964e17258c0f9`, 14,398,817 bytes, `CT2Trainer-0.31-windows-portable.zip` sha256 `df5581ec5e8b0c0b99abdf35b914f08ec138b4470234b48c615304419a970839`, 49,679,202 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `811c0f85`, 16,948,380 bytes) next to the converter, the payload inventory and the source ZIP. 0.31 ships the Master Trainer per-table live status + color coding + status filter (MT-23; see the 0.31 ledger section below). Superseded 0.30 build: `native-20261104T131114Z-11522f68` (0.30) via `scripts/Build-Native.ps1` from `main` @ `2fbca94` (2026-11-04): in-build suite 4,386 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.30-source.zip` sha256 `091b379c132e277c19f519705dcccc4c0817e8e7e614e5baf2f14bbe3fe414a3`, 14,387,690 bytes, `CT2Trainer-0.30-windows-portable.zip` sha256 `f4476bb08e3e65e6db9cd35bfe7a72408a555b8525bd6a10f8b794f943083d54`, 49,669,933 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `9d0a525a`, 16,940,058 bytes) next to the converter, the payload inventory and the source ZIP. 0.30 ships the Master Trainer table details + live load-gate preview (MT-22; see the 0.30 ledger section below). Superseded 0.29 build: `native-20261104T094808Z-50af0517` (0.29) via `scripts/Build-Native.ps1` from `main` @ `de3e4ff` (2026-11-04): in-build suite 4,370 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.29-source.zip` sha256 `2f5ce6e446f8d9885cd653580b5e194a2a0fc524eba7b5f684fe1f1a0e1da3d4`, 14,378,934 bytes, `CT2Trainer-0.29-windows-portable.zip` sha256 `98c63c368bc2cccd68335e9db94a3b897abbbb815730c97912e3068805fad226`, 49,667,528 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `88e6ee99`, 16,937,063 bytes) next to the converter, the payload inventory and the source ZIP. 0.29 ships the Master Trainer UI/UX revamp (MT-19 trainer-focus mode + MT-20 discoverability; see the 0.29 ledger section below). Superseded 0.28 build: `native-20261103T161621Z-ea8fde2f` (0.28) via `scripts/Build-Native.ps1` from `main` @ `d7f4cf0` (2026-11-03): in-build suite 4,357 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.28-source.zip` sha256 `13f4b2222a83f9e4588d388b4120beaf8018a091a05364029ae2a950c0dabb1a`, 14,363,765 bytes, `CT2Trainer-0.28-windows-portable.zip` sha256 `d656835a69ece75ff6adaa5ce766385327fb9ec08d89837ad772425dafe91ce3`, 49,658,473 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `c12dcea5`, 16,929,732 bytes) next to the converter, the payload inventory and the source ZIP. 0.28 ships the Master Trainer pinned/favorite tables MT-18 (`master-settings.json` schema 4 -> 5: `pinned_tables`; see the 0.28 ledger section below). Superseded 0.27 build: `native-20261103T145543Z-b29b3688` (0.27) via `scripts/Build-Native.ps1` from `main` @ `8aa0815` (2026-11-03): in-build suite 4,342 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.27-source.zip` sha256 `264b42d6c42dac1bb434c1d0591e82ac0bec69e61e1a1c75047c6aa58126f40e`, 14,357,294 bytes, `CT2Trainer-0.27-windows-portable.zip` sha256 `bfcf2abc885122dfa8653fcfd0046323e7112f59c0850958688e36e014ebc135`, 49,654,613 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `9762c8bd`, 16,929,639 bytes) next to the converter, the payload inventory and the source ZIP. 0.27 ships the Master Trainer waiting-view settings persistence MT-16 (`master-settings.json` schema 3 -> 4: `view_filter` / `view_sort` / `view_mode`) and the process-grouped waiting view MT-17 (see the 0.27 ledger section below). Superseded 0.26 build: `native-20261103T112811Z-59a6b3d5` (0.26) via `scripts/Build-Native.ps1` from `main` @ `c114ec2` (2026-11-03): in-build suite 4,320 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.26-source.zip` sha256 `3d62f80cdfb95d8439d4a2f2150002976795faad313fa75d47aeb4fb92bb49bd`, 14,348,462 bytes, `CT2Trainer-0.26-windows-portable.zip` sha256 `49be1d286999ed175737edb073c5ab83533c40cccc7e636685a256a0b07004b3`, 49,653,968 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `895f937e`, 16,925,677 bytes) next to the converter, the payload inventory and the source ZIP. 0.26 ships the Master Trainer waiting-view usability MT-13/14/15 (search/filter/sort, keyboard load flow, rolling recent tables + Size/Modified/Last-used columns) and the live-target takeover field fix (see the 0.26 ledger section below). Superseded 0.25 build: `native-20261103T062439Z-f4c16be9` (0.25) via `scripts/Build-Native.ps1` from `main` @ `a861bfb` (2026-11-03): in-build suite 4,259 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.25-source.zip` sha256 `64f8c3082cff50687b1962234c17a82e2a2f0c19eb1112ece06a0a25132f35be`, 14,324,774 bytes, `CT2Trainer-0.25-windows-portable.zip` sha256 `774266f7e2c9dc69f4d8cfc963309b9907442ec6b5343ff629b9e30c04049653`, 49,633,196 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `8736f73e`, 16,912,561 bytes) next to the converter, the payload inventory and the source ZIP. 0.25 ships the Master Trainer user control MT-10/11/12 (explicit table load, process picker + persisted attach mode, detach/user attach), the online feature evaluation record, the Tcl test-harness hardening and the in-build reliability fix (see the 0.25 ledger section below). Superseded 0.24 build: `native-20261102T102029Z-fe358e35` (0.24) via `scripts/Build-Native.ps1` from `main` @ `a2777ed` (2026-11-02): in-build suite 4,193 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs (`CT2Trainer-0.24-source.zip` sha256 `dfdd8cfcca90a2789bf544d8f8de4e34941067feeb2b32ce8d550f98e5bc4eb6`, 14,298,696 bytes, `CT2Trainer-0.24-windows-portable.zip` sha256 `12262cf16e906c3811ade0a8c582b7a1057c834a3110aff004dfd13b3067e7ab`, 49,618,009 bytes); the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `5f3a6640`, 16,896,995 bytes) next to the converter, the payload inventory and the source ZIP. 0.24 ships the trainer tick sounds (see the 0.24 ledger section below). Superseded 0.23 build: `native-20261101T145310Z-a160bae4` (0.23) via `scripts/Build-Native.ps1` from `main` @ `6e3ec98` (2026-11-01): both ZIPs (`CT2Trainer-0.23-source.zip` sha256 `3360cab0`, `CT2Trainer-0.23-windows-portable.zip` sha256 `eec023ba`), in-build suite 4176 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; the source ZIP carries the `master_trainer` subpackage incl. `table_gate.py`, the MT-9 test file, the placeholder-heading + SC2 hotkey-bridge field-fix test files and the final 0.23 changelog entry; the portable ZIP carries the frozen `CT2Trainer-Master.exe` (sha256 `e5822f68`, 16,895,048 bytes) next to the converter. 0.23 is the Master Trainer roadmap release incl. the MT-9 load gate + the same-day field fixes (see the 0.23 ledger sections below). Superseded 0.22 build: `native-20261101T075049Z-f32c112d` (0.22) via `scripts/Build-Native.ps1` from `main` @ `2b24a1c` (2026-11-01): both ZIPs (`CT2Trainer-0.22-source.zip` sha256 `c5db1b92`, `CT2Trainer-0.22-windows-portable.zip` sha256 `f89cd022`), in-build suite 4061 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; the source ZIP carries the re-arm tests (`tests/test_native_rearm.py`) and the 0.22 changelog entry; both ZIPs carry the changelog with the 0.22 + 0.21 + 0.20.1 + 0.20 entries. 0.22 is the FO4 field-fix cycle release (see the 0.22 field-cycle section below). Superseded 0.21 build: `native-20261031T211046Z-14707e12` (0.21) via `scripts/Build-Native.ps1` from `main` @ `9a725a8` (2026-10-31): both ZIPs (`CT2Trainer-0.21-source.zip` sha256 `9dacb409`, `CT2Trainer-0.21-windows-portable.zip` sha256 `0701d507`), in-build suite 4044 OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; the source ZIP carries the `master_trainer` subpackage (code + in-package docs), all 4 master test files and the `Master_Trainer` icon assets; both ZIPs carry the changelog with the 0.21 + 0.20.1 + 0.20 + 0.19 entries. 0.21 is the RT-5-complete + Master Trainer feature release (see the 0.21 ledger sections below). Superseded 0.20.1 build: `native-20261031T104114Z-d64ae4c2` (0.20.1) via `scripts/Build-Native.ps1` from `main` @ `080128c` (2026-10-31): both ZIPs (`CT2Trainer-0.20.1-source.zip` sha256 `d6ced6ee`, `CT2Trainer-0.20.1-windows-portable.zip` sha256 `c8f022b1`), in-build suite 3854 OK / 26 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.20.1 + 0.20 + 0.19 entries. 0.20.1 is the release-content re-cut of the 0.20 branding-icon release (only the 0.20 changelog suite line corrected to the verified in-build numbers + the `blocked-catalog-020-icons` remeasure cited; no code or asset changes). Superseded 0.20 build: `native-20261030T184820Z-b9d6dc07` (0.20) via `scripts/Build-Native.ps1` from `main` @ `6298803` (2026-10-30): both ZIPs (`CT2Trainer-0.20-source.zip` sha256 `9ca6dca6`, `CT2Trainer-0.20-windows-portable.zip` sha256 `bddaed80`), in-build suite 3854 OK / 26 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.20 + 0.19 + 0.18 entries. 0.20 ships the user-provided branding icons (`CT2Trainer_Generator` set on the tool EXE - PyInstaller `--icon` + `window_icon_path("converter")`; `Standalone_Trainer` set embedded in the `CT2Trainer-Template` stub so every generated trainer carries it - `window_icon_path("trainer")`; 1024x1024 PNG masters committed, multi-size ICOs (16-256 px, 32 bpp) rebuilt by the rewritten `tools/create_icons.py`, `tests/test_native_icons.py` +4; the build source inputs carry the new icon hashes byte-identical to the committed assets, and PE icon-resource extraction confirms both frozen EXEs carry the new icons with the largest embedded blob byte-identical to the committed ICO's 256-px entry). Superseded 0.19 build: `native-20261030T121918Z-c72dbb38` (0.19) via `scripts/Build-Native.ps1` from `main` @ `fbe626f` (2026-10-30): both ZIPs (`CT2Trainer-0.19-source.zip` sha256 `3eaa6a98`, `CT2Trainer-0.19-windows-portable.zip` sha256 `a440051c`), in-build suite 3850 OK / 26 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.19 + 0.18 + 0.17 entries. 0.19 ships the field-fix cycle (Sinking City 2: hotkey-bridge AV fix + value-read observability; `describe` CLI; South of Midnight: staged-options support - two-level cascade proof, staged-pending tap guard, moAlwaysHideChildren pass-through + row suppression; +24 tests) on top of the 0.18 content. Superseded 0.18 build: `native-20261028T131208Z-55922918` (0.18) via `scripts/Build-Native.ps1` from `main` @ `70c5a61` (2026-10-28): both ZIPs (`CT2Trainer-0.18-source.zip` sha256 `3d8612ed`, `CT2Trainer-0.18-windows-portable.zip` sha256 `9e4080e0`), in-build suite 3767 OK / 25 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.18 + 0.17 + 0.16.4 + 0.16.3 + 0.16.2 + 0.16.1 + 0.16 + 0.15 + 0.14 entries. 0.18 ships the trainer UI row-details window (right-click / long-press on a row offers "Row details" leading the context menu - one read-only window with the raw script source, the plain-language assessment and the concrete actions per entry; new pure builders `entry_actions` / `row_details` / `lua_apis_used` in `ui_script_view.py`, `tests/test_native_ui_row_details.py` +22) on top of the 0.17 content. Superseded 0.17 build: `native-20261027T094839Z-ec6c6f55` (0.17) via `scripts/Build-Native.ps1` from `main` @ `ee41630` (2026-10-27): both ZIPs (`CT2Trainer-0.17-source.zip` sha256 `08af7d40`, `CT2Trainer-0.17-windows-portable.zip` sha256 `ee6ad2ec`), in-build suite 3692 OK / 25 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.17 + 0.16.4 + 0.16.3 + 0.16.2 + 0.16.1 + 0.16 + 0.15 + 0.14 entries. 0.17 ships the RT-4.2 runtime provider model (last RT-4 package; catalog remeasure `blocked-catalog-rt42-main`: 1,351 -> 1,053 blocked of 117,634, 298 rows unblocked, zero newly blocked, 28 reason-only changes) plus the RT-4.3 address-expression & identifier-dialect merge, the RT-4.5 and RT-4.6 merges, the trainer UI Scripts view and row context menu, and the RT-5 item G / F gate ratifications on top of the 0.16.4 content. Superseded 0.16.4 build: `native-20261024T003853Z-a8cf04fc` (0.16.4) via `scripts/Build-Native.ps1` from `main` @ `988ff8e` (2026-10-24): both ZIPs (`CT2Trainer-0.16.4-source.zip` sha256 `87e1f448`, `CT2Trainer-0.16.4-windows-portable.zip` sha256 `ffa08832`), in-build suite 3479 OK / 25 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.16.4 + 0.16.3 + 0.16.2 + 0.16.1 + 0.16 + 0.15 + 0.14 entries. 0.16.4 ships the Sinking City 2 trainer-crash-observability field fix (crash hooks + faulthandler sink into the opt-in debug log, fail-closed poll guard, `restore-entry-start` markers, `tests/test_native_sc2_crash_observability.py` +8) on top of the 0.16.3 content and the RT-4.4 value-semantics merge (catalog remeasure `blocked-catalog-rt44`: 1,858 -> 1,807 blocked of 117,634, zero newly blocked rows). Superseded 0.16.3 build: `native-20261023T065015Z-afbc3eba` (0.16.3) via `scripts/Build-Native.ps1` from `main` @ `6a5ba63` (2026-10-23): both ZIPs (`CT2Trainer-0.16.3-source.zip` sha256 `0b34c4f3`, `CT2Trainer-0.16.3-windows-portable.zip` sha256 `bb495a6f`), in-build suite 3421 OK / 25 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.16.3 + 0.16.2 + 0.16.1 + 0.16 + 0.15 + 0.14 entries. 0.16.3 ships the Sinking City 2 activation field fix (recovery assessment accepts the hook-journal `value_data_ranges` allocation field; module-snapshot transient retry with correct Win32 codes, bounded exponential backoff, architecture-aware fallback flag; regression tests `tests/test_native_architecture.py` +4, `tests/test_native_recovery.py` +2) on top of the 0.16.2 content. Superseded 0.16.2 build: `native-20261022T160328Z-0423fb21` (0.16.2) via `scripts/Build-Native.ps1` from `main` @ `68eeb00` (2026-10-22): both ZIPs (`CT2Trainer-0.16.2-source.zip` sha256 `1e284d2a…`, `CT2Trainer-0.16.2-windows-portable.zip` sha256 `9c8ccc9e…`), in-build suite 3415 OK / 25 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the changelog with the 0.16.2 + 0.16.1 + 0.16 + 0.15 + 0.14 entries. 0.16.2 ships the Sinking City 2 startup-block field fix (recovery assessment accepts the WP-57 hook-journal `captured_placeholders` field, regression tests `tests/test_native_recovery.py`) and RT-4.1 symbol provider fidelity (keep-first duplicate-provider policy, `label()` duplicate-name tolerance, wildcard-cleanup scoping; catalog remeasure 2,698 -> 1,858 blocked of 117,624, zero unexplained supported regressions) on top of the 0.16.1 content. Superseded 0.16.1 build: `native-20261021T161241Z-b0566a25` (0.16.1, first build under the new versioning rule, cut from `main` @ `d1c61f2`; in-build 3412/25, `ce_inputs: []`, user-tested, field finding: Sinking City 2 startup block). 0.16.1 ships the SC2 table-load warning fixes (table-version reference 45 → 46 field-verified; `{$LUA}` warning states the built-in Lua runtime path; external-action warning split per API — ShellExecute safe no-op, messageDialog review flag) on top of the 0.16 content. 0.16 ships the full Wave 4 feature set (WP-43…WP-57 + WP-58 UI) plus the post-release field fixes (WP-58 UI startup crash fix + Sinking City 2 activation-chain runtime evidence + state-lock self-repair and reliable restart) on top of the released 0.15 content. Superseded 0.16 runs: `native-20261021T141051Z-17d53c1d` (0.16, cut from `main` @ `e9f06fb` after the RT-1 rebaseline, in-build 3405/25, `ce_inputs: []`, superseded by the 0.16.1 cut before its evidence was recorded), `native-20261021T123801Z-8c5c4e1e` (0.16 field-fix re-cut 2, cut from `main` @ `108170b`, in-build 3405/25, user-tested, field finding: Sinking City 2 table-load warnings), `native-20261020T150115Z-c426fb92` (cut from `main` @ `7616edb`, in-build 3398/25, user-tested, field findings: one cheat = table/build mismatch, state-lock orphan after a blocked close) and `native-20261020T103508Z-0e3f9d90` (cut from `main` @ `809666a`, in-build 3393/25, user-tested, shipped with the WP-58 UI startup crash). Previous: `native-20261018T055505Z-39f20180` (0.15) via `scripts/Build-Native.ps1` from `main` @ `ed0b97b` (2026-10-18): both ZIPs (`CT2Trainer-0.15-source.zip` sha256 `5d5a85f6…`, `CT2Trainer-0.15-windows-portable.zip` sha256 `cfcc8e06…`), in-build suite 3057 OK / 25 expected skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per gate; both ZIPs carry the elaborated release READMEs and the changelog with the 0.15 + 0.14 + 0.13 entries. 0.15 ships the prefix-cut byte-patch validation (the 0.14-ext2 Great Circle field finding: Stealth Mode and No Reload use `db 90 E9` over a 6-byte conditional jump, now proven at link time and re-verified at stage time) plus the full Wave 3 feature set on top of the 0.14 content. Previous: `native-20261017T115850Z-1ebb48b7` (0.14, in-build 2932/25); `native-20261016T190005Z-b3139b30` (0.13, in-build 2927/25); `native-20261016T181516Z-b8ae88de` (0.13 pre module-snapshot fallback, in-build 2925/25); `native-20261016T163910Z-d047f2d2` (0.12, in-build 2910/25); `native-20261016T161905Z-e8ef67a0` (0.12, byte-identical re-cut); `native-20261016T154141Z-2de774ab` (0.12 pre release-docs); `native-20261012T092729Z-2d8aaf12` (0.11, in-build 2710/25); `native-20261011T121914Z-bfc5fc11` (0.10, in-build 2671/25); `native-20261010T172336Z-ffe35eb0` (rc2, in-build 2617/25, `api-prototypes.json` present in both EXE payload inventories, user-tested portable) |
| User-tested portable | run `native-20261010T165731Z-3d1da645`: converter run + generated trainer verified by the user on a machine without CE/Python |
| Reference-corpus assessment (2026-10-13) | 151 local-only reference tables: baseline 117,019 plan entries, 95,167 supported (incl. 46,987 staged), **21,852 blocked**, 4 whole-table compile errors (run `ref-assessment`); after W1-D (WP-25) + W1-C (WP-22/23): **21,851 of 117,255 blocked**, 3 whole-table compile errors — Octopath compiles (227 supported / 9 blocked, 24 duplicate-ID warnings), 20XX fully supported (10/10), SuperMeatBoy refused with a named legacy-binary error (catalog re-run 2026-10-13); after W1-B + W1-A + W1-E: **10,892 of 117,624 blocked**, 1 whole-table compile error (SuperMeatBoy legacy binary only; AtomicHeart `$process` closed by WP-19, Cyberpunk `@@` by WP-20) (catalog re-run 2026-10-14); after W2-A (WP-27/32/33/34): **9,962 of 117,624 blocked**, 1 whole-table compile error (SuperMeatBoy only; catalog re-run 2026-10-14, `blocked-catalog-w2a.json`; −930 blocked, 0 supported regressions, +197 previously masked records now surface the named missing-target reason); after W2-B + W2-C (WP-28/29/31/35 + WP-30/36): **7,577 of 117,624 blocked** (−2,385, 0 supported regressions; 1 whole-table compile error, SuperMeatBoy only; catalog re-run 2026-10-16, `blocked-catalog-w2final.json`); after W4 B1–B3 (WP-43/44, WP-46 part 1, WP-47/55, WP-45/56, WP-51/48, WP-52): **3,632 of 117,624 blocked** (−3,945, supported 113,992 incl. 58,018 staged; 1 whole-table compile error, SuperMeatBoy only; catalog re-run 2026-10-19, `blocked-catalog-w4final.json`); after W4 B4 (WP-46 part 2, WP-49/50, WP-53/54, WP-57, WP-58): **2,698 of 117,624 blocked** (−934, supported 114,926 incl. 58,950 staged; 1 whole-table compile error, SuperMeatBoy only; catalog re-run 2026-10-20, `blocked-catalog-w4b4.json`); after RT-4.1 (symbol provider fidelity, 2026-10-22): **1,858 of 117,624 blocked** (net −840: 842 unblocked, 2 explained Cyberpunk shared-global regressions; supported 115,766 incl. 59,642 staged; 1 whole-table compile error, SuperMeatBoy only; catalog re-run `blocked-catalog-rt41`); after RT-3 (legacy-binary CT loader, 2026-10-23): **1,858 of 117,634 blocked**, **151/151 tables load** (the last whole-table load error cleared; `SuperMeatBoy.CT` now compiles to 10 supported / 0 staged / 0 blocked records; the other 150 tables byte-identical per-table; supported 115,776 incl. 59,642 staged; catalog re-run `blocked-catalog-rt3`); after RT-4.4 (value semantics, 2026-10-23): **1,807 of 117,634 blocked** (net -51 vs `blocked-catalog-rt3`: O6/O7/O8/O26 value-semantics rows cleared, zero newly blocked, 8 rows reason-changed onto pre-existing symbol-provider blocks; supported 115,827 incl. 59,683 staged; 151/151 load; catalog re-run `blocked-catalog-rt44`); consolidated assessment `documentation/reference-gap-assessment.md`, closure plan `plans/archive/reference-closure-continuation.md` (WP-19…WP-42); after the 0.19 field-fix cycle (2026-10-30): **1,053 of 117,634 blocked**, 151/151 load, 116,581 supported incl. 60,161 staged, zero compile errors - zero delta vs `blocked-catalog-rt5d-main` (no corpus table uses `moAlwaysHideChildren`, so the new `hidden_children` marker changes no plan; catalog re-run `blocked-catalog-019-field`) |

### Portable frozen-build fix (2026-10-10)

The frozen converter failed to locate
`dependencies/native/mono-api-source/api-prototypes.json` when running
from the portable ZIP (path did not resolve outside the source tree).
Fix: `mono_runtime.py` gained a frozen-aware
`_default_export_table_path()` (resolves against `sys._MEIPASS` in frozen
mode, `parents[3]` in source mode); `native_build.py freeze()` now bundles
`api-prototypes.json` into both EXEs via `--add-data`. Regression
coverage: `tests/test_native_mono_runtime.py` class
`PinnedTablePathTests` (source + frozen path resolution). User-verified:
portable converter now generates a trainer EXE inside the ZIP.

### 0.15 prefix-cut coordinator-window fix (2026-10-18, part 2)

Field report (Great Circle table, trainer build `0.15-ext2`, debug log
`Indiana Jones and the Great Circle (0.15-ext2).ct2debug.log`,
2026-10-18): every formerly broken entry now toggles — except
**Stealth Mode (ID 24)** and **No Reload (ID 19)**, both still rejected
with `Entry patch cuts or contains an invalid instruction`. The traceback
locates the rejection in the publish path, not staging:
`hooks.publish` → `DebugEventCoordinator._check_overwrite_windows` →
`hooks.validate_entry_control_flow` applied to the 2-byte prefix-cut
receipts, where **both** sides (original `0F 87`/`0F 84` and replacement
`90 E9`) are instruction fragments. The part-1 fix (`d15268a`) made the
stage-time gate accept the shape, but the coordinator's overwrite-window
check (and the thread-IP exclusion range) still ran the strict
complete-instruction contract on the fragment receipt — so the fix never
survived publish. Also observed in the same log: an engine-blocked
receipt drift (`ReadProcessMemory failed (Win32 error 299)`) after the
two failed toggles; consistent with a target-side change and covered by
the existing module-snapshot fallback, no code change required.

Fix: `link_program` extends a proven prefix-cut receipt to the full first
original instruction. `_entry_prefix_cut` (already decoding the live
window and proving the patched stream) now returns the live tail bytes
(patch end → first original instruction boundary) instead of a bare
bool; the block then carries original = complete jcc (6 bytes) and
bytes = patch + unchanged tail (`90 E9` + original rel32 =
`nop; jmp` to the same target). Every downstream layer — coordinator
window check, thread-IP exclusion (now the full instruction, not 2
bytes), restore on disable — sees complete instruction sequences on both
sides, so the historical strict contract is unchanged everywhere. The
`prefix_cut` flag remains for provenance and the stage-time live
re-proof still covers any un-extended receipt. Fails closed on every
doubt exactly as before. Tests: `tests/test_native_assembler.py`
(link-level extended receipt, enable + disable),
`tests/test_native_debug_coordinator.py` (extended receipt passes the
strict window check; un-extended fragment stays refused),
`tests/test_native_hooks.py` (stage → publish through a coordinator that
runs the real `_check_overwrite_windows`). Focused suites 109 OK;
full local run: failure set identical to the pre-fix baseline
(pre-existing local-environment gaps only). The released 0.15 ZIPs
(`native-20261018T055505Z-39f20180`) predate this fix; the re-cut
build carries it. No table change required — the field table keeps the
build-independent `db 90 E9` entries.

### 0.16 field fixes: WP-58 UI startup crash + Sinking City 2 runtime chain (2026-10-20)

Field report (user testing of the first 0.16 build, 2026-10-20; trainer
`Indiana Jones and the Great Circle (0.16).exe` + debug log): every
0.16-generated trainer crashed at startup with
`TypeError: tkinter.Button() got multiple values for keyword argument
'height'` — the engine init completed fine (providers listed, clean
close), the crash is in WP-58 UI construction.

Two WP-58 regressions in `src/ct2trainer/native/ui.py`:
1. `TrainerWindow._button` hard-coded `font=`/`height=2`/`pady=4` as
   literal `tk.Button` kwargs on top of the `**style` spread; the
   `_chip` call (filter chips) passes `width=9, height=2,
   font=("Segoe UI", 11)` → duplicate `height`/`font` keywords →
   `TypeError` during `_build_filters` in `TrainerWindow.__init__`,
   i.e. before the first render. Fix: defaults merged into the style
   dict; caller kwargs now override them.
2. The pagination buttons pass the tuple `padx=(0, 4)` as a widget
   option (valid only for `pack`/`grid`) → `TclError: bad screen
   distance "0 4"` — a second latent startup crash that only became
   reachable after fix 1. Fix: padding moved to `.pack()`.

Regression coverage: `tests/test_native_ui_button.py` (3 tests, real
tkinter widget construction for every `_button` call-site signature —
the mock-based UI tests never exercised widget construction). Full
suite 3398 OK / 25 skips / 0 failures.

Sinking City 2 "activate" step (user report: the activation chain
"does not work correctly ... there are attach functions that are not
supported yet"): plan-level re-measurement (headless
`tools/native_corpus_audit.py` over the local-only table, 34 entries)
shows **34/34 supported, 0 blocked, 9 actionable** — the `OpenProcess`
attach call (record id 200) is supported since WP-56 as a truthy no-op
with process-name identity verification (named mismatch refusal), the
pointer record (id 1337270331) is a regular two-phase AOB provider
(first-match per WP-55), and the "Talents" value (id 31) is staged
behind it (WP-14 gate). The runtime chain is now proven end-to-end on
owned fake memory with the real Lua host:
`tests/test_native_sc2_attach_chain.py` (2 tests: one-shot attach
record → multi-match AOB pointer provider → staged pointer value;
byte-exact patch restore, symbol release, staged gate re-lock, named
refusal on process-name mismatch). No new converter/engine capability
required — the observed failure mode is the 0.16 UI startup crash (the
trainer never reached the activation step) and/or pre-Wave-4 builds
where `OpenProcess` was still unsupported. One `LuaRuntime` per
activation keeps CE parity for record 198's compact mode (function
defined in ENABLE, called in DISABLE). Field note: a runtime
"pattern not found" means the table's AOB pattern is absent from the
installed game build (table/build mismatch, fail-closed by design —
cf. the 2026-10-18 Sinking City 2 analysis, Inf Items). Case-32 pin
decision (root, cycle-end per WP-57 row): no new corpus pin — the
chain's plan-level shapes are already pinned (case-31 + existing
categories); the runtime combination is covered by the new engine test.

### 0.16 field fixes (round 2): state-lock self-repair and reliable restart (2026-10-21)

Field report (user testing of the 0.16 field-fix re-cut
`native-20261020T150115Z-c426fb92`, 2026-10-21; trainer
"The Sinking City 2 (0.16).exe" plus debug log, 48 events, state dir
`4b6b2825f4296e83`, table sha256 `f52e0d06…`, target
`TheSinkingCity2.exe` pid 15404): the re-cut mostly worked — the new
WP-58 UI was confirmed good, attach (19:00:33) and 5 restored wishes
plus toggles 200/18/198 were fine. Two findings:

1. **One cheat did not work: Inf Items (record id 15, symbol `IITEMS`,
   AOB `8B 42 48 41 2B C0`)** — `ScanMiss` twice in the debug log
   (19:01:23, 19:01:46). The table targets "Steam version 1.0
   Build.24671220"; the installed build does not contain that pattern.
   Table/build mismatch, fail-closed by design — correct behavior, no
   code fix (same record already identified in the 2026-10-18 SC2
   analysis).
2. **Trainer could not be restarted after closing** — "state.lock
   already exists" (three attempts at 19:18:13 / 19:18:20 / 19:18:24,
   plain `StateError` from engine.py line 866). Root-cause chain from
   the log:
   - 19:15:53 the target exited while the poll tick was verifying hook
     receipts: `ReadProcessMemory` failed with Win32 error 299
     (`ERROR_INVALID_STARTING_ADDRESS` while the process unmapped) →
     `PatchConflict` → engine blocked. The blocked poll early-returns
     (`engine.py` poll guard), so the target-exit cleanup path never ran.
   - 19:16:15 the user closed the trainer: `close()` hit the blanket
     `if self.blocked or self.busy: raise` guard and refused → the
     state lock was orphaned.
   - The atexit net could not release it either: `_StateStore.close()`
     refuses while `session_bytes` is set ("Cannot release state
     ownership while a process session remains"), and the exception was
     swallowed.
   - At the 19:18 restarts the stale-lock probe classified the lock as
     the generic "delete that folder" refusal: the owner (pid 9304) was
     proven dead, but the full `assess_recovery` was not eligible — all
     recorded identities (owner *and* the session target) must be
     proven dead in two observations, and `MAX_ASSESS_SECONDS = 15`
     leaves no room to explain the reason to the user. A transient
     "unknown" probe flake had earlier produced the same plain refusal
     (18:58:12 plain → 18:58:20 recoverable on the same lock, 8 s
     apart).

Fixes in `src/ct2trainer/native/engine.py` (this change):

1. `TrainerEngine.close()`: the block guard now refuses only while the
   target is still alive (`self.memory is not None and
   self.memory.is_alive()`). With the target gone — or never attached —
   the normal exit cleanup runs (finish-after-exit for all scopes,
   session and lock released, `state.json` wishes preserved), logged
   as `close-after-blocked`. A still-alive target keeps the fail-closed
   refusal, because its still-applied patches must stay recoverable.
2. `_atexit_close`: when the store still owns lock plus session at
   interpreter exit and the memory handle proves the target gone, the
   session is released before the lock. While the target is alive (or
   unknown) the state is preserved untouched for the verified
   stale-state recovery on the next start.
3. `_stale_lock_probe`: a single transient "unknown" owner observation
   is retried once after 1.5 s before the conservative refusal. When
   the owner is proven dead but the full assessment is not eligible
   (most commonly: the previous session's target is still running), the
   refusal now carries the top assessment reasons plus an actionable
   hint (close the previous target, then restart — the verified
   recovery dialog is offered once every recorded process is proven
   dead) instead of the generic "delete that folder" line.

Regression coverage: `tests/test_native_stale_lock_selfheal.py`
(7 tests: blocked close with gone target completes and releases
lock/session while preserving `state.json`; blocked close with alive
target stays refused; atexit net releases session+lock on a provably
gone target and preserves everything on an alive target; stale-lock
probe retries a transient "unknown" owner probe and recovers; a
persistently unproven owner still gets the conservative refusal; an
ineligible assessment — owner dead, target alive — yields an
actionable refusal naming the reason and the state directory).
`tests/test_native_engine.py::test_different_trainer_variants_cannot_share_one_live_target`
updated: a never-attached blocked variant now releases only its own
state lock on close (it owns no session or patches) while the shared
target lock stays with the attached engine.

Full local dev suite after the change (CT2TRAINER_NASM set):
**3405 OK / 25 expected skips, 0 failures** (previously 3398/25 after
the round-1 field fixes).

### RT-1: full-corpus rebaseline (2026-10-21)

First roadmap package of the 100% reference-table cycle:

1. **Frozen input manifest** `gap_inventory/reference-manifest.json`
   (committed; dev material, not shipped): all 151 local-only
   reference-table paths with SHA-256 (143 distinct hashes), byte size,
   format (`ct` vs `legacy-binary`), the exact target EXE binding
   (ct-suggestion from `process_detect.find_candidates`, `game.exe`
   default when the table carries none) and the architecture inference.
   Snapshot stamp 2026-10-21, source revision `ea233c2`.
2. **Catalog re-run on the current 0.16 source** (local-only artifacts
   `blocked-catalog-rt1.json` / `.md` in the refassess scratch dir):
   151 tables, 117,624 plan entries, 114,926 supported (58,950 staged),
   **2,698 blocked**, one whole-table load error (SuperMeatBoy.CT legacy
   binary) — **identical per table to the 2026-10-20 post-Wave-4 run**
   (zero drift in entries, supported/staged/blocked, reason counts and
   process bindings), so the 0.16 lock self-repair change has no catalog
   effect.
3. **Stale prose repair** in the committed `gap_inventory/` baseline:
   the `15 pinned start-corpus tables` scope string and the
   `27 pinned tables` gate/note strings were stale since the 25th-30th
   corpus pin. Fixed at the tool source
   (`tools/corpus_denominator/__main__.py`,
   `tools/corpus_denominator/feature_matrix.py`) and the committed
   `gap-report.json` / `feature-coverage.json` / `ap11-campaign.json`
   regenerated under the pinned run id
   `w4b4-case30-20261020081722Z`; the repro chain
   (`tests/test_native_repro_chain.py`) stays byte-identical and the
   feature-matrix and AP-11 tests pass.

### RT-2: residual attribution of all 2,698 blocked rows (2026-10-21)

Second roadmap package of the 100% reference-table cycle. A subagent lane
performed the attribution on the RT-1 catalog (`blocked-catalog-rt1`)
against the frozen manifest and the local-only reference corpus; the root
integrator re-verified every class sum and per-table sum in both
directions (each totals exactly 2,698) and independently re-ran the
lane's corrected UNDEFINED-split logic. Final classification: the
lane's `rt2_final2` run, superseded in wording by the lane's final
report (2026-10-21 21:14, `RT2_FINAL_REPORT.md`), which is the
authoritative record: verified per-family roots for the 963 AA-hidden
rows (entry-level cross-reference), the a-d classification legend, and
seven caveats.

**Decomposition:** 2,698 = 1,931 provider-cascade rows + 767 direct
rows. Cascade terminals: 1,304 undefined-symbol rows - 963 AA_HIDDEN
(in-table registrations whose provider entry is blocked before symbol
extraction; verified per-family roots span digit-leading labels,
cleanup-ownership chains, dup-label/dup-provider roots, quoted
module+offset defines, Lua-registered symbols, and Type:Member
bounds), 110 LUA_RUNTIME (table Lua `registerSymbol` providers), 91
NO_REG (no static registration evidence; user-side symbols,
cross-table loading or dynamic Lua; optional user-symbol import), 128
LEGACY_SYM (user-expected legacy symbols with no built-in CE 7.5
handling - BaseAddress, stat names, module names without .exe - plus
the x87 `st(0)` FPU-operand misparse and keyword false positives),
12 API_EXPORT (Win32 exports) - plus 624
duplicate-provider cascades (600 = five shared UE5 template tables x 120
`character_pointer`) and 3 wildcard-cleanup conflicts. The 2026-10-20
queue's leading reason occurrences decompose exactly: `Esau_base` (600)
-> duplicate-provider cascades; `mouse_ovr` (84) + `loot_ptr` (62) ->
AA_HIDDEN in the Witcher3 pair; `BaseAddress` (80) -> LEGACY_SYM across
the five UE5 template tables; pointer offsets (53) -> direct
hex-literal refusals.

**Per-class testable contract, risk and expected delta** are recorded in
the [RT-2 root-cause map](../plans/reference-table-100-roadmap.md)
(section "RT-2 root-cause map"), with the RT-4 package split (lane
final report) summing exactly to 2,698: RT-4.1 symbol provider
fidelity 820, RT-4.2 runtime provider model 1,085, RT-4.3 address
expression & identifier dialect 452, RT-4.4 value semantics 65, RT-4.5
AA directive & script coverage 57, RT-4.6 input legacy & authoring gaps
219; suggested order RT-4.1, RT-4.3, RT-4.4, RT-4.5, RT-4.6, RT-4.2
last. Headline parity findings (all three open CE probes closed):
dropdown overflow - CE 7.5 truncates, never refuses
(`MemoryRecordUnit.pas:3200-3574` `SetValue`, `pb^:=StrToQWordEx`);
bare module references without `.exe` fail in CE 7.5 too
(`TSymhandler.getAddressFromName`, `symbolhandler.pas:4985-5103`,
exact match with extension kept) - input-legacy/user-config;
`BaseAddress` has no built-in CE 7.5 handling (user/Lua-defined
symbol); `usemono` has zero hits in the 7.5 tree (newer-CE directive);
IL2CPP `Type:Member` atoms resolve only via registered symbols or the
pipe-server C (no native static resolution, `PipeServer.cpp/h`).

Static evidence only; no code change in this package.

### 0.16.1: Sinking City 2 table-load warnings + versioning rule (2026-10-21)

Field finding: loading `TheSinkingCity2.CT` (CheatEngineTableVersion 46)
surfaced three plan warnings that read like failures although the table
loads and works (34/34 supported, 0 blocked in the static compile):

1. **"Table version 46 is newer than the local CE reference (45)…"** —
   stale reference constant. CE 7.5, the behavior reference, writes
   `_CurrentTableVersion = 45` (`OpenSave.pas`); 46 is issued by newer CE
   builds. Field verification: the SC2 table compiles clean, and 13 of
   the 30 pinned corpus tables are already v46. Fix:
   `LOCAL_CE_TABLE_VERSION` 45 → 46 in `src/ct2trainer/table.py`;
   genuinely newer versions (e.g. 47) still warn. The pinned v52 test
   table keeps its warning, now against reference 46
   (`tests/test_native_compiler.py`).
2. **"At least one Auto Assembler script contains {$LUA}."** — reworded
   to state the supported behavior: the embedded Lua runs in the
   trainer's built-in Lua runtime when the record activates (the WP-56
   record-Lua path is the designed execution path, not a defect flag).
3. **"At least one script invokes a dialog or external action and needs
   review."** — split per API: `ShellExecute` (the SC2 support-link
   record) now reports the documented safe no-op (WP-56, no external
   program or URL is launched); `messageDialog` — not implemented by the
   native Lua runtime — keeps a real review flag naming the activation
   failure. `Entry.external_action_apis` carries the matched API names;
   `capability.py`'s machine-readable risk names are unchanged.

Regression tests: `tests/test_native_sc2_table_warnings.py` (7 tests:
the SC2-shape v46 table carries exactly the two informational warnings
with 0 blocked records; v46 emits no version warning; v47 warns against
46; `{$LUA}` informational wording; ShellExecute no-op wording;
messageDialog gap wording; both-API case).

Versioning rule (user decision 2026-10-21): every build gets a new
version number — feature releases bump the minor, bug-fix builds bump
the patch (0.16 → 0.16.1 → 0.16.2). Recorded in `AGENTS.md`; `VERSION`
and `__version__` bumped together to 0.16.1
(`tests/test_native_version_display.py` enforces the match).

Full local dev suite after the change (CT2TRAINER_NASM set):
**3,412 OK / 25 expected skips, 0 failures** (previously 3,405/25 after
the 0.16 field-fix round 2). Built as
`native-20261021T161241Z-b0566a25` (in-build 3,412/25, `ce_inputs: []`,
first build under the rule).

### 0.16.2 field fix: recovery journal schema (WP-57 captured_placeholders) (2026-10-22)

Field report (user testing of the 0.16.1 portable build, 2026-10-21;
debug log `The Sinking City 2 (0.16-3).ct2debug.log`, trainer
`4b6b2825f4296e83`, table SHA-256 `f52e0d06041aa0b0…`, target
`TheSinkingCity2.exe`): the trainer did not start at all — `state.lock`
from a prior session (trainer PID 9304, verified terminated) was still
present, and the recovery assessment stayed blocked with three identical
reasons, one per hook journal in `state/hooks/` (hex-named receipt
files): "Recovery record contains missing or unknown schema fields".
The refusal repeated on every startup attempt; the only way out was
deleting the state folder (user instruction in the error message).

Root cause: WP-57 (`4f89562`, shipped in 0.16) added the
`captured_placeholders` field to the hook journal document written by
`hooks.py` (captured bytes of `s<N>.<M>` AOB placeholder tokens), but
`recovery.py::_hook()` — the journal schema validator used by
`assess_recovery` — was not updated with that field. Its `_fields`
check rejects every unknown field, so every journal with non-empty
captures failed the assessment. Any trainer with
placeholder-capture hook entries therefore could not start after a
prior session left `state.lock` behind (crash, kill, or the 0.16
field-case orphan lock); the refusal was deterministic and repeated on
every attempt. Pre-0.16 journals (no such field) were unaffected, which
is why the block surfaced with the 0.16 series. The engine's own
startup receipt checks (`engine.py`) only parse and finalize existing
journals, so the stale session was never noticed before the recovery
assessment; `recovery_operation.py` re-runs `assess_recovery`, so the
transaction path was affected in the same way.

Fix (clean-room, minimal): `recovery.py::_hook()` now lists
`captured_placeholders` as an optional journal field and validates its
shape with the writer-side contract
(`patterns.validate_placeholder_captures`: at most 16 captures,
casefolded `s<N>` names, 1-2 hex bytes per value). A malformed
captures mapping still blocks with the named refusal "Hook journal
placeholder captures are invalid".

Regression tests: `tests/test_native_recovery.py` (+2): a hook journal
with valid `captured_placeholders` stays eligible for read-only
recovery (field case, reproduced locally before the fix), and
malformed captures (bad hex, non-placeholder name, odd byte length)
stay blocked with the named reason.

Full local dev suite after the change (CT2TRAINER_NASM set):
**3,414 OK / 25 expected skips, 0 failures** (previously 3,412/25).
Merged to `main` on the field-fix branch
`native-0.16.2-sc2-state-recovery`; built as
`native-20261022T160328Z-0423fb21` (0.16.2, cut from `main` @
`68eeb00`, in-build 3,415/25, `ce_inputs: []`). User workaround if
still on an older build: with the game closed and the previous trainer
process verified terminated, delete the trainer's state folder
(`%LOCALAPPDATA%\CT2Trainer\native\<trainer_id>`) to start fresh.

### 0.16.3 field fix: Sinking City 2 activation failure (2026-10-22)

Field report (user testing of the 0.16.2 portable build, 2026-10-22;
debug log `The Sinking City 2 (0.16-4).ct2debug.log`, trainer
`4b6b2825f4296e83`, table SHA-256 `f52e0d06041aa0b0…`, x64 controller
against the x64 target `TheSinkingCity2.exe`): "total failure — the
trainer did not activate at all". Two independent defects compounded:

1. **Startup block (0.16.2 brick class, second field):** the state
   directory held three hook journals from a prior 0.16-series session
   (hex-named receipt files `2dd1f087…`, `701e2488…`, `cde6a43b…`).
   Since WP-47/55 (`ee07b60`, shipped in 0.16) the journal writer
   persists a `value_data_ranges` span list on **every** allocation
   entry (the initial allocation dict in `hooks.py::allocate()`,
   appended by `declare_value_data`), but `recovery.py::_hook()` — the
   journal schema validator used by `assess_recovery` — did not accept
   the field. The 0.16.2 fix had added only the sibling
   `captured_placeholders` field. Every allocation-bearing journal
   therefore failed with "Recovery record contains missing or unknown
   schema fields" and blocked recovery behind the stale `state.lock`;
   the refusal repeated on every startup attempt until the state
   folder was deleted manually.
2. **Activation failure:** after a fresh state, the attach to a
   freshly started game succeeded, but the first entry scan failed
   nine milliseconds after attach: `CreateToolhelp32Snapshot
   architecture modules failed (Win32 error 24)` with both the
   combined 0x18 and the native-only 0x08 flags. Error 24 is
   `ERROR_INVALID_ID` — the documented transient form of
   module-snapshot creation while the target's module list is still
   changing (DLLs loading right after start; CreateToolhelp32Snapshot
   Remarks: the call "may fail with ERROR_BAD_LENGTH or another error
   code … try calling the function again"). The `memory.py` retry
   loop was doubly broken: (a) `ERROR_BAD_LENGTH` was mislabeled as
   24 (the documented transient code is 1116), so the documented code
   was never retried; (b) the mislabeled retry was a tight
   3-attempt loop without backoff, useless while the module list is in
   flux. The engine blocked (entry scan) and the later close re-raised
   the stored block error (fail-closed, per design), leaving a lock
   the restart assessment correctly refused while the target was
   alive.

Fix (clean-room, minimal):
- `memory.py`: corrected the constants (`ERROR_BAD_LENGTH = 1116`,
  `ERROR_INVALID_ID = 24`, `ERROR_MORE_DATA = 119`);
  `_take_module_snapshot` now retries a bounded 8 attempts with
  exponential backoff (0.05 s doubling, 1.0 s cap, ~3.5 s worst case)
  on the transient set {1116, 24, 119}; non-transient errors still
  fail fast. The architecture-only retry flag is now
  architecture-aware (0x08 for a 64-bit target, 0x10 for a
  32-bit/WOW64 target, which lists its modules only under
  `TH32CS_SNAPMODULE32`), and the final dual-failure message carries
  both failure codes.
- `recovery.py::_hook()`: accepts `value_data_ranges` as an optional
  allocation-entry field and validates it against the writer contract
  (list of at most 4096 exact `{address, size}` spans; each span
  inside the allocation's `[address, address + actual_size or size]`
  bounds; no duplicate span; an unlocated allocation cannot carry
  spans). Malformed inventories keep named refusals.

Regression tests: `tests/test_native_architecture.py` (+4):
transient 24 is retried with backoff until success; 1116 (the
documented code) is retried; a persistent transient error exhausts
2×8 attempts and fails with the named dual-flag message; an x86
target falls back to the 0x10 flag. `tests/test_native_recovery.py`
(+2): a writer-shape allocation journal with in-bounds
`value_data_ranges` stays eligible for recovery; six malformed
shapes (non-list, non-dict span, missing size, below/above the
allocation, duplicate span) stay blocked.

Full local dev suite after the change (CT2TRAINER_NASM set):
**3,421 OK / 25 expected skips, 0 failures** (previously 3,415/25).
Merged to `main` on the field-fix branch
`native-0.16.3-sc2-field`; cut as 0.16.3 build
`native-20261023T065015Z-afbc3eba` (in-build suite 3,421 OK / 25
expected skips, `ce_inputs: []`, `runtime_unverified` deliberately
kept per gate; source ZIP sha256
`0b34c4f3797095aefcba66a45d46216596e816817ea1b98208a42a5217df2e5a`,
portable ZIP sha256
`bb495a6f61538051b8caeac14394bdc80b7b165b946f34f3ae710524e37fd0a3`).

### RT-4.1 symbol provider fidelity (2026-10-22)

Package RT-4.1 of the reference-corpus closure cycle (roadmap
"RT-2 root-cause map", branch `native-rt4-1`, merged to `main`
2026-10-22): CE `dupIgnore` provider fidelity — keep-first without
blocking duplicate provider entries, repeated names inside `label()`
lists, wildcard-cleanup scoping. Expected class delta 820 (R1 624, R2 3,
O2 186, O16 4, O17 3); measured net delta **-840** (842 unblocked, 2
explained regressions).

**Code** (clean-room, four source files):

1. `compiler.py::_dependencies` — keep-first duplicate-provider
   policy: a second entry registering an already-registered symbol is
   no longer blocked wholesale. Its duplicate registration is shadowed
   (removed from the symbol's provider list; first supported provider
   wins in document order) while every non-duplicate registration in
   the same entry still takes effect, so dependents resolve against the
   kept provider. CE reference (read-only): `dupIgnore`
   (autoassembler.pas:338/345) dedupes only the per-program
   disable-symbol list, and the AA runtime registration is
   delete-then-add (autoassembler.pas:4164-4208) — CE is last-wins;
   keep-first is the documented safe narrowing
   (`runtime-parity-assessment.md:257`). The
   `shared_provider_compatible` shared-global path is unchanged:
   compatible shared-global declarers share, and external consumers are
   not ambiguously admitted (pinned by
   `test_native_global_engine::test_compatible_duplicate_declarers_share_
   without_ambiguous_external_admission`).
2. `aa_program.py::prepare_program` — repeated names inside one or more
   `label()` declarations are now tolerated: CE's duplicate-declaration
   check is disabled (autoassembler.pas:2585-2586); multiple `name:`
   definitions (2599) and never-defined names (2603) are still refused,
   and unresolved label references still fail fail-closed in the
   linker.
3. `aa_program.py` — the wildcard-cleanup static guard is removed; the
   wildcard sweep is scoped at runtime to the program's own
   phase-owned symbols (the wave-B wildcard re-derivation loop and its
   reason/source constants are gone with it).
4. `engine.py` — runtime registration is keep-first as well: the first
   activated registrant owns the symbol, a later duplicate registration
   is a silent no-op, and the duplicate releases nothing on disable;
   the plan gates were updated to the same keep-first policy (the
   `_install_program` collision raise is gone; unselected duplicates
   stay inert at runtime).

**Tests:** nine focused modules (provider selection/dedupe, compiler,
global engine, Lua symbol handover/provision, one-shot Lua providers,
symbol self-provision, user-defined symbols) 167 OK; full local dev
suite on `main` after the merge: **3,415 OK / 25 expected skips, 0
failures** (CT2TRAINER_NASM set, 2026-10-22).

**Catalog delta** (local remeasure, run `blocked-catalog-rt41`, frozen
manifest `gap_inventory/reference-manifest.json` and process bindings
unchanged; baseline `blocked-catalog-w4b4.json`): **2,698 -> 1,858
blocked of 117,624** (net −840; supported 114,926 -> 115,766; staged
58,950 -> 59,642; the one legacy-binary load error unchanged). 842 rows
unblocked, by baseline reason class: all 624 R1 duplicate-provider
cascades (600 `Esau_base` + 24 non-template cascade rows across the
qt-ds trio, Cyberpunk, ForgottonAnne, SHProto), all 3 R2
wildcard-cleanup rows (Octopath2 `mem0x04`), all 186 O2 direct
duplicate-provider rows, 2 of 4 O16 dup-label rows (re2 /
re2_testicles `dCusWetAmount`), and 47 R3 rows whose duplicate root
cleared (LADG 26 `pbase`, AtomicHeart v1.2 21). Per-table highlights:
HellPie 140 -> 18, Scorn 140 -> 17, Oregon 141 -> 17, Callisto 140 ->
17, AtomicHeart v1.2 166 -> 20, LADG 30 -> 0, SOTTR 65 -> 29, qt-ds
trio 41 -> 4, Borderlands3-V10 30 -> 16, APlagueTaleInnocence 7 -> 0,
Octopath2 333 -> 327.

**Regressions:** exactly 2 supported rows, both explained —
Cyberpunk2077 ids 380/381 ("If Iconic Weapon / Item Level 1/2") now
refuse with "Required symbol has no unique supported provider:
weaponPtr": keep-first leaves all three compatible
`globalalloc(weaponPtr,$32)` declarers (741/379/382) supported, so the
external value records are no longer ambiguously admitted — the pinned
shared-global contract. In the baseline these two rows resolved only by
accident: the duplicate providers had been blocked earlier at the
`weapon`/`weaponBkp` register-symbol duplicates, dropping them from the
`weaponPtr` candidate set before the shared-global check ran. Net:
**zero unexplained supported regressions** (package protocol
satisfied).

(0.50 update: the CE 7.5 shared-globalalloc parity
refinement supersedes this pinned-contract reading -
compatible duplicate provider sets now collapse keep-first
in `compiler._dependencies` (CE `globalalloc` reuses the
existing same-process allocation by name,
autoassembler.pas L2103-2148 / symbolhandler.pas L3713+
lookup-first `SetUserdefinedSymbolAllocSize`;
`GlobalPool.acquire` keeps the name-keyed exact-flag
contract), so rows 380/381 are supported again as of the
0.50 catalog remeasure
`blocked-catalog-050-provider21`. The analysis above
stays accurate as the RT-4.1-time observation.)

**Witcher3 note:** the two O16 dup-label rows (4.02HF1 / 4.03, id 10281
"Item Pointers (Mousover Inventory and Loot)" in 4.02) now compile past
the `label(return loot_ptr mouse_ovr code return str_ptr)` duplicate but
are blocked at the next gate: `str_base` is a Lua-generated `define`
(`return string.format("define(str_base, %X)", string_static_base)` in
the `{$LUA}` block) the static compiler cannot resolve — runtime-
provider class (R3 root spans RT-4.2/4.5). Not a regression: both rows
were already blocked in the baseline (reason moved from the dup-label
refusal to the missing-provider refusal), so the `mouse_ovr`
(41/43), `loot_ptr` (31), `player_ptr` (11) and `st` (1) cascades
remain for RT-4.2. Three further rows per table surfaced new downstream
reasons previously masked by the duplicate block (createthread gate,
`GetAsyncKeyState`, `str_base`) — blocked-to-blocked moves only; two
duplicate-provider rows per table (return1/return2) unblocked.

**case-28 plan state** (pinned synthetic corpus, re-verified on the
RT-4.1 tree): total 10 / supported 9 / actionable 9 / blocked 1,
e[59] "Required symbol has no unique supported provider: SynthOnly28"
— pre-existing non-dup class, unchanged by RT-4.1.

Static evidence only; runtime activation of the keep-first policy on an
owned target is RT-6 scope.

### RT-3 legacy-binary CT format (2026-10-23)

The last table-load gap: `SuperMeatBoy.CT` (10,328 bytes, magic
`CHEATENGINE\t`, CE 5.x-era pre-XML binary format) was refused by the XML
reader. The lane (`native-rt3`, commit `2703d59`, merged to `main`
2026-10-23) added a clean-room parser `src/ct2trainer/legacy_ct.py`:

- The true magic is **11 bytes**; the 12th byte is the low byte of the
  version DWORD, so the former 12-byte `CHEATENGINE\t` constant in
  `table.py` matched only version-9 files by accident. Format versions
  6-9 are verified against the reference layout; version >9 loads with an
  "assumed unchanged" warning, version <6 is refused as too old.
- Truncation (with exact offset + remaining bytes), corrupt magic, and
  implausible counts/lengths (record count 20000, pointer count 256,
  code-record count 4096, description 4096, interpretable 4096, script
  4 MiB) are named `LegacyCTError` refusals — a `TableError` subclass, so
  inspection diagnostics keep G4a for every unparseable legacy input.
- `read_table` dispatches magic-matching files to the parser; everything
  else keeps the unchanged XML path. The parser emits a standard-XML
  document (`Table.converted_xml`, unserialized) that flows through the
  unchanged, fully tested XML pipeline — record semantics, activation
  safety, warnings are not re-derived; `compile_table` consumes the
  converted XML when present.
- Source identity stays the original binary bytes: `Table.source_sha256`
  and the plan `table_sha256` are the binary's SHA-256 (matching the
  frozen reference manifest), never the converted XML's.
- Record IDs are synthesized in document order (top-level records in
  file order, then "Group N" headers in numeric order with their
  members); pointer records keep the last pointer's address plus the
  full offset chain (intermediate pointer addresses are not
  XML-expressible, documented); legacy code records become CheatCodes.

Tests: 28 new in `tests/test_native_legacy_ct.py` (byte-level field parse
including the full variable-type code map, conversion document
order/IDs/groups, pointer offset + address survival, CheatCodes byte
blocks, `read_table` identity and dispatch semantics, trailer and
newer-version warnings, grouped records, 9 named refusal cases, plan
byte-stability across recompiles, selection by synthetic ID, and an
engine-level value write + AA enable/disable roundtrip proven byte-exact
on fixture memory) plus updated legacy pins in
`tests/test_native_table_robustness.py` (the 96-byte fixture now decodes
as version-9/10-records truncated at offset 94; version<6 too-old
refusal). Full suite on `main` after the merge: **3,450 OK / 25
expected skips**. The real `SuperMeatBoy.CT` loads with all 10 exact
labels, 10/10 supported, and the 897-byte trailer warning (local-only
reference test, skipTest when absent).

**Catalog delta** (local remeasure, run `blocked-catalog-rt3`, frozen
manifest and process bindings unchanged): **151/151 tables load** — the
one legacy-binary load error is cleared; total 117,624 -> 117,634,
supported 115,766 -> 115,776 (the 10 `SuperMeatBoy` records, 0 staged,
0 blocked), staged unchanged 59,642, blocked unchanged 1,858. The other
150 tables are byte-identical per-table: zero regressions.
`runtime_unverified` remains: the 10 AA records' real-game effect is
untested (standing gate; the owned-target proof is RT-6 scope).

### RT-4.4 value semantics (2026-10-23)

Package RT-4.4 of the reference-corpus closure cycle (roadmap
reference-table-100-roadmap.md; branch `native-rt4-4`, commit
`6ebdb8a`, merged to `main` 2026-10-23) closes the value-class rows
O6/O7/O8/O26 per the CE 7.5 `SetValue` conclusions:

- **O6 DROPDOWN_WIDTH (30 rows: P3R/v4/v5 9 each, P3Reload 3):** CE
  `SetValue` (MemoryRecordUnit.pas:3500-3503) parses the choice string
  with `StrToQWordEx` and stores it through the typed pointer — CE
  truncates an out-of-width choice instead of refusing it (choice '314'
  on a Byte writes low byte 0x3A). The width is no longer checked at
  plan time; `engine.parse_value` truncates every integer write to the
  record width (`(number & ((1 << size*8) - 1)).to_bytes(size,
  "little")`). Decimal mode parses a decimal regex first, then a hex
  fallback; hex mode stays hex-only and fails closed.
- **O8 DROPDOWN_EXPR (13 rows: Borderlands3-V10 12, P4G 1):** bracketed
  choices on simple-numeric records compile to `expression: True`, are
  validated by `parse_expression` at plan time (both the compiler and
  the engine plan validator, byte-identically) and are pre-resolved
  against the runtime symbol table before any write. The bracket
  condition is strict (starts `[`, ends `]`, length > 2), matching CE
  SetValue 3449-3450. Alternate-base hex choice IDs on decimal records
  are accepted as writable literals — a deliberate documented clean-room
  extension, because CE's `StrToQWordEx` (parsers.pas:248) would route
  a bare hex-looking decimal through the float path and error.
  Unparseable choices keep the refusal on writable records and become
  display rows on read-only dropdowns.
- **O7 STRING_SHOWASHEX (8 rows unblocked: DS2 2, HorizonForbiddenWest
  3, HorizonForbiddenWest (1) 3):** string records with ShowAsHex stage
  a `byte_array` value profile (hex byte display, ShowAsHex/
  ShowAsSigned/ShowAsBinary carried in properties). CE copies raw text
  on vtString (MemoryRecordUnit.pas:3534-3587); the byte-array staging
  is the documented clean-room interpretation of the O7 row.
- **O26 DROPDOWN_EMPTY (0 reference rows; class implemented and
  synthetically tested):** read-only dropdowns with empty or
  placeholder-only choice lists stage as display-only views (the `*`
  placeholder drops out, possibly-empty choices allowed) instead of
  refusing.
- **O11 CUSTOM_TYPE (6 rows) stays gated by design** (AP-08.7 gate;
  refusal messages pinned).

Plan metadata: `writable: False` (display-only row) and
`expression: True` (expression choice) markers on dropdown rows,
enforced byte-identically by both plan validators. Tests: 18 new in
`tests/test_native_value_semantics.py` (byte-exact engine-level pins on
memory.data/memory.writes — signed wraparound '-1' on 4 Bytes ->
`ff ff ff ff` displayed 4294967295, '70000' on 2 Bytes -> `70 11`,
decimal '01E7' on 2 Bytes -> `e7 01`, hex-mode fail-closed, expression
pre-resolution before any write, read-only empty-set write refusal, O7
byte-array roundtrip, O26 empty placeholder staging) plus pin updates
in `test_native_dropdown_separators.py`, `test_native_value_types.py`,
`test_native_compiler.py` and `test_native_engine.py` per lane-rules
6a. Full suite on `main` after the merge: **3,471 OK / 25 expected
skips**.

**Catalog delta** (local remeasure, run `blocked-catalog-rt44`, frozen
manifest and process bindings unchanged): **1,858 -> 1,807 blocked** of
117,634 (net -51; supported 115,776 -> 115,827; staged 59,642 ->
59,683; 151/151 tables load, zero compile errors). Exactly 51 rows
unblocked, all in the expected classes: O6 30, O7 8, O8 13. Zero newly
blocked rows. Eight rows change only their immediate block reason and
stay blocked on the pre-existing symbol-provider gate: DS2 25521/
25524/25526 (ShowAsHex string pointer records on the blocked `p`
provider), DS2 87558/87561/87563 (blocked `myPtr3`), DS2 87598 (blocked
`myPtr2`) and 小猫咪，大城市 id=3 (the empty-dropdown row now reaching
the blocked `CatValues` provider behind 小猫咪 id=2 `usemono`). No
plan-level providers involved; zero supported regressions.

### 0.16.4 field fix: trainer crash observability (Sinking City 2, 2026-10-24)

Field report (user testing of the 0.16.3 portable build, 2026-10-23;
debug log `The Sinking City 2 (0.16.3).ct2debug.log`, table
SHA-256 `f52e0d06…`, x64 controller against the x64 target
`TheSinkingCity2.exe`): on PC2 the trainer process (pid 10528) died
**silently mid wish-restore** — the last logged event was the TALENTPTR
aobscan at 18:49:31, and nothing followed: no engine-close, no
engine-blocked, no crash record. The restart attempt at 18:50:06 was
refused by the state lock while the game was still alive (the correct
fail-closed behavior). Recovery proof from the same session log: after
the game was restarted, session 12692 (19:16) restored TALENTPTR
successfully at 19:16:55, entry 15 IITEMS handled its transient
attach-time ScanMiss (the game was still loading) per-record, and the
user toggled without issue at 20:25.

Root-cause conclusion: every Python-level failure path in the trainer
logs an event (`engine-blocked`, `engine-close-failed`,
`attach-attempt-failed`, …) — none appeared, so the silent death is a
**hard exit** (native crash or external kill), not an escaped Python
exception. The TALENTPTR restore itself is not deterministically
broken (it worked on PC1 and on PC2's second attempt). The actual
defect is the missing crash observability of the windowed build:
stderr is unattached, no `sys.excepthook`/`threading.excepthook`
override, no `faulthandler`, and the 250 ms Tk poll callback called
`engine.poll()` without any guard — an escaping exception propagates
out of `mainloop()` and kills the process without a single byte of
evidence.

Fix (clean-room, minimal, four files):
- `debug_log.py`: `TrainerDebugLog.arm_crash_reporting()` installs
  (at most once per process) a `sys.excepthook` wrapper writing a
  `trainer-crashed` JSON event (error + full traceback + pid) and then
  delegating to the previously installed hook, a
  `threading.excepthook` wrapper writing `trainer-thread-crashed`
  (with the thread name), and `faulthandler` enabled on a dedicated
  append handle so native fatal signals (access violation, stack
  overflow, abort) dump every thread's Python stacks into the same log
  file. The crash handle is independent of `close()`, so evidence is
  written even after the engine tore the session log down. Arming
  emits no log event of its own; a re-arm (the startup retry loop may
  create several engines before the session engine is final) closes
  the previous handle.
- `ui.py::run_trainer`: arms crash reporting once the final engine
  exists — both entry points covered (frozen launcher, source CLI run
  command).
- `ui.py::TrainerWindow.poll`: wraps `engine.poll()` fail-closed — an
  escaping exception is logged as `poll-crashed`, the engine is
  blocked (writes refuse, the status line names the cause), and the
  250 ms tick keeps scheduling, so the window stays observable and
  recoverable.
- `engine.py`: the restore loop logs `restore-entry-start`
  (identifier + label) before each record's dependencies/enable, so a
  hard process exit mid-restore leaves the last in-progress entry
  identifiable in the debug log.

State-lock behavior is unchanged: the blocked restart while the target
was alive remained the correct fail-closed refusal; this fix only adds
the evidence that was missing.

Regression tests: `tests/test_native_sc2_crash_observability.py` (new,
8 tests): the excepthook writes `trainer-crashed` with the full
traceback; the threading hook writes `trainer-thread-crashed` with the
thread name; faulthandler is armed and survives session close; crash
evidence survives `close()` (the session log itself stays closed); the
hooks are installed once across instances and keep delegating to the
originals; a disabled log does not arm; the poll guard blocks the
engine, logs exactly one `poll-crashed`, and keeps the window ticking;
`restore-entry-start` precedes `wish-restored` for every restored wish.

Full local dev suite on the field-fix branch (CT2TRAINER_NASM set):
**3,479 OK / 25 expected skips, 0 failures** (previously 3,471/25
after the RT-4.4 merge). Merged to `main` on the field-fix branch
`native-0.16.4-sc2-field`; cut as 0.16.4 (build pending).

### RT-4.6 input legacy & authoring gaps (lane `native-rt4-6`, 2026-10-24)

Lane commit `839c1c6` on branch `native-rt4-6` (pinned base `c95c10b`),
merged to `main` on 2026-10-24 (merge commit `7c3149c`, clean three-way
merge over the RT-4.4 + 0.16.4 state, no conflict resolution needed).

- **R5 UNDEF_NO_REG / R6 UNDEF_LEGACY closure:** the `_dependencies`
  zero-candidate branch distinguishes "symbol registered nowhere" from
  "symbol has ambiguous providers". A pure-text registration survey
  (`_symbol_source_survey`: `registersymbol` / `registerlabel` /
  `registerSymbol` call forms including quoted names, line-anchored
  `label(...)`, `define(...)` + `{$define ...}`, positional `name:`
  labels, `aobscan*(...)` first argument) over the raw table source
  decides. No registration found -> actionable per-symbol report
  `Required symbol '<S>' is not registered anywhere in this table
  (referenced by '<record path>'): no record defines it and it is not a
  user-defined symbol. Import it as a user symbol with its target
  address, or add a record that registers it
  (registersymbol/registerSymbol/label/aobscan).`; registration found
  (or more than one supported provider) -> the generic `Required symbol
  has no unique supported provider: S.` stays byte-identical. The survey
  is fail-safe: malformed syntax can only add registration evidence,
  never remove it. The plan cannot make this distinction itself because
  `_block()` clears `provides`.
- **`st`/`st(N)` FPU-operand fold (2 reference rows):** the AA tokenizer
  folds the x87 operand per CE 7.5 Assemblerunit.pas:3283-3291 parity:
  bare `st` -> `st0`, exactly one digit `st(N)` -> `st0`-`st7`; `st(8)`
  and wider keep the bare token so the symbol machinery still blocks
  fail-closed.
- **User-symbol import:** `compile_table(user_symbols=...)`,
  `load_user_symbols(path)` (JSON: casefolded name -> 64-bit unsigned
  address; named, bounded, fail-closed refusals for non-mapping/oversized
  imports, non-text names, casefold duplicates, non-integer or
  out-of-range addresses, invalid symbol names, non-JSON or non-object
  files, and invalid address strings), CLI `--user-symbols FILE` on
  inspect/prepare/build. Plan field `user_symbols` (schema 2, emitted
  only when non-empty, keys sorted) carries the residual symbols no
  supported record provides (same residual rule as
  `user_defined_symbols`). Engine `_seed_user_defined_symbols` seeds UDS
  first, then user symbols, on init and every confirmed attach; an import
  overrides a table-level definition of the same name. Both plan
  validators (compiler `validate_plan` and the engine wrapper) refuse
  forged maps: shadowing record-provided symbols, out-of-range values,
  duplicates.
- **Documented deviations beyond the R5/R6 split** (lane audit): +2
  RiftApart `HeroHealthVFTable` and +2 Witcher3 `str_base` are
  legitimately unregistered -> new-style report; DS2
  `InventoryItemProperties_call_dest` and Horizon Forbidden West
  `Sleep` x2 stay generic (bare `call` targets). Lane classification
  audit over all 1,284 zero-candidate rows: 1,038 generic / 217
  new-style / 0 misclassified.
- **Known root-owned defect (out of lane scope) — RESOLVED 2026-10-26,
  no defect exists (root audit; see the audit section below):** the
  lane reported the pinned NASM 3.02 as mis-encoding the FSTP fpureg
  table entry (`x86/insns.dat:751` `FSTP fpureg [r: dd d8+r]`, measured
  `fstp st0` -> `DD D8`, expected `DF C0`). The audit against the Intel
  SDM instruction table and the pinned MIT iced-x86 decoder shows the
  expectation was wrong: **FSTP ST(i) is encoded as `DD D8+i`**
  (`DD D8` decodes as `fstp st(0)`; `DF C0` is FFREEP ST(0)). With the
  explicit `bits 32`/`bits 64` directives the pipeline always emits,
  every FST/FSTP/FLD register and memory form matches the Intel table
  byte-for-byte; the 0x66/0x67 prefixes seen in the lane's probe runs
  were artifacts of snippets without a `bits` directive (this NASM
  build defaults to 16-bit mode). NASM 3.02 does reject the
  parenthesized `st(N)` syntax outright (bare `st0`-`st7` only), which
  the tokenizer fold works around at link time. The two Witcher3
  `fstp st(0)` rows therefore link and assemble with correct bytes
  (DD D8); regression pins added in
  `tests/test_native_fpu_st_operand.py`.

Tests: 53 new — `tests/test_native_fpu_st_operand.py` (9, including the
runtime roundtrip `fcomip st(0), st(1)` -> `DF F1` enable write on
fixture memory with disable restore of the original bytes),
`tests/test_native_undefined_provider_report.py` (12) and
`tests/test_native_user_symbol_import.py` (32) — plus pin updates in
`test_native_creator_inspection`, `test_native_luacall_symbol_provision`
(x3) and `test_native_placeholder_aob` (the fixtures' symbols are
registered nowhere, so the new classification applies by design). Full
suite on `main` after the merge: **3,532 OK / 25 expected skips**
(baseline 3,479 + 53; clean re-run exit 0).

**Catalog delta** (local remeasure, run `blocked-catalog-rt46`, frozen
manifest and process bindings unchanged): **1,807 -> 1,778 blocked** of
117,634 (net -29; supported 115,827 -> 115,856; staged 59,683 ->
59,709; 151/151 tables load, zero compile errors). Exactly 29 rows
unblocked: `Lust from Beyond -F.CT` id=8 (`st`) and
Witcher3_Complete_Edition_or GOTY_4.02HF1_G25v2.CT x14 /
Witcher3_Complete_Edition_or GOTY_4.03_G25v2.CT x14 (per table: `st` 1
at id=10070 plus the cascade behind the now-supported 'Activate Player
Scripts' provider — player_ptr 11, companion_ptr 1, horse_ptr 1). Zero
newly blocked rows. 218 rows change only their block reason and stay
blocked on the same gate: all 218 move from the generic provider message
to the actionable per-symbol report (the lane's 217 over the RT-3
baseline plus the RT-4.4 reason-changed 小猫咪 id=3 `CatValues` row,
which now also qualifies); 0 rows move back to the generic form. No
supported regressions.

### RT-4.5 AA directive & script coverage (lane `native-rt4-5`, 2026-10-24)

Lane commit `92dd60e` on branch `native-rt4-5` (pinned base `c95c10b`),
merged to `main` on 2026-10-24 after the RT-4.6 merge (merge commit
`885a3b7`, clean three-way merge, no conflict resolution needed).

- **O12 AOBSCANREGION:** `aobscanregion(name, start, end, pattern)` is
  now supported with Type:Member symbol bounds resolved at runtime; the
  `dealloc` name-list follows CE 7.5 semantics — comma/whitespace
  split, silent unknown-name drop, 128-name / 128-character bounds, a
  wildcard takes no other names, numeric size tails tolerated. One
  deliberate divergence kept: cleanup touching foreign symbols or
  allocations stays refused by the ownership gate (documented, stricter
  than CE).
- **O15 USEMONO:** both envelope halves (static AA and Lua) now refuse
  `usemono()` with the named parity-scope refusal 'usemono targets a
  Cheat Engine newer than 7.5; out of parity scope.' (zero hits in the
  CE 7.5 tree).
- **O18 managed labels:** the managed-label regex admits the
  three-segment `Namespace.Class:BaseClass:Method` form via a `{1,2}`
  colon tail; two-segment, `::` and four-segment forms keep the
  established refusal.
- **O19 GLOBAL_INIT:** global DISABLE reset regions — a direct global
  cursor on an initialized global in DISABLE opens a no-op reset whose
  repeated literal bytes must equal the ENABLE initializer; empty
  regions accepted; changed bytes get the named
  changed-reinitialization refusal; non-literal/oversize/double/
  never-initialized/staged-readmem-under-cursor all named.
- **O20 NO_EXEC_PATCH:** symbol-only static envelopes — DISABLE-only
  `unregistersymbol` lines whose names are the record's own luaCall AOB
  symbols are admitted with the deterministic `symbol_only_disable`
  marker; the runtime skips the assembler receipt and releases exactly
  those owned symbols via two-pass `_release_owned_unregister` with
  named refusals; plan-level `one_shot` True vs record-level False.
- **O21 GLOBAL_INIT_LABEL:** label after consumed literal data closes
  the global region into the consumer program; label before data keeps
  the established refusal.
- **O5 CLEANUP_OWNED (diagnostics):** named symbol-handover refusals
  carry the single owning record id via `external_owners` at all three
  re-derivation sites (`compile_script` / `prepare_program` /
  `prepare_lua_program`). Pure-global records (whole body
  globalalloc/initializer/reset) get the canonical empty consumer
  program with a manager-less pool round trip
  (`global_alloc.empty_consumer_program`).

Tests: 30 new — `tests/test_native_global_reset.py` (17),
`tests/test_native_luacall_symbol_only.py` (5),
`tests/test_native_aa_named_refusals.py` (4) — plus pin updates in
`test_native_assembler`, `test_native_address_tokens`,
`test_native_managed_method`, `test_native_aa_literals` and
`test_native_lua_symbol_handover`. Full suite on `main` after the
merge: **3,562 OK / 25 expected skips** (baseline 3,532 + 30; clean
re-run exit 0).

**Catalog delta** (local remeasure, run `blocked-catalog-rt45main`,
frozen manifest and process bindings unchanged): **1,778 -> 1,743
blocked** of 117,634 (net -35; supported 115,856 -> 115,891; staged
59,709 -> 59,735; 151/151 tables load, zero compile errors). Exactly 35
rows unblocked: Subnautica_e67616 x28 (4 `aobscanregion` rows plus 24
provider-cascade rows now registered by the supported directive),
TheSinkingCity x2 (O19 id=14780, O21 id=258093), SOTTR x2 (O20
symbol-only envelopes), Resonance x1 (O19 id=14780), Shinkansen
Sunless Sea V1005 x1 (O18 Type:Member atom, id=112473), RDR2 x1
(id=48136). Zero newly blocked rows. Seven rows change only their block
reason and stay blocked on the same gate: ForgottonAnne id=0/103886
and 小猫咪 id=1/2 onto the named usemono parity-scope refusal;
Subnautica_e67616 id=89 onto the ownership gate (deliberate
divergence); Sunless Skies id=29 onto the trailing-tokens refusal;
TheSinkingCity id=258084 onto the changed-reinitialization refusal
(`bFastTravel`). No supported regressions.

### Trainer UI: Scripts view and row context menu (root, 2026-10-24)

User-requested feature (2026-10-24), implemented on branch
`native-0.17-ui-script-inspector` cut from `main` @ `42f7fb6`; UI-only
change — plan format, engine contract and catalog untouched.

- **`Scripts` view** (sixth filter chip; `VIEWS` in `ui_layout.py`
  5 -> 6, `FILTER_CHIP_COLUMNS_WIDE` 5 -> 6, the narrow 2x3 chip grid
  under 650 px width is now exactly full,
  `_VIEW_ROW_HEIGHT["Scripts"] = ROW_HEIGHT_SWITCH`): lists every plan
  entry with `kind == "script"` regardless of selected/supported —
  supported scripts as normal switch rows, blocked and unselected
  scripts as dim 48 px info rows with their exact reason; heading and
  value records hidden, group sections kept as structural rows.
- **Row context menu** (right-click `Button-3` on any row, or the
  existing 400 ms long-press, which now opens the menu instead of the
  Info dialog directly): "Script preview" and "Copy script text"
  (both only when the entry carries executable source), "What is
  happening here" (assessment dialog), "Details" (the existing Info
  dialog, content unchanged). Works on switch, value, section and dim
  info rows alike.
- **Pure builders** in the new `src/ct2trainer/native/ui_script_view.py`
  (no Tk, no engine): `script_backing()` classifies the executable
  form (`program` / `lua_program` / `global_program` / `operations` /
  None — blocked records carry no executable source by plan
  contract); `script_preview()` returns (window title, body) — the
  raw `source` text for program/Lua/global entries (exactly what will
  run) and, for operation lists, the normalized phases rendered one
  operation per line; `entry_assessment()` renders the deterministic
  plain-language read from plan metadata: status (supported / not
  selected / staged pending-or-satisfied via the live applied set /
  blocked), last action error (window-supplied), converter reason,
  staged gate with provider labels, program form with bitness,
  enable/disable operation counts and capabilities, one-shot flag,
  provides/requires, depends-on (via `dependency_ids`) and
  required-by (via `provides` intersection with other entries'
  `requires`), activation-set summary, source hotkey count and the
  runtime-verification flag. Both dialogs are read-only `ScrolledText`
  `Toplevel`s on the existing dark palette; "Copy script text"
  reports in the status line.
- Docs updated in the same change:
  `documentation/trainer-ui-design.md` (D3/D7/D8/D9 updates + new
  section 8), `documentation/usage.md` (chips + context-menu usage
  guide), `tests/deck/compatibility-matrix.md` (touch checklist and
  layout description).

Tests: 25 new — `tests/test_native_ui_script_view.py` (23: backing
detection per form, exact preview titles/bodies for all four forms,
pinned assessment texts for supported/staged-pending/staged-satisfied/
blocked/unselected/value/heading/one-shot/activation-set entries),
`tests/test_native_ui_rows.py` (+2: Scripts view lists every script
record only; headings and values hidden) and
`tests/test_native_ui_layout.py` (`window_columns` wide mode 5 -> 6,
docstrings). Full suite on the branch: **3,587 OK / 25 expected
skips** (baseline 3,562 + 25; clean run exit 0). Catalog remeasure
(run `blocked-catalog-ui-scripts`, frozen manifest and process
bindings unchanged): **zero delta** vs `blocked-catalog-rt45main` —
151/151 load, 117,634 total, 115,891 supported (59,735 staged),
1,743 blocked, zero compile errors, zero newly blocked/unblocked,
zero reason changes (UI-only change, plans byte-identical). The
feature ships in the 0.17 build, cut after the remaining RT-4.x
merges (RT-4.2 1,085) per the user decision 2026-10-24.

### NASM 3.02 FSTP encoding audit (root, 2026-10-26)

Root audit of the "FSTP defect" recorded by the RT-4.6 lane (bullet in
the RT-4.6 section above). Result: **no defect in the pinned NASM
3.02; the original "expected" encoding was wrong.**

- **Pin integrity:** `.tools/native-tools/nasm.exe` sha256
  `04ec2385879f7e1c45dbe76c4020970555de48eeb97c23f59620ede061328f51`
  = the manifest executable hash; a fresh download of the official
  archive `nasm-3.02-win64.zip` (nasm.us) hashes to
  `161d0bfaff53c2f9e9f3e69fd0672323ebabafd1268976a5cec11be92a19aee7`
  = the manifest win64-zip hash, and its `nasm-3.02/nasm.exe` member
  hashes to the same `04ec2385...`. `nasm -v` reports "NASM version
  3.02 compiled on Jun 28 2026". The pin is the genuine official
  build; the identical FSTP/FST lines exist in upstream NASM master
  (`x86/insns.dat`), so any table error would be upstream-wide.
- **Intel SDM instruction table (reference, Dec-2023 revision):**
  `FSTP ST(i)` = `DD D8+i`, `FST ST(i)` = `DD D0+i`, `FLD ST(i)` =
  `D9 C0+i`; memory forms `FSTP m32` = `D9 /3`, `FSTP m64` = `DD /3`,
  `FSTP m80` = `DB /7`, `FST m32` = `D9 /2`, `FST m64` = `DD /2`,
  `FLD m32` = `D9 /0`, `FLD m64` = `DD /0`, `FLD m80` = `DB /5`. The
  pinned MIT iced-x86 decoder agrees independently (`DD D8` ->
  `fstp st(0)`, `DD D0` -> `fst st(0)`, `D9 18` -> `fstp dword
  [eax]`, `DD 18` -> `fstp qword [eax]`, and `DF C0` -> `ffreep
  st(0)` — the "expected" `DF C0` is in fact FFREEP ST(0)).
- **Measured with the pinned binary:** with the explicit
  `bits 32`/`bits 64` directives that CT2Trainer always emits
  (assembly generation in `aa_program.py` starts every program with
  `bits {bitness}`), every probe instruction matches the Intel table
  byte-for-byte: `fstp st0` -> `DD D8`, `fstp st1` -> `DD D9`,
  `fst st0` -> `DD D0`, `fld st1` -> `D9 C1`, `fadd st1` -> `D8 C1`,
  `fcomip st0, st1` -> `DF F1`, `fstp dword [eax]` -> `D9 18`,
  `fstp qword [esp]` -> `DD 1C`, `fst dword [eax]` -> `D9 10`,
  `fld qword [eax]` -> `DD 00`.
- **Root cause of the false alarm:** the lane's probe snippets
  omitted the `bits` directive; this NASM build defaults to 16-bit
  mode (control: bare `mov eax, 1` -> `66 B8 01 00 00 00`, `mov
  dword [eax], 1` -> `67 66 C7 00 01 00 00 00`), which adds 0x66/0x67
  operand/address-size prefixes to every instruction — the source of
  the unexplained `0x67` prefixes in the earlier readings. No
  CT2Trainer program ever assembles without the bits directive, so
  the trainer payload was never affected.
- **Consequence:** the two Witcher3 `fstp st(0)` rows (one per 4.0x
  table) assemble correctly end-to-end (token fold `st(0)` -> `st0`,
  then `bits 32` program -> `DD D8`); no re-pin, no local patch, no
  compiler-side workaround needed. New regression pins:
  `tests/test_native_fpu_st_operand.py` (+3: assembler-level byte
  pins for the FSTP/FST register and memory forms over the pinned
  binary with explicit bits directives, plus a full-pipeline engine
  roundtrip of the exact corpus line `fstp st(0)` -> `DD D8` enable
  write with disable restore). Full local suite after the change
  (CT2TRAINER_NASM set): 3,590 OK / 25 expected skips
  (baseline 3,587 + 3, clean run exit 0); catalog remeasure
  `blocked-catalog-nasm-fstp-audit` zero delta vs
  `blocked-catalog-ui-scripts` (docs + tests only, no functional
  change).

### RT-4.3 address expression & identifier dialect (lane `native-rt4-3`, 2026-10-26)

Lane work (branch `native-rt4-3`, base `4b9f359`) executed to
completion by the root integrator after the lane subagent stalled;
rebased onto `main` @ `29adebb` with four conflicts resolved:
`address_expression.py` keeps main's bounded `{1,2}` managed-label
tail from RT-4.5 (O18) plus the lane's `is_managed_label`,
`_HYPHEN_MODULE` (negative lookahead) and `_DIGIT_LEADING_SYMBOL`
atoms; `aa_program.py` keeps the lane's `_HYPHEN_MODULE_OPERAND`
(tokenizer level, no lookahead) plus main's `_ST_REGISTER`;
`tests/test_native_address_tokens.py` keeps main's pinned four-segment
refusal row; `tests/test_native_managed_method.py` keeps main's
three-segment admission and four-segment refusal with the merged
RT-4.5/RT-4.3 comment.

- **O1 RELADDR_SKIP (331 class, 195 rows cleared):** a
  relative-address record whose intermediate ancestors are addressless
  script/value records now skips them and adopts the nearest
  address-bearing ancestor, staging `address="(base)+offset"` with
  `address_profile="expression/v1"` and no symbol requires. The WP-38
  provider-group shape keeps its named relative refusal. Forged or
  dangling markers fail closed at the plan gate.
- **O9 RELADDR_NO_ANC (10 class, 8 rows cleared):** relative records
  with no static address-bearing ancestor stage as
  address-required-at-runtime — the group heading carries
  `runtime_base_target=True` and the value carries
  `runtime_base_required=True` plus `runtime_base_anchor=<heading id>`;
  the plan cross-check (`_runtime_base_marker_ok`) refuses forged or
  dangling markers; the engine's `set_dynamic_address` writes the
  anchor only from a supported addressless `kind=script` writer scope,
  with named refusals for non-anchor records, out-of-range values and
  missing bases.
- **O3 PTR_OFFSET_HEX (53 class, 51 rows cleared):** pointer-offset
  slots that are supported address expressions stage verbatim and
  resolve against the live symbol table at activation
  (`_resolve_pointer_offset` expression branch); hex literals are
  unchanged and malformed forms keep the expression-aware refusal
  ("Pointer offset must be a hexadecimal integer literal or a
  supported address expression.").
- **O10 SYM_CHARS (8 class, 5 rows cleared + cascades):** digit-leading
  symbol names (`8PathSteal`, `20XX`) and dot-bearing names are
  admitted per the CE `label()` contract — `validate_symbol` accepts
  `[A-Za-z0-9_.]+` and refuses only fully-hex names (the ambiguous
  `val('$'+name)` case); the `address_expression` tokenizer gains the
  `_DIGIT_LEADING_SYMBOL` atom (a non-hex character must follow the
  leading digit run, so fully-hex tokens stay integers) and the
  `_HYPHEN_MODULE` atom (hyphen module basenames; the trailing negative
  lookahead keeps `.exe`/`.dll`-qualified export atoms whole).
  Provider-lookup cascades on now-parseable symbol names cleared 90
  further rows.
- **O23 QUOTED_ATOM (1 row, stays blocked):** quoted atoms must be
  module basenames; the refusal now names the offending token
  ("Quoted atom '$proces' must be a module basename (.exe/.dll)."),
  a reason-changed row, still blocked.
- **O27/O4 Type:Member and trailing-token atoms (38 rows cleared):**
  multi-segment `A:B:C` and `Namespace.Class:BaseClass:Method` managed
  labels (bounded `{1,2}` tail per RT-4.5 O18) resolve through the
  injected IL2CPP resolver with the per-label named refusal
  ("IL2CPP resolver returned an invalid address for A:B:C." when the
  live binding is missing); the Sunless Skies O27 row cleared.
- **O13 INDIRECT_DATA (5 rows cleared):** directive-aware string data
  bytes — `db` one ANSI byte per char, `dw` UTF-16LE words of any
  length, `dd`/`dq` ANSI chars packed little-endian and zero-padded
  into one unit (CE string semantics); the external-literal engine
  path admits the pure-literal program as committed-RW data with
  sealed per-block permits and the byte-exact disable restore.

Tests: dedicated `tests/test_native_address_expression_dialect.py`
(+20: export-atom tokenization incl. the
`NativeHookFixture.exe.fixture_result` suffix-preserving case,
digit-leading/dot/hyphen grammar, O3 plan + engine chain with
forged-slot fail-closed, O1/O9 staging E2E with forged markers, O27
resolver E2E, O13 byte-exact engine writes) plus pins in
`test_native_address_tokens.py` (+2), `test_native_compiler.py` (+1),
`test_native_pointer_offset_forms.py` (+2),
`test_native_single_quote_data_literals.py` (+2),
`test_native_assembler.py`, `test_native_managed_method.py`,
`test_native_user_defined_symbols.py`,
`test_native_user_symbol_import.py` (O10 identifier-contract pins),
`test_native_dynamic_address_provider.py`,
`test_native_process_aob_label.py`,
`test_native_aa_literals.py`. Lane final suite: 3,613 tests, only the
3 known path-dependent non-main failures, 25 expected skips. Full
suite on `main` after the merge: **3,613 OK / 25 expected skips**
(clean run exit 0; merge-base baseline 3,590). Catalog remeasure (run
`blocked-catalog-rt43-main`, 2026-10-26, frozen manifest and process
bindings unchanged): **1,743 -> 1,351 blocked** of 117,634 (net -392;
supported 115,891 -> 116,283, staged 59,735 -> 59,868; zero load
errors, zero newly blocked rows; 12 rows reason-changed, all still
blocked and explained). Composition of the 392 unblocked rows: O1 195,
O3 51, O4/O27 atoms 38, O9 8, O13 5, O10 direct 5 plus 90 dependent
symbol/provider rows; leading per-table unblocks: Octopath_Traveler2
193, DS2 33, Cyberpunk 30, SOTTR 11, Callisto V1.1 9,
SandFallFinalFRF 40 across the five variants, LikeaDragonIshin pair
15. The residual O1/O9 rows (136 + 2) keep their terminal reason:
their chain carries no static address-bearing ancestor — the base is
supplied by an addressless runtime script (RT-4.2 runtime provider
model); the O1/O3/O4/O9/O10/O13 grammar roots they carried are fixed.

### RT-4.2 runtime provider model (lane `native-rt4-2`, 2026-10-27)

Lane work (branch `native-rt4-2`, base `0a471a2`, single commit
`9e092dc`; the original lane session stopped after a status-only reply,
the relaunched session completed the WIP that root had pre-verified:
compiler.py, engine.py, lua_symbol_providers.py,
tests/test_native_undefined_provider_report.py).

- **R3 KEEP_FIRST_FALLBACK:** when the kept (document-order first)
  provider of a non-compatible duplicate-provider set is itself blocked
  for an unrelated reason, a dependent record re-resolves against the
  keep-first scope and the first still-supported candidate takes over
  the requirement (the dependent's activation ordering follows that
  provider, so static resolution and runtime registration stay in
  agreement). Single-candidate symbols are unaffected (the classic
  generic reason stays), and the shared-global (compatible) duplicate
  branch keeps its ambiguity refusal. Catalog-neutral on the corpus at
  this stage: no blocked keep-first provider row exists.
- **R4 MIXED_DIALECT_RELEASE:** release evidence is also collected from
  the `kind == 'asm'` parts of the [DISABLE] phase — the AA
  `unregistersymbol(` form, multi-name per call (CE 7.5 splits the
  argument list on commas/whitespace, autoassembler.pas:2492), the
  wildcard `*` contributes no named evidence and scalar trailing
  arguments (true/false/nil) are excluded. The strict-pair Lua
  `unregisterSymbol` regex is unchanged and stays the only Lua release
  evidence (the CE handler gates on parameters == 1,
  LuaHandler.pas:5292 — a 2-/3-argument Lua call is a no-op). This
  unblocks records whose Lua side registers the symbol and whose
  `{$asm}` envelope releases it in the AA form (the corpus shape behind
  the 286-row R4 delta).
- **R7 API_EXPORT_REGISTRY:** a bounded Windows API export registry —
  bare `call` targets in the registry (GetAsyncKeyState, FindWindowA,
  both user32.dll; registry bound 1..32 entries, growth = casefolded
  entries) compile to supported records carrying the exact `api_exports`
  plan marker (export spelling -> module basename); both plan validators
  refuse forged markers (bounded nonempty mapping, PE basename modules,
  must reference a record requirement, no duplicate casefold names);
  the engine resolves each export against the attached target's live PE
  export table at link time
  (`ProcessMemory.resolve_export`, memory.py:844) with the byte-exact
  5-byte relative call encoding; a live registered symbol of the same
  name always wins without re-resolution, the bare name never enters
  the shared symbol map, and an absent export fails closed with a named
  refusal before any target memory is touched (the failed enable stays
  visibly inactive and is not a saved wish). Disable retains the
  allocation (retention policy, same contract as
  `test_native_allocation_only_enable`).

Tests: dedicated `tests/test_native_rt42_runtime_provider.py` (865
lines, 21 tests: R3 plan 4 incl. the shared-global ambiguity pin, R4
plan 3 + extractor 6 incl. wildcard and scalar-tail exclusions and the
MAX_PROVIDERS valve, R4 engine 1 full roundtrip, R7 plan 3, R7 validate
1 / 7 sub-cases forged markers, R7 engine 3) plus the R7 pin migration
in `tests/test_native_undefined_provider_report.py` (+1, 1 -> 2: the
supported registry row pins `api_exports`, `requires` and empty
`dependency_ids`; the outside-registry row keeps the generic reason).
Lane final suite: Ran 3,635 / 3,632 OK / 25 skipped (only the 3 known
path-dependent non-main failures). Full suite on `main` after the
merge: **3,692 OK / 25 expected skips** (merge commit `bb86983`).
Catalog remeasure (run `blocked-catalog-rt42-main`, 2026-10-27, frozen
manifest and process bindings unchanged):
**1,351 -> 1,053 blocked** of 117,634 (net -298; supported 116,283 ->
116,581, staged 59,868 -> 60,161; zero load errors, zero newly blocked
rows; 28 rows reason-changed, all still blocked and explained — the
reason advances to the next unresolved bare target after the resolved
one: Sleep 24, ShowWindow 2, PlayerCharacter 1, and DS2 id 25478 whose
resolved Trampolines provider exposes the missing user label
UseItem_skip). Composition of the 298 unblocked rows: R4 Lua runtime
symbol providers 286 — DS2 118 (myPtr 44, myPtr3 28, myPtr2 17,
g_GameModule 10, g_DSPlayerSystem 8, Trampolines 4, g_* globals),
HorizonForbiddenWest 82 per copy (BoardGameBoardUnit 20,
LevelBasedXpArray 10, mProperties 10, g_GameModule 11, Trampolines 7,
g_* and component symbols), ForgottonAnne dMoveValueMultiplier 2,
Witcher3 bIsLevel 1 per copy — now staged for runtime resolution; R7
GetAsyncKeyState bare-call rows 12 (ForgottonAnne 7, trine2 3,
Witcher3 1 per copy) supported with the api_exports plan marker and
link-time export resolution; R3 catalog-neutral. 288 of the 298 rows
are now staged and 10 plain supported, plus 5 previously
supported-plain rows moving to staged (the record's address now
resolves through a supported runtime provider at activation: HFW
'Disable All Bound Checks' x2 copies via the [ Initialize ] script,
trine2 x3 via the newly supported parent script).

Open items carried (not wired this lane):

- **R7 entry-patch install contract:** a bare `call` as the entry patch
  of an owned allocation is plan-supported but refused at install by
  the pinned return-context contract
  (`tests/test_native_debug_coordinator`); the corpus-realistic shape
  is a cave trampoline with a `jmp` entry, which is what the engine
  tests cover. Plan-level catalog classification is unaffected.
- **autoAssemble arg2 host parity:** the CT2Trainer Lua host requires a
  falsy second argument (targetSelf guard), while CE 7.5 also accepts
  the corpus's table `disableInfo` as arg2 (LuaHandler.pas:2853; corpus
  form `autoAssemble(body, false, disableinfo)`). Recorded open, no
  behavior change this lane.
- **API-export registry scope:** deliberately minimal (2 entries,
  user32.dll only); the bounded 1..32 marker contract is in place, so
  extension is a registry-entry change, not a contract change.
- **Live export table unverified on real game processes** (owned-target
  evidence only; the fixture export table is synthetic).

RT-4 is complete; the residual blocked rows carry table-side symbols
registered only by the tables' own runtime Lua (globals outside the
clean-room provider set), user labels, bare targets beyond the bounded
API-export registry (Sleep, ShowWindow, ...) and the deliberate gates
(thread capability, cleanup-ownership, addressless ancestors).

### RT-5 item A: embedded `<Files>` extraction and Lua surface (lane `native-rt5-a`, 2026-10-28)

The embedded-`<Files>` extraction and the surrounding Lua surface landed
(merge `479977c`). A new clean-room module
`src/ct2trainer/native/embedded_files.py` implements the CE-7.5 dual-branch
codec: an exact `Encoding="Ascii85"` attribute decodes the CE-alphabet
Ascii85 text to a raw-deflate stream carrying a 4-byte little-endian size
prefix that must match the remaining payload; any other or missing
`Encoding` value takes CE's hex branch (hex text -> raw deflate, read until
EOF, no size prefix), verified against `luafile.pas::createFromXML`. The
per-file content bound is 4 MiB (one `readStringLocal` call must return the
whole file; it tracks the per-call transport limit); the per-table total
stays at 16 MiB.

`table.py::_parse_embedded_files` decodes every entry fail-closed — one
undecodable entry aborts the table load with a named `TableError`;
`EmbeddedFile` + `Table.embedded_files` project through `to_dict`. Duplicate
names are tolerated (CE table-load parity). The compiler emits
`embedded_files` casefold-sorted, only when non-empty; both plan validators
re-derive hash and size from the stored text (schema-1 plans cannot carry
them). The engine seeds `_embedded_files` / `_embedded_by_name` at init via
`setdefault` (case-sensitive exact-name, first-occurrence-wins).

`lua_host` adds `findTableFile`/`FindTableFile` (nil when absent; dual
`stream.memory` / `file.Stream` access shapes), `readStringLocal`
(token-based `ct2tf:`/`ct2ss:`, strict UTF-8), the `stringstream.*` surface
(create/copyFrom/dataString/size/destroy, per-scope registry, 256-object /
16 MiB bounds), `tablefile.delete` and `createTableFile` fail-closed refusals,
and the stringlist `Text` getter/setter (CRLF-to-LF, positional split keeping
empty lines, one trailing newline does not add a phantom item, destroy). A
`load`/`loadstring` compat wrapper restricts to string chunks in text mode
(function-chunk and binary-mode refused); `dofile`/`loadfile`/`coroutine`
stay nil. The stringlist `Text` setter had a `gmatch` bug (no captures returns
matched strings, not positions) fixed with a find-based positional loop.

Two `readStringLocal` deviations from CE `readStringEx` are documented and
pinned: omitted/negative maxsize returns the full content (CE defaults to 50
bytes), and there is no NUL truncation because the embedded content is the
asset itself (CE stops at the first NUL).

Tests: `tests/test_native_rt5_embedded_files.py` +53 (codec roundtrip over
all tail lengths + hex-branch roundtrip + exact named decode refusals;
`validate_embedded_files` forgery matrix + hex acceptance + duplicate
tolerance + 64-file / 16 MiB bounds; table-load contract with hex-branch
positive + invalid-hex named refusals + duplicate tolerance + per-file and
total bounds; plan projection casefold-sorted + both validators'
forged-hash/size/schema-1/hex-entry; end-to-end P5 table-Lua shape with a
byte-exact 4641 write and disable restore plus the engine registry seed; the
RiftApart record shape tFileList -> createStringStream -> copyFrom ->
stringlist.Text -> loadstring; readStringLocal maxsize and NUL semantics;
invalid-UTF-8 named refusal; casefold-duplicate case-sensitive resolution;
exact-duplicate first-occurrence-wins; string-stream-token readStringLocal;
12-case refusal matrix with zero memory writes) plus pin updates in
`test_native_lua` (sandbox `load`/`loadstring` wrapper),
`test_native_rt5_no_effect_register` (`<Files>` no longer in the omitted
warnings, exact `embedded_files` projection) and
`test_native_table_completeness` / `test_native_user_defined_symbols`
(`embedded_files` in the completeness contract).

Verification: focused 221 tests across 5 files OK; full suite on `main` after
the merge **3,745 OK / 25 expected skips** (baseline 3,692). Catalog remeasure
(run `blocked-catalog-rt5a-main`, frozen manifest and process bindings
unchanged): **zero delta** vs `blocked-catalog-rt42-main` (151/151 load,
117,634 total, 116,581 supported (60,161 staged), 1,053 blocked, 0 compile
errors, 0 newly blocked, 0 reason-changed). The 9 reference files with a
non-empty `<Files>` section (7 distinct games: P5Strikers + copy, RiftApart,
Octopath2, DeathStrandingDC + compatibility, Cronos, Resonance, SinkingCity)
gain `embedded_files` in their plans; zero blocking-status movement.
`runtime_unverified` remains: the embedded-file record effects are untested on
a live target.

Open items carried (not wired this lane): none - all RT-5 item A acceptance
criteria met.

### RT-5 item C: bounded process-info Lua API family (lane `native-rt5-c`, 2026-10-28)

The bounded process-info Lua API family landed (commit `0167825`, merged to
`main`). Eleven APIs implement the CE 7.5 process-info surface under the
clean-room single-target model — every API answers only from the attached
target (plan process binding, attached pointer width, target module table,
bounded memory disassembly); no OS process or module enumeration beyond the
target:

- `getProcessIDFromProcessName`: exact or casefold match against the plan
  process binding returns the attached target pid, anything else 0
  (documented deviation from CE 7.5 answering nil; the corpus tolerates both
  shapes).
- `getProcessList`: single-entry pid->name map resolving the `pl[pid]` and
  `pairs()` corpus shapes (documented single-target bound).
- `getAutoAttachList`: inert per-scope singleton stringlist, fresh per host
  run, reset in `cancel_resources`.
- `getOpenedProcessID`: one-line passthrough alias of `getOpenProcessID`.
- `getSettings`: inert settings object; `Value` answers '' for any missing
  key (CE parity for a missing registry value); writes stored on the object
  and discarded; non-string section is a named refusal.
- `integerToUserData`: identity — addresses are plain integers in the host
  value model.
- `targetIs64Bit`: pointer width 8 -> true, 4 -> false; no arguments.
- `enumModules`: single-module answer with Name/Address/Size/Is64Bit/PathToFile;
  PathToFile falls back to the EXE name when the memory backend reports no
  image path (documented deviation; covers the GoW `for i=1,#modList` shape).
- `disassemble`: bounded iced-x86 exposure over target memory; the CE line
  shape `<8-digit hex address> - <hex bytes> - <opcode operands>` in the
  pinned iced Intel syntax (documented deviation from CE's uppercase style);
  optional second argument count 1..4096 returns the per-instruction line
  list (documented clean-room extension, no corpus usage); named refusals
  for argument count, count bound, invalid instruction and bounded read
  ending first.
- `stringlist_add`: the CE `strings_add` startup-global alias, list-first
  argument order, driving the owned dot-call `.add` contract, returning the
  new 0-based ordinal; named refusal for non-string-list and destroyed list.
- `getCEVersion`: pinned constant string '7.5' (ROOT DECISION; documented
  deviation from CE's number answer; tables use it as a CE-version gate).

Wiring exactly like item A: table-scope `TABLE_LUA_READ_ONLY_NAMES` += the
five dispatch names, record-scope function list += five,
`_ReadOnlyBroker._READS` += five so every pure query is admitted under
syntax checking (all 11 are pure reads, admissible in both the live pass
and the `_disposable_check` syntax-check pass). Every out-of-profile call is
a named refusal with zero memory writes and no applied record. No plan
fields and no engine path changes.

Tests: `tests/test_native_rt5_process_info.py` +23 (byte-exact pid/count/
shape markers via writeInteger read-back, x86 plan plus pointer_size=4 memory
for the 32-bit targetIs64Bit/enumModules/disassemble behavior, byte-exact
disassemble lines incl. the 5-byte mov and the 2-line count form, 14-case
refusal matrix plus 3 standalone disassemble refusals with zero memory
writes and no applied record, out-of-scope names still refused, table-scope
allowlist admits all five dispatch reads with a clean bootstrap); focused
23 OK. Full suite on `main` after the merge **3,790 OK / 25 expected skips**
(baseline 3,767).

Verification: catalog remeasure (run `blocked-catalog-rt5c-main`, frozen
manifest and process bindings unchanged): **zero delta** vs
`blocked-catalog-rt5a-main` (151/151 load, 117,634 total, 116,581 supported
(60,161 staged), 1,053 blocked, 0 compile errors, 0 newly blocked, 0
reason-changed). 44 of the 151 reference tables reference at least one
item-C API (getCEVersion 27 tables / 36 calls, getProcessIDFromProcessName
19 / 35, getProcessList 7 / 14, getOpenedProcessID 6 / 8, getAutoAttachList
5 / 5, targetIs64Bit 5 / 32, enumModules 5 / 6, disassemble 3 / 11,
stringlist_add 3 / 3, getSettings 2 / 4, integerToUserData 2 / 4); the
catalog is unaffected because it is static plan-level and the APIs are pure
runtime host reads. `runtime_unverified` remains: the API answers are
untested on a live target.

Open items carried (not wired this lane): none - all RT-5 item C acceptance
criteria met.

### RT-5 item C2: dynamic addresslist records + custom AA directives (lane `native-rt5-c2`, 2026-10-29)

Dynamic addresslist records and custom AA directives landed (commit
`dbfdcc2`, merged to `main` as `dde9f04`):

- `createMemoryRecord` (AddressList / `getAddressList()` / the built-in
  AddressList index) creates engine-owned session journal entries with
  synthetic IDs above 2**31 - the state store refuses them, so they are
  never persisted; the journal is cleared on target exit and close and
  bounded at 4096 entries.
- The record surface implements the CE MemoryRecord runtime contract the
  corpus uses: Description/Type/Address (integer or expression text
  stored verbatim and re-resolved at read/write time)/Script/Parent
  (self-parent and cycle refusals; deleting a parent promotes children to
  the grandparent)/Child[i] 0-based with out-of-range nil/Offset[i] +
  OffsetText[i] bounded by OffsetCount/Count/Index/OffsetCount/isDynamic/
  Value read-write for vtByte..vtDouble with the named
  out-of-target-range refusal/inert display keys (DropDownList/Aob
  display fields, Color, flat drop-down flags).
- Journal OnActivate/OnDeactivate: 'ct2fn:<n>' function tokens kept in
  the registering host's per-host registry; fired on the real Active
  transition from that host; a stale or cancelled scope logs
  `dynamic-callback-stale` and contains the failure (GoW shape).
- Plan-record OnActivate/OnDeactivate: session-stored tokens fired from
  the shared enable dispatch (after the effect is applied) and the
  disable path (before the record Lua scope closes); plan display
  mutations (Color/Options/ShowAsHex/DontSave/Collapsed/isGroupHeader,
  DropDownList/Aob display fields) are session-stored - the compiled
  plan is untouched.
- `getCEVersion` now answers the number 7.5 (CE 7.5 LuaHandler
  pushnumber parity; the corpus gates numerically - Borderlands3/
  Cygni 'getCEVersion() < 7.x', DS2/HFW 'CEVersion ~= getCEVersion()' -
  and the string usages coerce through Lua; supersedes the item-C
  string pin, tests updated).
- Addresslist lookups: getMemoryRecord (integer = flat 0-based position,
  string = casefolded description per CE getRecordWithDescription
  semantics, absent answers nil), getMemoryRecordByID numeric-string
  coercion, casefolded getMemoryRecordByDescription,
  Count/MemoryRecord[i] out-of-bounds nil, inert selection no-ops
  (SelectedRecord/getSelectedRecord/setSelectedRecord).
- registerAutoAssemblerCommand/unregisterAutoAssemblerCommand:
  table-scope custom AA directive registry (uppercase name ->
  'ct2fn:<n>' token; re-registration replaces; the registry dies with
  the table scope; built-in directive names refused with 'AA directive
  name reserved'; record-scope registration refused named; invalid
  arguments refused named). Expansion runs in `prepare_program` after
  nested-assembly inlining: a line whose uppercased text before the
  first '(' equals the registered name is replaced by the callback
  result (argument = text between the first '(' and the last ')',
  original case; {$define} tokens substituted, word-boundary,
  case-insensitive); CRLF split; nested reprocessing in the same pass;
  nil/empty deletes the line (corpus guard idiom 'if syntaxcheck then
  return end' in the syntaxcheck pass); bounded at 1 MiB result / 4096
  produced lines; strict no-op when no registry is registered, keeping
  every existing plan byte-identical; validate_program/preflight/
  dry_link/link all revalidate against the same registry; nested-
  assembly + custom-directive programs are refused named (no
  composition).
- The helper-install (table-source replay) no-op set extends to the
  journal/session mutation names (record.set, record.delete,
  record.reparent, record.offsetSet/offsetTextSet,
  addresslist.createMemoryRecord, addresslist.setSelectedRecord,
  registerAutoAssemblerCommand, unregisterAutoAssemblerCommand) - the
  live table-scope bootstrap already ran them.

Tests: new `tests/test_native_rt5_dynamic_records.py` +27 (journal happy
path + plan byte-identity, AddressList/getAddressList forms, Child/
Offset 0-based + Delete/destroy/removeFromParent, value read/write,
refusal matrices, GoW OnActivate/OnDeactivate shapes + failure
containment, vtAutoAssembler enable/disable + bad-script refusal,
custom directive end-to-end + replace/unregister + reserved names +
invalid args + registry dies with scope, syntaxcheck refusals,
_expand_custom_commands unit + prepare_program revalidation, journal
lifecycle) plus pin updates in `test_native_rt5_process_info.py`
(getCEVersion number pin; out-of-scope list moved to C2),
`test_native_lua.py` (record.set helper-install no-op subcase),
`test_native_rt5_no_effect_register.py` (getMemoryRecord now supported,
refusal pin superseded), `test_native_table_lua_bootstrap.py`
(record.set records the engine named refusal),
`test_native_aa_literals.py` (prepare_program signature). Focused 27 OK.
Full suite on `main` after the merge **3,817 OK / 25 expected skips**
(baseline 3,790).

Verification: catalog remeasure (run `blocked-catalog-rt5c2-main`,
frozen manifest and process bindings unchanged): **zero delta** vs
`blocked-catalog-rt5c-main` (151/151 load, 117,634 total, 116,581
supported (60,161 staged), 1,053 blocked, 0 compile errors, 0 newly
blocked, 0 reason-changed) - the catalog is static plan-level and the
C2 surface is runtime host behavior. `runtime_unverified` remains:
journal record effects and custom-directive expansion are untested on a
live target.

Open items carried (not wired this lane): none - all RT-5 item C2
acceptance criteria met.


### RT-5 item D: onOpenProcess/onTableLoad callback dispatch (lane `native-rt5-d`, 2026-10-29)

The table's onOpenProcess/onTableLoad callback dispatch landed
(commit `fb1253b`, merged to `main` as `9294bb8`):

- Hook: inside the `meta['executed']` branch of
  `TrainerEngine._run_table_lua_bootstrap`, after the
  `table-lua-executed` event - refused or failed bootstraps retire
  the scope and skip the dispatch.
- CE sequence: `onOpenProcess(processId)` first with the attached
  target PID (`self.memory.pid` as a Lua number - assigned before the
  bootstrap call, always available at the hook site), then
  `onTableLoad(before)` with the Lua literal `false` (documented
  bounded deviation: the once-per-attach bootstrap model has no
  before-load phase, so the callback only ever sees false).
- Each callback is invoked by one pcall-wrapped dispatch chunk on
  the table-scope host: the chunk rawgets the global, returns
  'absent' when missing or not a function, pcall-wraps the call and
  returns 'ok' or 'error: <msg>'; the argument is injected as a
  literal (the PID as an int literal, false literal - no string
  injection); the chunk itself uses only stdlib (rawget/type/pcall/
  tostring), so the table-scope allowlist is unchanged and callbacks
  may call the already-admitted item-C APIs.
- Result handling: 'absent' -> no event; 'ok' -> `table-callback`
  (callback name); 'error: <msg>' -> `table-callback-error`
  (callback name + pcall error text). The corpus shape is contained:
  the Resonance/Sinking City table-local `getTable` helper indexes
  the nil `mForm` global, so the pcall error carries `attempt to
  index a nil value`.
- Invariants: a throwing callback cannot touch `plan["table_lua"]`
  (executed stays True with empty reasons - the clean bootstrap
  stays clean for the dependent record scripts); no new plan fields;
  the second callback still dispatches after the first throws; record
  activation keeps working on the attached target; a Python-level
  host failure logs `table-callback-error` fail-soft and the attach
  continues unblocked.
- Idempotency: one dispatch per confirmed attach (the bootstrap runs
  exactly once per attach with a fresh host) - no extra flag;
  re-attach re-fires on the fresh scope.

Tests: new `tests/test_native_rt5_table_callbacks.py` +9 (CE order +
arguments pinned through the table-scope host read-back, the item-C
game-facing chain, throwing-callback containment, absent and
non-function (`onOpenProcess = 42`) with zero `table-callback*`
events, idempotent across polls, re-attach re-fire, the C2 dynamic
addresslist surface usable from a callback, onTableLoad only ever
false, refused bootstrap skips the dispatch). Focused 135 OK (new
file + `test_native_table_lua_bootstrap` +
`test_native_rt5_dynamic_records` + `test_native_rt5_process_info` +
`test_native_engine`). Full suite on `main` after the merge
**3,826 OK / 25 expected skips** (baseline 3,817).

Verification: catalog remeasure (run `blocked-catalog-rt5d-main`,
frozen manifest and process bindings unchanged): **zero delta** vs
`blocked-catalog-rt5c2-main` (151/151 load, 117,634 total, 116,581
supported (60,161 staged), 1,053 blocked, 0 compile errors, 0 newly
blocked, 0 reason-changed) - the dispatch is runtime host behavior
and the catalog is static plan-level. `runtime_unverified` remains:
the callback answers are untested on a live target.

Open items carried (not wired this lane): none - all RT-5 item D
acceptance criteria met.

### 0.19 field-fix cycle: hotkey-bridge AV fix, value-read observability, describe CLI, staged-options (South of Midnight) (2026-10-30)

Field findings from the 0.18 field tests drove this cycle (branch
`native-0.19-field-fix`, cut from `main` @ `2afbd56`):

- Hotkey-bridge Windows crash (0.18 field report): the real Win32
  hotkey-bridge seam crashed with access violations in the frozen
  environment. Root causes: `HWND_MESSAGE` was set to
  `c_void_p(-1)` (i.e. `HWND_BOTTOM`), which made `CreateWindowExW`
  fail with Win32 error 1400, and several Win32 calls were invoked
  without explicit `argtypes`/`restype`, so ctypes defaulted to 32-bit
  `c_int` and truncated 64-bit `HINSTANCE`/`HWND` pointers
  (AVs inside `RegisterClassExW` / `CreateWindowExW` /
  `DefWindowProcW`). Fix in `hotkey_bridge.py`: `HWND_MESSAGE` is now
  `c_void_p(-3)` (a true message-only window, invisible to
  `EnumWindows`); all Win32 prototypes declare explicit
  `argtypes`/`restype` up front; `RegisterHotKeyW` /
  `UnregisterHotKeyW` are guarded behind a `_hotkey_api_available`
  flag so stripped user32 builds (e.g. some embedded Python
  distributions) can still construct the window lifecycle. `run_trainer`
  logs `hotkey-bridge-started` (with HWND) and `hotkey-bridge-failed`
  debug events.
- Value-read observability (Sinking City 2 field finding): staged
  pointer-chain value reads failed silently (blank "unavailable", no
  trace). `TrainerEngine.read_value` now records every failure as a
  `value-read-failed` debug-log event with the exception, deduplicated
  per identifier per distinct cause (the UI tick retries every visible
  value row per poll - no log flooding), then re-raises.
- New `describe` CLI: `ct2trainer native describe <table>` prints, per
  record, the raw script source, the plain-language assessment and the
  concrete trainer actions (reuses the 0.18 row-details builders from
  `ui_script_view`, so CLI and UI stay in sync); flags `--process`
  (CT suggestion when omitted), `--id`, `--json`.
- Staged-options support (South of Midnight field report: "the staged
  options do not stage - the options should only become selectable
  after the prerequisites are active"): the plan-level staging, the
  engine gates (`_require_staged_live` on value read/write/freeze) and
  the two-level parent cascade (flagged master -> nested child provider
  -> staged values) were proven correct by the new cascade test; the
  gaps were UI-side: (a) a staged-pending value row still opened the
  inline editor on tap - `TrainerWindow._open_value_editor` now routes
  the tap through `engine.read_value` so the engine's named refusal
  ("Staged record 'X' requires active provider 'Y'") lands in the
  status line immediately and the editor never expands; live or
  non-staged values are unchanged; (b) `moAlwaysHideChildren` was not
  implemented anywhere - the compiler now emits the optional
  `hidden_children` plan marker (only for records carrying the option
  with children) and the row model suppresses the flagged entry's whole
  subtree (not the flagged parent row itself) in every view;
  presentation-only, engine-side cascade untouched.

Tests: `tests/test_native_describe.py` +13,
`tests/test_native_staged_cascade.py` +2 (SOM-shaped two-level cascade:
pending refusals -> master ON cascades to the child provider -> both
staged values read/write -> master OFF re-pends both),
`tests/test_native_staged_options_ui.py` +8 (row-model suppression with
a no-flag control plus the SOM shape, and the staged-pending tap guard:
pending refuses and names the provider; live and non-staged open the
editor without touching the engine), `tests/test_native_os_hotkeys.py`
+1 (real-seam connect/register/close lifecycle, Windows-only - an AV
would kill the runner, so reaching the asserts is the regression
signal; skips on builds with stripped user32 exports). Full suite
**3,850 OK / 26 expected skips** (baseline 3,840 + 24 new; the extra
skip is the Windows-only real-seam test in this stripped-build
environment).

Verification: catalog remeasure (run `blocked-catalog-019-field`,
frozen manifest and process bindings unchanged): **zero delta** vs
`blocked-catalog-rt5d-main` (151/151 load, 117,634 total, 116,581
supported (60,161 staged), 1,053 blocked, 0 compile errors, 0 newly
blocked, 0 reason-changed) - no corpus table uses
`moAlwaysHideChildren`, so no plan gains the `hidden_children` marker
and all canonical plans stay byte-stable. `runtime_unverified` remains:
the hotkey-bridge fix and the staged tap-guard are untested on a live
target in this cycle.

Open items carried: none - all 0.19 field-fix acceptance criteria met.

### 0.20 / 0.20.1 branding icons + release-content re-cut (2026-10-30/31)

User request (2026-10-30): replace the placeholder icons with the
user-provided artwork from `C:\Users\xboxl\Desktop\assets\` -
`CT2Trainer_Generator` for the CT2Trainer tool and `Standalone_Trainer`
for the generated standalone trainer .exe files. The third icon set
(`Master_Trainer`) is explicitly out of scope (user decision; the
separate `native-0.20-master-trainer` branch in another worktree
belongs to that future component).

Implementation (commit `6298803` on `main`, branch `native-0.20-icons`
fast-forward merged):

- `CT2Trainer_Generator.ico/.png` copied byte-identical to
  `src/ct2trainer/assets/ct2trainer-converter.ico/.png`: embedded in
  the frozen `CT2Trainer-Converter.exe` via the PyInstaller `--icon`
  flag and set on the converter window at runtime via
  `window_icon_path("converter")`.
- `Standalone_Trainer.ico/.png` copied byte-identical to
  `src/ct2trainer/assets/ct2trainer-trainer.ico/.png`: embedded in the
  `CT2Trainer-Template` stub via the PyInstaller icon, so every
  trainer .exe the converter generates carries it; trainer window icon
  via `window_icon_path("trainer")`.
- 1024x1024 PNG masters committed as reference. `tools/create_icons.py`
  rewritten: it no longer draws placeholder artwork but rebuilds the
  multi-size ICOs (16/24/32/48/64/128/256 px, 32 bpp, PNG-compressed
  entries) from the committed PNG masters, so a rebuild can never
  silently replace the shipped icons (Pillow is a local-only
  dependency, outside the offline wheels; the tool is dev-time only).
- New `tests/test_native_icons.py` (+4): ICO structure contract (7
  entries at 16/24/32/48/64/128/256 px, 32 bpp, intact PNG-compressed
  image blobs), PNG masters 1024x1024, `window_icon_path` resolution
  for both kinds, unknown-kind refusal.
- `VERSION` 0.19 -> 0.20, `src/ct2trainer/__init__.py` `__version__`
  0.20, `CHANGELOG.md` 0.20 entry, README/build.md wording.

First cut attempt (deleted, never shipped): run
`native-20261030T183527Z-8f2cb20a` was cut from the wrong branch - the
build job's branch switch failed because this session's worktree
already held `main`, so the build fell back to `native-0.20-rt5-be`
(without the icon commit) and produced duplicate 0.19 ZIPs without the
icons. The user rejected it ("die neue build verwendet nicht die neuen
icons"); the run directory was deleted before recording and the
canonical re-cut below is the shipped 0.20.

0.20 build (superseded by the 0.20.1 re-cut): run
`native-20261030T184820Z-b9d6dc07` (2026-10-30), cut from `main` @
`6298803` at the canonical path. In-build suite **3854 OK / 26
expected skips** (fully green at the canonical path; the 3
path-dependent baseline-reproducibility tests pass there because their
committed baselines embed the canonical repo path), `ce_inputs: []`,
`runtime_unverified` deliberately kept per gate. The build source
inputs carry the new icon hashes (`ct2trainer-converter.ico`
`a1b7dcd56c17abd40604465ab7977c1cbd350bf977dee7657bb9c8fa8174abe0`,
`ct2trainer-trainer.ico`
`bc434f3004e7d75fd5eef7d9287c30383bd43247d03b741bff039bb42ad60ac9`),
byte-identical to the committed assets; both PyInstaller specs
reference the new ICOs explicitly. PE icon-resource extraction from
both frozen EXEs confirms the icons are embedded: 7 RT_ICON sizes +
RT_GROUP_ICON per EXE, and the largest embedded blob is byte-identical
to the committed ICO's 256-px entry (converter vs
`ct2trainer-converter.ico`, template vs `ct2trainer-trainer.ico`).
ZIPs: `CT2Trainer-0.20-source.zip` sha256
`9ca6dca67b5f7316d8be29b7bab07fa702c9551430f9193c6bf647d052d3ffe3`
(13,326,708 bytes), `CT2Trainer-0.20-windows-portable.zip` sha256
`bddaed809f9771338eac03ed9cb8536f1df6bde23aac0e14cc43009fc61e554a`
(31,313,518 bytes).

Catalog remeasure `blocked-catalog-020-icons` (2026-10-30, canonical
path, all 151 reference tables): **zero delta** vs
`blocked-catalog-019-field` (151/151 load, 117,634 total, 116,581
supported (60,161 staged), 1,053 blocked, 0 load errors) - expected,
since the cycle touched only assets, dev tooling, tests and docs; no
plan-builder code changed.

0.20.1 release-content re-cut (the shipped build): the committed 0.20
changelog suite line described the worktree dev-suite ("all green
except the 3 pre-existing path-dependent baseline-reproducibility
tests") instead of the verified in-build suite, which at the canonical
build path was fully green. Per the 2026-10-21 versioning rule
(every build gets a new version number), the correction shipped as
0.20.1: commit `080128c` fixed the 0.20 changelog suite line to the
verified in-build numbers and cited the `blocked-catalog-020-icons`
remeasure; `VERSION` 0.20 -> 0.20.1; no code or asset changes. Run
`native-20261031T104114Z-d64ae4c2` (2026-10-31), cut from `main` @
`080128c`. In-build suite **3854 OK / 26 expected skips**,
`ce_inputs: []`, `runtime_unverified` deliberately kept per gate; the
new icon hashes again appear in the build source inputs. ZIPs:
`CT2Trainer-0.20.1-source.zip` sha256
`d6ced6ee91fbdd7f12ea4bd6dae92fe49ecf83691c01a867c11279b8f67fb335`
(13,326,889 bytes), `CT2Trainer-0.20.1-windows-portable.zip` sha256
`c8f022b1facec2d3457789a24d2f31583ad9108ee9689148f19615a53d2a31c6`
(31,313,979 bytes).

Open items carried: user field-test of the shipped icons (Windows
Explorer + window icon on the frozen converter, and the taskbar/window
icon of a generated trainer); clean Windows and real Steam
Deck/Proton/touch acceptance remain open; `runtime_unverified`
deliberately kept per gate.

### 0.21: RT-5 complete — CheatCodes code-patch plan path (item B) + messageDialog no-op (item E) (2026-10-31)

Scope: the final two RT-5 inventory items, closing RT-5 in full
(items A, B, C, C2, D, E, F, G all landed). Run under
`documentation/subagent-lane-rules.md`: item B on lane
`native-0.20-rt5-b` (worktree `.worktrees/lane-rt5-b`, root-verified
diff review), item E on root branch `native-0.20-rt5-be`, and the
closing CE-vs-CT2Trainer analysis document on lane
`native-0.20-ce-analysis` (worktree `.worktrees/lane-ce-analysis`).

Implementation:

- Item B (commit `3f1cce3`, merged to `main` as `9ef4a74`):
  fail-closed per-entry `<CheatCodes>/<CodeEntry>` table parse
  (whole-byte hex byte-capture codec with `<Byte>` child and
  whitespace-stripped text fallback, 4096-entry section bound,
  per-entry named drop warnings, `GroupHeader` rows become supported
  heading records — zero in the corpus), `code_patch` plan records
  with synthetic IDs at 2**32+ (above the C2 dynamic-record journal
  range 2**31+1..2**31+4096 — documented deviation from the task's
  2**31 base), CE code-list address forms (`AddressString` verbatim /
  `ModuleName`+offset / absolute hex) with a compile-time static
  symbol-free expression gate, `CheatCodes` added to the
  interpreted-section whitelist, both plan validators re-deriving the
  canonical shape byte-exactly with forged-entry refusals, engine
  lifecycle with named refusals (`code-patch-already-active`,
  `code-patch-target-changed` zero-write refusal,
  `code-patch-restore-mismatch` refusal + engine block; disable
  restores the captured-at-enable original — documented superset of
  CE, which only ever applies `Actual`), executable pages through
  the verified coordinator hook journal, data pages through the
  ordinary byte transaction, standard wish persistence / re-attach /
  close-time restore, `_check_patches` skip, UI switch rows with the
  `code` chip. `tests/test_native_rt5_code_patch.py` +26.
- Item E (commit `a5d0a2f`, merged as `b8bb4ee`): `messageDialog`
  decision = safe logged no-op returning 0 (mbOK, truthy in Lua) with
  the CE 7.5 argument shapes (message / title+message / dialogtype /
  buttons), nil argument tolerance (corpus table Lua passes undefined
  button constants as nil), `message-dialog` debug event, both
  spellings in record + table scope (`TABLE_LUA_READ_ONLY_NAMES`, 47
  corpus table-Lua call sites). `tests/test_native_rt5_message_dialog.py`
  +22 plus pin updates (the SC2 table-load warning pin moves to the
  no-op behavior, the process-info guard keeps the catch-all named
  refusal on a synthetic name, the no-effect register docstrings note
  item E implemented).
- Closing analysis `documentation/ce-vs-ct2trainer-analysis.md`
  (lane `native-0.20-ce-analysis`, `ce0acfc`, merged as `322ae22`):
  CE 7.5 vs CT2Trainer behavior comparison per area, measured end
  state vs the 100% goal, the 17-row bounded-deviation register, the
  RT-6/RT-7 verification path, file:line-verified CE 7.5 citations;
  its final numbers refreshed by this change set.

Verification:

- Suite: full main suite after the item B merge **3,880 OK / 26
  expected skips** (baseline 3,854); after the item E merge **3,902
  OK / 26 expected skips** (baseline 3,880) — 0 failures, verified
  2026-10-31 at the canonical path with CT2TRAINER_NASM set.
- Catalog remeasure (run `blocked-catalog-020-rt5-be`, on `main`
  after the item B merge, 2026-10-31): 117,634 -> 117,809 total,
  116,581 -> 116,756 supported (+175 — every `CodeEntry` of the 22
  tables), 1,053 blocked unchanged, 60,161 staged unchanged, 0 load
  errors, zero newly blocked, zero reason changes (per-table diff vs
  `blocked-catalog-020-icons`: exactly the 22 CheatCodes tables gain
  +175 supported rows). Item E remeasure (run
  `blocked-catalog-rt5e-iteme`, on the branch): zero delta vs
  `blocked-catalog-019-field`.
- Clean-room: no CE inputs touched; the corpus is read-only (the
  remeasure never modifies it); the new analysis doc cites the CE 7.5
  tree read-only with file:line evidence.

The 0.21 build was cut from this content set via
`scripts/Build-Native.ps1` as run `native-20261031T211046Z-14707e12`
from `main` @ `9a725a8` (2026-10-31; in-build suite 4,044 OK / 30
expected skips, fully green at the canonical path - the full build
record is in the 0.21 Master Trainer ledger section below).

### 0.21 Master Trainer (2026-10-31, released in build `native-20261031T211046Z-14707e12`)

User request (2026-10-31): a "Forever Master Trainer" — one long-lived
trainer window configured with a folder of `.ct` tables. It indexes
every table in that folder (sub-folders included) together with the
process names each table can bind to — incrementally, so only the
folder listing is done per reconcile and only changed files are
re-read — then waits for a matching game process. A unique
table-for-process match auto-loads; when several tables bind one
process the user picks in the UI. The window then switches into the
exact standalone trainer UI, and per-table on/off configuration is
persisted and restored on the next load of the same table. No new
CE/trainer functionality: the existing tested engine and UI are reused
unchanged; the scope is trainer/cheat handling and game-facing effects
only. Platform independent: Windows (Toolhelp32) and Linux/SteamOS
(`/proc/<pid>/exe`) process watching, for later CheatDeck use.
Developed in parallel via subagent lanes (core + UI test lanes) and
closed by the root integrator.

Implementation (branch `native-0.20-master-trainer`: `0b12316`
feature, `05e1943` test-lane closure + source fixes; merged `main`
first at `322ae22` (`c833667`), final merge commit `9a725a8`;
icon-test fix `7360f82`; changelog suite line `01c3d36`):

- New `ct2trainer.native.master_trainer` package (`CONCEPT.md` +
  `ROADMAP.md` in-package):
  - `table_index.py` — incremental folder index: per reconcile only a
    directory listing is done; an entry is re-read only when its
    `(size, mtime_ns)` fingerprint changed; a content-identical
    (sha256-equal) refresh keeps the derived process names without
    re-parsing; removed paths drop; unreadable tables stay visible with
    a named error and bind no process. Canonical JSON persistence with
    a sha256 checksum bound to the root — foreign schema, foreign root
    and tampered checksums are refused; a missing root keeps the
    stored entries and records a scan error. The index lives in the
    state home (`tables-index.json`), never in the table folder.
  - `process_watch.py` — read-only process snapshots: Toolhelp32 on
    Windows, `/proc/<pid>/exe` on Linux/SteamOS (Proton-compatible);
    pure, deterministic matcher (ordinal case-insensitive for ASCII,
    casefold otherwise).
  - `orchestrator.py` — waiting → choosing → loading → active state
    machine, pure and UI-free: unique-match auto-load (silent),
    multi-table picker contract, deterministic first-casefold-sorted
    name / lowest-PID rule, fail-closed loop guard (failed and
    deferred exact (name, PID) pairs; PID-gone re-arm; explicit retry
    re-arms), open-choice stability (a picker already open receives no
    other load request; a stale choice drops back to waiting).
  - `master_ui.py` — waiting view (folder line, index Treeview, status
    line, Rescan / Change folder / Retry load), modal table picker with
    "Not now" deferral (suppression of the exact (name, PID) pair
    until exit), and the trainer handoff with the same
    startup-recovery flow as the standalone trainer (stale state,
    orphaned receipts, live conflict, bounded non-convergence).
- `TrainerWindow` gained an optional `master_back` callback: one extra
  "⬅ Master" header button that closes the engine cleanly (with the
  unclean-close warning) and rebuilds the waiting view on the same Tk
  root; `None` keeps the standalone trainer byte-identical
  (`ui.py` master_back + render guard).
- Per-table on/off persistence: the same engine state store as the
  standalone trainer (same table + process + arch → same state
  directory), so saved toggles restore on the next load of the same
  table; the `settings_model.py` sidecar wiring is queued (MT-6).
- CLI: `ct2trainer native master [FOLDER]` (`--state-dir`,
  `--debug-log`, `--poll-ms`); directory picker when the folder
  argument is omitted.
- Build allowlist (`tools/native_build.py`): the `master_trainer`
  subpackage (code + in-package docs) and the user-provided
  `Master_Trainer.ico` / `Master_Trainer.png` ship in the source ZIP;
  `window_icon_path("master")` resolves the master window icon.

Four source bugs found and fixed during test-lane development:

1. `process_watch.py`: `from ..local_processes` → `from
   ...local_processes` (the module lives at
   `ct2trainer.local_processes`; the Windows backend raised
   `ModuleNotFoundError` on first tick).
2. `master_ui.py` `_open_picker`: `pady=(12, 4)` / `pady=(4, 12)`
   moved from Tk widget options to `.pack()` (tuple padding is only
   valid as a pack/grid option; the picker crashed with
   `TclError: bad screen distance` every time it opened).
3. `master_ui.py` `_confirm_recovery`: a declined recovery prompt now
   fails the load instead of returning `True` (which re-prompted up to
   4 times then stranded the orchestrator in `STATE_LOADING`; the
   standalone trainer exits on decline).
4. `master_ui.py`: the `_enter_trainer` non-convergence path now fails
   the load via `_fail_trainer_start` (returns to `STATE_WAITING` and
   arms the loop guard), and `set_folder` gained the missing
   `TableIndex` import (was a `NameError` on every "Change folder"
   click).

Tests: `tests/test_native_master_index.py` (18),
`tests/test_native_master_process_watch.py` (35; Lane A's file,
self-skip removed with the import fix, asserts `pid >= 0` because the
Toolhelp snapshot includes PID 0), `tests/test_native_master_ui.py`
(46; Lane A's core file plus the valuable Lane B edge-case ports;
Lane B's three "observed bug" pins are superseded by the fixes above),
`tests/test_native_icons.py` updated for the third icon kind (master
is now a valid `window_icon_path` kind; the unknown-kind probe moved to
"no-such-kind"). 141 master-trainer tests total.

Full dev suite on the merged branch (worktree run, 2026-10-31): 4,044
run, **4,011 OK / 30 expected skips**; the only 3 failures are the
known path-dependent baseline-reproducibility tests
(`test_native_repro_chain.py`), whose committed baselines embed the
canonical repo path — they fail in any other worktree and pass at the
canonical build path. Baseline math: `main` @ `322ae22` = 3,902
(3,876 + RT-5 B's +26); merged branch = 3,902 + 141 master tests + 1
new icon test = 4,044.

Catalog: unchanged vs `blocked-catalog-020-icons` (the feature touches
no plan-builder code; consistent with the asset/UI-only precedent of
the 0.20/0.20.1 cycles).

Build (2026-10-31, canonical path, `scripts/Build-Native.ps1`): run
`native-20261031T211046Z-14707e12` from `main` @ `9a725a8` - in-build
suite **4,044 OK / 30 expected skips, 0 failures** (fully green,
incl. the 3 path-dependent baseline-reproducibility tests),
`ce_inputs: []`, `runtime_unverified` deliberately kept per gate;
`CT2Trainer-0.21-source.zip` sha256
`9dacb4093cd8a7f0444fed9ed7ae9aed6f82c14132ee4f3197b1fb5747580a13`
(14,231,850 bytes) - carries the `master_trainer` subpackage, all 4
master test files and both `Master_Trainer` icon assets - and
`CT2Trainer-0.21-windows-portable.zip` sha256
`0701d507701cb2952e1e35e1357bac4b459b38fe87e6811b6b272f2a2c3acaaa`
(33,010,077 bytes).

Open items carried: user field test of the Master Trainer window;
MT-6/7/8 queued (`settings_model.py` sidecar wiring, SteamOS/CheatDeck
attach route, frozen `CT2Trainer-Master.exe` entry point); clean
Windows and real Steam Deck/Proton/touch acceptance remain open;
`runtime_unverified` deliberately kept per gate.

### 0.24 content: trainer tick sounds (2026-11-01, branch `native-0.24-trainer-sounds`)

User field request (sent repeatedly on 2026-11-01): "make sure that
the resulting trainer uses the sounds of the original native trainer
generator - so toggle sounds for successful attach, and manual toggle
of item on/off". Behavior reference (read-only, never copied): the CE
7.5 native trainer generator plays two built-in tick sounds on cheat
toggle - `Sounds.RC` registers `tick1.wav` / `tick2.wav` as the
`BUILDIN_ACTIVATE` / `BUILDIN_DEACTIVATE` RCDATA resources, measured
~28 ms, 8-bit unsigned mono, 11025 Hz, high-pitch square-wave ticks
(~4.4 kHz activate / ~3.8 kHz deactivate), played through the Win32
winmm `PlaySound` API as memory buffers (`SND_MEMORY | SND_ASYNC`,
non-Windows no-op). The reference-corpus tables carry no
table-embedded audio files (only PNGs), so that built-in pair is the
original sound set. Clean-room decision: the ticks are synthesized
deterministically in code in the same format and pitch character -
no CE asset bytes enter the repository or the generated trainer.

Implementation (root, directly on `main`):

- **`src/ct2trainer/native/trainer_sounds.py` (new):** deterministic
  synthesis of the three ticks as 8-bit unsigned mono 11025 Hz
  RIFF/WAVE bytes (on: 5512.5 Hz / 28 ms; off: 3675 Hz / 28 ms;
  attach: a distinct double 3675 Hz tick with a silent gap - silence
  is explicit 128 bytes in 8-bit unsigned PCM); module-cached buffers
  (`SND_MEMORY` requires the buffer to stay alive for the playback);
  `play_sound(kind)` is best-effort - Win32 winmm `PlaySound` with
  `SND_MEMORY | SND_ASYNC`, a stable named result string
  (`played` / `skipped: non-windows platform` / `refused:
  <reason>`), and never raises into the UI.
- **`ui.py`:** the old 880/440 Hz sine `play_toggle_sound` helper
  (WP-58) is removed; the row switch and the group heading toggle
  both play the tick for the resulting state (CE parity: the
  generated trainer sounds on every toggle, not only switch taps),
  and `TrainerWindow.poll()` detects the attach-success transition
  (engine memory handle going from nothing to a live target) and
  plays the attach tick exactly once per (re-)attach - failed attach
  attempts leave the handle None and stay silent. The poll tick also
  pops the engine's hotkey-toggle list and plays the same on/off
  tick a manual tap would (the OS hotkey bridge dispatches through
  the engine, not the UI).
- **`engine.py`:** confirmed activation toggles dispatched through
  the hotkey path (OS bridge drain or programmatic
  `dispatch_hotkey`) are recorded as `(record_id,
  resulting-active)` pairs and surfaced through
  `TrainerEngine.pop_hotkey_ui_toggles()` (append-only between pops;
  headless consumers never pop). Value-action hotkeys are not
  recorded (no activation state change).

Evidence: focused `test_native_trainer_sounds` 21/21; `tests/test
_native_ui_tone.py` (4 tests on the removed helper) superseded and
removed; full main suite 4,193 OK / 30 expected skips (4,176 - 4 +
21); catalog remeasure `blocked-catalog-024-sounds` (2026-11-02):
zero delta vs `blocked-catalog-023-field-fixes` (151/151 loaded, 0
compile errors, 117,809 total / 116,756 supported / 60,161 staged /
1,053 blocked / 0 load errors; per-table changes 0). VERSION bumped
to 0.24 with the changelog entry in the same change (versioning
rule). Build `native-20261102T102029Z-fe358e35` (2026-11-02, cut
from `main` @ `a2777ed`): in-build suite 4,193 OK / 30 expected
skips (status passed), `ce_inputs: []`, `runtime_unverified`
deliberately kept per gate; source ZIP `CT2Trainer-0.24-source.zip`
sha256 `dfdd8cfcca90a2789bf544d8f8de4e34941067feeb2b32ce8d550f98e5bc4eb6`
(14,298,696 bytes), portable ZIP
`CT2Trainer-0.24-windows-portable.zip` sha256
`12262cf16e906c3811ade0a8c582b7a1057c834a3110aff004dfd13b3067e7ab`
(49,618,009 bytes); frozen `CT2Trainer-Master.exe` (sha256
`5f3a66400c2c1775e6fc50ad6bbbc36aa8a6bcf8b58fe56507117dc33683494d`,
16,896,995 bytes) in the run folder, the payload inventory and the
portable ZIP. The tick sounds are untested on a live game session
(field test pending).

### 0.25 content: Master Trainer user control MT-10/11/12 (2026-11-02, root-direct on `main`)

User request (2026-11-02): give the user explicit control over which
table loads and which process attaches, plus detach / re-attach on
demand. The feature set was evaluated against online all-in-one
trainer front ends (OpenForge (openforge-aio), the CE 7.5 process
picker as a local read-only behavior reference, LaunchForge /
auto-update loaders); the evaluation is recorded in
`src/ct2trainer/native/master_trainer/ROADMAP.md` ("Online feature
evaluation (2026-11-02)"). Adopted: MT-10/11/12. Deliberately
deferred (documented): global per-feature hotkeys, auto-update
(offline/hash-verified build policy) and concurrent multi-table
sessions (documented single-session model).

- **MT-10 (explicit table load):** a "Load table" header button in
  the waiting view plus a per-row "Load this table" context menu.
  The table loads even while the bound process is not running yet
  (the plan compiles statically; the engine waits for the process to
  start). The last explicitly loaded table persists in the state
  home (`master-settings.json` schema 2, `last_table`) and is visible
  in the metadata line. `orchestrator.request_load()` carries stable
  named refusals (`not-in-index` / `table-unreadable` /
  `no-process-binding` / `process-snapshot-failed`): a refused load
  shows a named dialog + status line, never a crash; an explicit
  load bypasses the auto-load loop guard, but a failed explicit load
  still records the ordinary (name, PID) suppression.
- **MT-11 (process selection + persisted attach mode):** new
  `process_picker.py` (pure decision layer: `candidate_processes`,
  `attach_decision` -> attach-direct / pick / wait,
  `make_pinned_memory_factory` - the injected factory honors the
  session PID pin, self-clears the pin once that PID exits, falls
  back to the ordinary smallest-PID name-based attach). Attach
  modes: "auto" (default, legacy behavior - no picker, smallest PID)
  and "ask" (the process picker, one row per running candidate
  name + PID, is shown for every attach, even a single candidate).
  The "Attach: auto/ask" toggle button persists the mode
  (`master-settings.json` schema 2; schema-1 documents promote on
  load with the documented defaults `last_table=null`,
  `attach_mode="auto"`). Cancel semantics per origin: an auto-load
  pick defers the exact (name, PID) pair (Retry load re-arms), a
  table choice defers exactly like "Not now", an explicit load
  returns to the waiting status, an attach after detach stays
  paused.
- **MT-12 (detach / user attach):** engine `pause_attach()` /
  `resume_attach()` / `attach_paused` - while paused the poll attach
  branch is gated (status "Detached; waiting for user attach", no
  attach attempts, session state/journals/wishes untouched; debug
  events `attach-paused` / `attach-resumed`; pausing refused with a
  named error while closed/blocked/busy). The new "Detach"/"Attach"
  header button exists in Master mode only - the standalone trainer
  header stays byte-identical (`TrainerWindow` gains the optional
  `detach_cb`). On "Attach": "ask" mode with running candidates
  opens the process picker (origin "attach") and the chosen PID pins
  the session, then the hold resumes; "auto" mode simply resumes the
  ordinary wait; a target exit while attached is unaffected.

Test-harness hardening (test-only change, no product code change):
new `tests/native_tk_teardown.py` with `force_root_release()` -
deterministic Tk-root teardown on the creator thread (destroy + drop
named test-side references + forced main-thread `gc.collect`)
applied in all 7 UI test modules (17 root creations:
`test_native_master_ui.py`, `test_native_master_ui_mt12.py`,
`test_native_sc2_crash_observability.py`,
`test_native_staged_options_ui.py`, `test_native_trainer_sounds.py`,
`test_native_ui_button.py`, `test_native_ui_row_details.py`). It
removes the intermittent `Tcl_AsyncDelete: async handler deleted by
the wrong thread` abort observed in the 0.25 full-suite non-verbose
runs (2026-11-02). Mechanism (verified against the CPython 3.12
tkinter source + faulthandler dump): `Tk.destroy()` destroys the
toplevel window and deletes the widgets' Tcl commands, but the
underlying Tcl interpreter (the `_tkinter` Tkapp behind `root.tk`)
is only released when the Python Tk object is deallocated; the
root/interpreter reference cycle (the `after` poll callback and
button commands hold bound methods inside the interpreter; the
bound methods hold the window; the children/master bookkeeping holds
the root) survives until the next cyclic GC, which runs on whatever
thread allocates; when a worker thread's GC cycle finalizes the
interpreter, Tcl aborts the process off the creator thread. The
fault dump showed the fatal thread as a freshly started thread
running the GC collector while the main test thread was mid NASM
assembly in `test_native_record_hotkeys`. Evidence: two full-suite
non-verbose runs aborted with the Tcl fatal (exit 1, no summary,
~71% position); the verbose full run completed green (Ran 4258, OK,
skipped=30); a middle-set repro (`test_native_master_ui` +
`test_native_master_ui_mt12` + `test_native_os_hotkeys` +
`test_native_rearm` + `test_native_record_hotkeys`, x10) did not
reproduce; a clean-tree (0.24 @ `aba8b65`) full run completed
without the Tcl fatal.

In-build reliability fix: the first 0.25 in-build suite run
(`native-20261102T181843Z-ddfb63f0`, 2026-11-02; 4,259 ran, 1 error,
the rest green) exposed a state-home dependence the isolated local
dev runs never hit - the in-build suite runs without the LOCALAPPDATA
isolation, so the `run_master` cancel test read the machine's real
state home and, on a field-tested box with a stored `last_folder`,
took the stored-folder reuse path with the mocked `tk.Tk` and failed
at the waiting-view status variable. The test now uses an isolated
state home, a new deterministic test covers the stored-folder reuse
path, and the waiting-view status variable plus the table-picker
selection variable in `master_ui.py` carry an explicit master (the
window root) instead of relying on the tkinter default-root lifecycle.

Evidence: +66 tests (`tests/test_native_master_process_picker.py`
16, `tests/test_native_master_explicit_load.py` 13,
`tests/test_native_attach_pause.py` 5,
`tests/test_native_master_ui_mt12.py` 24, +7 schema-2 tests in
`tests/test_native_master_state.py`, +1 state-home isolation test in
`tests/test_native_master_ui.py`); full main suite **4,259 OK /
30 expected skips** (2026-11-02); catalog remeasure
`blocked-catalog-025-master-ui` (chunked 64x3 audit over the 151
reference tables, 2026-11-02): 151/151 loaded, 0 load errors,
117,809 total / 116,756 supported / 60,161 staged / 103,607
actionable / 12,974 headings / 1,053 blocked - **zero delta** vs
`blocked-catalog-024-sounds` (per-table count/reason/sha changes:
0). Feature matrix unchanged (42/42, 7,475/7,475 over
`w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped to
0.25 with the changelog entry in the same change (versioning rule).
The 0.25 build `native-20261103T062439Z-f4c16be9` was cut from
`main` @ `a861bfb` (2026-11-03): in-build suite 4,259 OK / 30
expected skips, `ce_inputs: []`, `runtime_unverified` deliberately
kept per gate; source ZIP `CT2Trainer-0.25-source.zip` sha256
`64f8c3082cff50687b1962234c17a82e2a2f0c19eb1112ece06a0a25132f35be`
(14,324,774 bytes), portable ZIP
`CT2Trainer-0.25-windows-portable.zip` sha256
`774266f7e2c9dc69f4d8cfc963309b9907442ec6b5343ff629b9e30c04049653`
(49,633,196 bytes; the frozen `CT2Trainer-Master.exe` sha256
`8736f73e762b57a8f337bf8fa04c2c16f8622c4d99e7dd7f2167b2c9999e3d8f`,
16,912,561 bytes, ships next to the converter).

### 0.43 content: Master Trainer minimize-to-tray + window-geometry persistence (MT-32/MT-33) + the TGC field fix (2026-11-11, root-direct on `main`)

0.43 ships the Master Trainer tray icon + window-geometry
persistence and the TGC field fix (transient target-memory reads no
longer block the engine).

- **MT-32 Minimize-to-tray:** the Master Trainer can minimize into the
  system tray and restore on tray double-click. `master_trainer/tray.py`
  drives the Win32 tray icon - `Shell_NotifyIconW` /
  `RegisterClassExW` / `DestroyIcon` bound through `_bind_prototypes`
  with pointer-sized WPARAM/LPARAM (64-bit clean) - behind a bounded,
  named fail-closed guard: a Windows build without the
  `Shell_NotifyIconW` export (stripped user32, the Sinking City 2
  0.22.1 hotkey-bridge precedent) is the named
  `tray-platform-unavailable` refusal, a refused `RegisterClassExW`
  (Win32 87) is `tray-setup-failed`, a missing icon is
  `tray-icon-missing` - every refusal lands in the status line, never
  a crash and never a dialog, and the toggle simply stays off. The
  persisted "Minimize to tray" preference (master-state schema 9 ->
  10, `tray_minimize`, default off) restores on start and persists on
  change; the status-bar cycle button + the window `<Unmap>` binding
  drive it, and `_activate_tray` (on a persisted on preference)
  minimizes into the tray at start. The tray balloon reports the
  trainer's attach success / failure through the new `ui.py`
  `attach_observer` (default `None`; fail-safe
  `_fire_attach_observer` in `poll()`), so the standalone trainer
  header and behavior stay byte-identical.
- **MT-33 Window-geometry persistence:** the Master window's size /
  position is remembered across restarts. `master_trainer/
  window_geometry.py` is the pure layer (parse / validate / clamp of
  the persisted rect); the geometry persists in the same master-state
  document (schema 10, `window_geometry`), saved on the bounded
  `<Configure>` cadence and on close (`_save_geometry` /
  `_save_final_geometry` with defensive winfo guards so a
  half-destroyed window never writes a bogus rect). An invalid
  persisted geometry is the named `window-geometry-invalid` refusal
  (the default geometry is used) rather than a crash. `close()` saves
  the final geometry and deactivates the tray icon.
- **The TGC field fix:** the 2026-11-11 Indiana Jones and the Great
  Circle (0.41) field log (target `TheGreatCircle.exe`) exposed two
  transient-read dead ends that dead-ended the trainer until a manual
  restart. R1: the module snapshot failed with Win32 299
  (ERROR_INTERNAL_ERROR) immediately after the first attach while the
  game was still loading its DLLs - 299 was NOT in the snapshot
  transient retry set `{1116, 24, 119}`, so the engine got zero
  retries, became `engine-blocked`, and (by design, fail-closed) the
  stuck engine refused a `close()` while the target still lived - the
  only escape was a full trainer restart (which then also needed the
  `StaleStateRecoverable` prompt). R2: a transient 299 read during the
  periodic `_check_patches` (after the 0.39 read-retry budget) was
  wrapped as "An executable hook receipt changed" -> `PatchConflict`
  -> `engine-blocked`. A failed read must never be equated with an
  observed change. Fixes: **F1** (`memory.py`) 299
  (`ERROR_INTERNAL_ERROR`) joins the bounded snapshot transient retry
  (8 attempts, 0.05 -> 1.0 s backoff); every `_windows_error` now
  carries a machine-readable `win32_code` attribute; the public
  `TRANSIENT_MEMORY_ERRORS = {299, 119, 1116, 24}` set +
  `is_transient_memory_error(exc)` (an `isinstance`
  `ProcessMemoryError` with a `win32_code` in the set) classify a read
  failure as "cannot verify right now" - never "bytes changed".
  **F2** (`engine.py`) a transient read in the periodic
  `_check_patches` now skips that verification tick instead of
  blocking: a bounded skip streak (`VERIFY_SKIP_STREAK_LIMIT = 30`
  consecutive ticks, reset on every verified tick and on every
  confirmed (re-)attach), a deduped `patch-verify-skipped` debug
  event (reported once per distinct cause, carrying
  `skips`/`streak`/`limit`/`error`), and a persistent streak is the
  named fail-closed refusal "Patch verification failed on transient
  read errors for 30 consecutive ticks (last: ...); the engine blocks
  to stay fail-closed." A real byte mismatch and a non-transient
  failure still block immediately (unchanged contract); the
  non-transient hook-read refusal is now the more specific "An
  executable hook receipt could not be verified: ..." (a genuine
  receipt mismatch keeps "An executable hook receipt changed: ...").
  **F2b** (`hooks.py`) a transient guard read in
  `_check_allocation_guards` re-raises instead of calling
  `_fail_uncertain` (which would mark the manager `uncertain` - a
  permanent fail-closed state) - the engine's tick-skip then handles
  it with the bounded streak. The `reattach()` / `close()` refusal
  semantics are deliberately unchanged (fail-closed stands); F1/F2
  make the observed blocked states unreachable in the field case.
- **Smart App Control field observation (no code fix):** Windows 11
  Smart App Control blocked the freshly built unsigned 0.41 trainer
  EXE while the older 0.31 build ran. This is an OS-level
  per-new-unsigned-binary-hash block, not a code defect - there is
  nothing to fix in the trainer. Documented workaround for the user:
  Windows Security -> App & browser control -> Smart App Control ->
  allow the app; a new version is a new binary hash, so it may need
  re-allowing each release. Recorded here so the field finding is not
  mistaken for an attach defect.
- +85 tests (new `tests/test_native_master_tray_geometry.py` 62 incl.
  the correctly session-skipped `Shell_NotifyIconW` smoke test - this
  Windows build lacks the export, the same stripped-user32 precedent
  as the SC2 hotkey bridge - plus the master UI / state updates; new
  `tests/test_native_tgc_field_fix.py` 17: the transient
  classification, the engine tick-skip / dedup / reset /
  persistent-block / real-mismatch / non-transient / re-attach-reset
  scenarios, and the F2b guard re-raise; 3 architecture snapshot
  tests adapted for the 299-retry contract + 1 new 299 retry test).
  Full main suite 5,011 OK / 36 expected skips (4,926 from the 0.42
  content + 67 MT-32/33 + 18 TGC); catalog remeasure
  `blocked-catalog-043-tgc`: 117,809 total / 117,272 supported /
  12,974 headings / 104,123 actionable / 537 blocked - zero delta vs
  `blocked-catalog-042-cleanup` (3-chunk record-level delta audit: 0
  newly blocked, 0 unblocked, 0 reason changes, 0 tables added /
  removed; 0.43 touches no plan-compile path). Feature matrix
  unchanged (42/42, 7,475/7,475 over `w4b4-case30-20261020081722Z`);
  AP-11 0/6,143. VERSION bumped to 0.43 with the changelog entry in
  the same change (incl. the `__version__` package constant sync,
  guarded by `test_version_matches_root_version_file`). The 0.43
  build `native-20261111T184600Z-3bf9d8aa` was cut from `main` @
  `0df2607` (2026-11-11): in-build suite 5,011 OK / 36 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per
  gate; source ZIP `CT2Trainer-0.43-source.zip` sha256
  `c0011d10a5a60b78067b0cdd1a622a134088fee325ac4d544efd3ec8101438ca`
  (14,617,762 bytes) - carries the MT-32/MT-33 tray + geometry
  (`master_trainer/tray.py` + `master_trainer/window_geometry.py`
  + `master_state.py` schema 10 +
  `tests/test_native_master_tray_geometry.py`) and the TGC field
  fix (`memory.py` + `engine.py` + `hooks.py` +
  `tests/test_native_tgc_field_fix.py`) - and portable ZIP
  `CT2Trainer-0.43-windows-portable.zip` sha256
  `dc7a4062b56be99ea887a77ffd23e7c2c1ff38935e471d7f124ed4d775a022e9`
  (49,849,139 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `4846d7568ef4eba091261b21e678c13ab5cecbbf3468a0a57ba30d84fc7e91a4`,
  17,072,494 bytes, ships next to the converter).

### Lane A: dynamic Lua symbol registration (Witcher3 returned-define + GoW literal name-list) - 182 rows of the 537-blocked census (2026-11-12, lane `native-lane-a-lua-define` @ `1b652d6`, merged into `main` as `ff6e8d6`)

Lane A is the implementation lane of the deferred compatibility-lane cycle against the 537-blocked census, closing the two dynamic Lua symbol registration classes - the Witcher3 returned-define shape (4.03: 77 rows, 4.02HF1: 75) and the GoW literal name-list shape (32), 182 rows total. Shape 1 (`lua_program.py`): bounded detection of the AA symbol names a record's ENABLE Lua proves to define by returning a `define(<ident>, <expr>)` string - the CE contract (LuaHandler.pas L4291: the returned Lua text is spliced into the AA program as AA text, so a returned define becomes an AA define directive) means the record's own static envelope may reference the defined symbol even though no record in the table statically registers it; `lua_returned_define_symbols` scans the enable-phase parts for `define(<ident>, ...)` inside a returned expression on one line (expression position only - a bare `name:` label line keeps the classic program-owned define contract), `prepare_lua_program` removes the adopted idents from the record's `requires` (the record self-satisfies its own define) and records them in the new deterministic plan field `lua_define_symbols` (sorted casefold). Shape 2 (`lua_symbol_providers.py`): the bounded literal name-list derivation - a preamble function returns a literal table of string tuples (directly or through one local hop) and the same part registers its constant-string column through the exact indexed call argument `X[i][k]` (constant integer k, `X` bound by `local X = f()`); the call-form regexes mirror the house literal-string evidence regexes (case-insensitive; the CE first-letter spellings and the WP-46 dotted helper form count alike, so record scripts using either spelling derive the same names); the column's string constants join the record's staged `provides` through the same register-and-release rule as the WP-14 extraction (adopted when registered AND released, registration-only for one-shot records; more than 64 names stay unproven, never truncated; indirect local names, non-string cells and unbound sources stay unproven); the plan-level validators re-derive the whole program and JSON-compare it, so forged `provides` / `lua_define_symbols` metadata is refused at both gates. Runtime hosting for the registration path (`lua_host.py`): `AOBScanModuleUnique` (bounded unique module scan, inclusive end bound `mod.Address + mod.Size - 1`), `stringToByteTable`, `getUpdateTimer` (inert interval object), `createDisassembler` (bounded iced one-instruction disassembly, the `getLastDisassembleData` shape with `modrmValue` / `parameterValue` = the absolute-address operand), `getNameFromAddress` (owned-symbol reverse lookup), the bounded in-memory `createTableFile` / `CreateTableFile` stream (bytes stored in host memory only, never persisted - `saveToFile` stays a named refusal, never read back through `findTableFile`, discarded on detach; the RT-5 item A refusal is superseded for the single-target model) and the `GetLuaEngine` facade gains the inert show/hide (logged no-op) and Component surface (menu items keep the pinned doClick refusal contract); `encodeFunction` / `decodeFunction` stay unhosted (named refusal; the cache-file path only). +16 tests (`tests/test_native_lua_define_providers.py` +7: shape-1 plan adoption, the expression-position vs bare-label boundary, the `requires` removal, the byte-exact engine roundtrip with staged dependent rows, the forged `lua_define_symbols` refusal, the one-shot boundary; `tests/test_native_lua_name_list_providers.py` +9: shape-2 plan derivation happy path with byte-stable provides and staged dependents (incl. the CE first-letter spelling variant), numeric column / indirect local name / unbound source / over-bound 65-name list all stay unproven, forged provides refused by both plan validators, one-shot name-list adoption; the engine-level GoW-style record exercising the full hosted surface - the derived symbols register at the disassembler-derived operand address, the dependent rows read byte-exact, disable releases the owned symbols, and a scan miss fails closed with the named declared-exports refusal and no target writes). 3-table static audit (GoW + Witcher3 4.03 + Witcher3 4.02HF1, sha256-pinned inputs, originals verified unchanged before / after): 184 -> 2 blocked (GoW 57/57 supported, 0 blocked; each Witcher3 table down to its single `createthread` RT-5G residual, blocked by design with the exact named message). Full main suite after the merge: 5,036 OK / 36 expected skips (baseline 5,020 + 16 new; fully green at the canonical path, incl. the 3 path-dependent baseline-reproducibility tests). Catalog remeasure `blocked-catalog-lane-a` (3-chunk record-level delta vs `blocked-catalog-lane-c`, pre @ `47129d1` vs post @ `ff6e8d6`): 117,809 total / 117,454 supported / 12,974 headings / 104,305 actionable / 355 blocked - exactly -182 (= +182 supported / +182 actionable), zero newly blocked, zero reason changes; exactly the 3 Lane A tables changed (GoW 32 -> 0, Witcher3 4.03 77 -> 1, Witcher3 4.02HF1 75 -> 1), the other 148 tables byte-identical (counts, reasons, blocked records, profiles, bootstrap, process). Documented residuals (engine follow-up, outside the lane's file ownership): the real GoW pre-enable `unregisterSymbol` idempotency (CE 7.5 `DeleteUserdefinedSymbol` is a silent no-op on an absent symbol; the record-scope ownership contract keeps the named refusal for cross-activation safety) and the real record's `luaEngine.MenuItem5.doClick()` (the pinned unregistered-menu-item refusal; the owned engine registers no CE menu actions - UI-only, out of scope); the proof is static (no target attach, no Lua execution by the local tooling) and AP-11 stays a separate end goal (0/6,143 confirmed).

### Lane B: nested relative-address staging through the runtime-base placeholder - the 134-row Octopath2 census (2026-11-12, lane `native-lane-b-reladdr` @ `75a6443`, merged into `main` as `285fb8a`)

Lane B is the implementation lane of the deferred compatibility-lane cycle against the 537-blocked census, closing the Octopath2 relative-address census (134 rows, the last lead case). compiler.py: the staging walk now folds relative ancestors into the chain whether or not they carry pointer offsets, and the record's own pointer offsets no longer block staging (they fold into the nested expression). Two forms: while every level of the chain is a plain-hex relative literal and no level carries pointer offsets, the byte-stable flat signed-hex total is kept (the RT-4.3 O9/O1 form, unchanged - the Death Stranding 2 and The Sinking City plan entries are byte-identical against the pre-lane main); otherwise the chain folds through the deterministic synthetic symbol `__ct2_rtbase_<anchor_id>` (`_stage_nested_chain` mirrors `_effective_address` composition level for level - the anchor-side intermediate folds first, then the record's own relative literal - and every level's offset slots wrap the folded expression: integer offsets as hex, expression slots verbatim parenthesized; fully fail-closed on any parser error). The relative-literal predicate covers the plain-hex fast path plus corpus shapes such as `+00*04` (index-times-stride); a symbol base, cast, deref or any non-integer arithmetic keeps the original named relative-address refusal. The placeholder is plan metadata, never a dependency: `requires` = expression symbols minus the placeholder (each `validate_symbol`-checked; the named refusal "Unsupported address expression in the staged relative chain." keeps an unexpressible fold fail-closed); an addressless heading carrying pointer offsets below a relative record keeps its byte-for-byte ambiguous-base refusal; the intermediate headings themselves are never staged (they stay supported navigation headings with their original relative address). Both plan validators gate the placeholder (compiler `_validate_value_address` + engine `validate_plan`): on a `runtime_base_required` row whose address is not a flat +/- total, the placeholder must be the chain's innermost token and is dropped from the expected symbol set (named refusal "Staged relative chain must resolve through its runtime-base placeholder."); a forged anchor or a dependency mismatch is named at both validators. engine.py: `_value_address` gains the `runtime_base_required` branch after the flat relative branch - anchor validity, the named placeholder-name collision ("Staged runtime-base placeholder collides with a registered symbol.") outranking the missing-base condition, then per-call injection of the anchor heading's live base into a dict copy of the symbol table (never into `self.symbols`) with the existing named inert text while it is unprovided. tests: `tests/test_native_staged_pointer_chain.py` (new, 13 tests / 4 classes: plan fold shape + requires + marker contract (flat byte-stable, nested pointer-offset levels, `+00*04` stride, deep 4-offset-slot chains, expression offset slots riding the UDS dependency machinery); engine inert refusal + byte-exact live resolution at analysis-derived pointer-chain addresses, the placeholder proven out of the symbol table, the UDS `__CT2_RTBASE_1` collision named before any memory access; forged plans refused at both plan validators; two-compile determinism). Full main suite after the merge: 5,049 OK / 36 expected skips (baseline 5,036 + 13). Catalog remeasure `blocked-catalog-lane-b`: 117,809 total / 117,588 supported / 12,974 headings / 104,439 actionable / 221 blocked (-134 vs `blocked-catalog-lane-a`: 3-chunk record-level delta - exactly the 1 Octopath2 table changed, 134 -> 0, all the "Relative address cannot skip an addressless script/value ancestor." rows staged, the other 150 tables byte-identical; zero newly blocked, zero reason changes). The staged rows stay inert until the table's own scripts write the group base at runtime (`set_dynamic_address`); the proof is static at plan level (no target attach, no Lua execution); AP-11 stays open by definition. The remaining 221 blocked rows are the documented design/gate residuals: 80 `BaseAddress` rows (Lane C class d, blocked by design until the documented user import), 79 required symbols not defined in their table, 23 no-unique-supported-provider, 11 KeyHandlerThread external ownership (WP-37, DS2), 6 RE2 custom value types (AP-08.7), 4 usemono > 7.5 (out of parity scope), 2 Horizon Forbidden West "cannot skip addressless ancestor" rows (no structurally clean staging shape - keep the named refusal by design), 2 SOTTR "no address-bearing ancestor" rows, 2 createthread/threadWait gate (RT-5G, Witcher3), 1 pBase external ownership (Cronos), 5 Unexpected trailing address expression tokens, and 6 single-row named AA-syntax / DISABLE re-init refusals (AtomicHeart, Cyberpunk2077 x2, P3R-v4, SonicFrontiers, The Sinking City). With Lane B all three lead cases of the 537-row census (Lane A 182, Lane B 134, Lane C 80 by design) are closed.

### Lane C: `BaseAddress` user-symbol import proof - roadmap class d ratification (2026-11-12, lane `native-lane-c-baseaddress` @ `7f81094`, merged into `main` as `7d92482`)

Lane C is the test-only ratification lane of the deferred compatibility-lane cycle against the 537-blocked census: the 80 `BaseAddress` rows of the five UE5 script-template tables (AtomicHeart v1.2, HellPie v1.0, Oregon v1.1, Scorn v1.0, The Callisto Protocol v1.2 - 16 per table; roadmap class d, R6 UNDEF_LEGACY) are blocked by design until the user imports the symbol - the block message already names the remedy ("Import it as a user symbol with its target address, or add a record that registers it"). The lane adds no source; it proves the documented import path end-to-end on the synthetic script-template shape (`tests/test_native_baseaddress_import.py` +378 lines, 9 tests / 3 classes): the same rows are blocked with the exact named class-d message (path joined by ` / `, count block total=14 / headings=6 / blocked=8 / supported=6) while `BaseAddress` is undefined, and fully supported - NOT staged (the UDS address is static), `dependency_ids=[]`, `requires=['BaseAddress']`, casefolded plan map, both plan validators passing - once a `<UserdefinedSymbols>` `BaseAddress` entry exists, resolved byte-exactly through the engine (seeded `engine.symbols`, all four pointer rows + the Value Types pair read byte-exactly; `set_value` roundtrip byte-exact; reads never write); forged out-of-range (64-bit unsigned) and duplicate-casefold maps are refused with the named reasons at compile and runtime. Real-table static audit over the five tables' temp copies (originals sha256-verified unchanged before / after): as-is 83 blocked (80 `BaseAddress` + 3 out-of-scope: 2 `MapLastLeftClickCoordinates_Pointer` AtomicHeart, 1 `r15l` HellPie) -> 3 blocked after the `BaseAddress` import, +16 supported per table, zero newly blocked, zero unblocked outside scope, zero reason changes, zero staging changes (actionable +80 = supported +80 - 0 headings). Full main suite after the merge: 5,020 OK / 36 expected skips (baseline 5,011 + 9 new). Catalog remeasure `blocked-catalog-lane-c`: 117,809 total / 117,272 supported / 12,974 headings / 104,123 actionable / 537 blocked - zero delta vs `blocked-catalog-043-tgc` (3-chunk record-level delta audit: 0 newly blocked, 0 unblocked, 0 reason changes, 0 tables added / removed). The 80 rows stay blocked in the shipped (as-is) tables by design until the user imports the symbol with its target address; a real in-game import + effect (AP-11) remains open by definition - this proof is static (no target attach, no Lua execution).

### Windows fixture runtime evidence (2026-11-15, first Windows
function gate verified on the 0.51 build)

The fixture-target direct check documented in
`tests/windows/fixture_target/README.md` was executed against the
0.51 release state (repo `main` @ `9e5e906`, clean tree) on Windows
`Microsoft Windows NT 10.0.26300.0` x64 (PowerShell
5.1.26100.9818), MSVC `cl.exe` 19.44.35229 (Visual Studio BuildTools
2022, 14.44.35207, HostX64\x64), `/W4 /O2 /TC`:

- **Preflight** (run `20261115T035818Z-ed5ba8bd`,
  `build\windows-fixture\preflight-20261115T035818Z-ed5ba8bd\`,
  git-ignored): `Invoke-FixturePreflight.ps1 -Compiler MSVC` passed -
  `FixtureTarget.exe` sha256
  `b6a5c45ced721d345790a45d359747dfb7e69d28bea0dd6d2ea767e1e0d49086`
  (142,336 bytes, PE `0x8664`, exactly one `CT2T-FIX-2026-01`
  marker), `fixture_target.c` sha256
  `1b00c36ea6a2c4de3480c0777d6c13b8a450cd51bb9db8286480a725aab070a8`,
  `fixture.ct` sha256
  `418ba44f2fbfd11c2a8857909a807e519c2a87d1e974e991d1fb268df6a0e92f`
  (the byte-pinned `FIXTURE_CT_SHA256` probe constant); baseline PID
  3768: `value=1234`, `pause=0`, one tick per line, ticks 0 -> 3 over
  4 s; `preflight.json` status
  `target-baseline-passed-ce-and-trainer-unverified`.
- **Plan + trainer**: the in-build venv CLI
  (`build\runs\native-20261115T023110Z-4ed2835e\venv\Scripts\python.exe
  -m ct2trainer.native`) ran `inspect` (4/4 records supported,
  process `FixtureTarget.exe`, zero blocked), `prepare` (plan JSON)
  and `build` with the 0.51 `CT2Trainer-Template.exe` ->
  `FixtureTrainer.exe` sha256
  `38afb9790d3fb0f74bfb87b03707cda81d69187927207ae5e0834c5e0dd533bc`
  (16,901,681 bytes) under
  `build\windows-fixture\direct-check-20261115T040000Z-fixture\`.
- **Gate run**: the frozen generated trainer was started with
  `--fixture-target <preflight FixtureTarget.exe> --fixture-report
  fixture-report.json` (exit 0) and spawned the target itself; the
  report (`fixture-report.json`, schema `ct2trainer-fixture/v1`,
  status `passed`, `frozen_runtime: true`,
  `ce_runtime_used: false`) passed 14/14 observations -
  unique-process attach + AOB (PID 4976, marker address proven by an
  independent `ProcessMemory` reader), independent value readback
  4321, upstream Lua 5.3 record write + independent readback (5432),
  owned Lua worker (`createThread` / `sleep(10)` / write /
  termination), real Lua memscan + foundlist index + owned module
  read (exactly one hit at the AOB address), read-only keyboard /
  controller API (no physical input claim), pinned BSD NASM + MIT
  iced machine encoding (`89c883c064c3`), freeze confirms current
  value, pause patch (`FixtureAnchor+14` -> `01000000`, ticks frozen
  while persisted), concurrent trainer blocked (state lock), disable
  resumes ticks, saved switches after target restart (value NOT
  restored: PID 4976 -> 4996, `value=1234`, `pause=1` re-applied
  from the saved switch), trainer restart restores the saved switch,
  close restores the owned patch (`+14` -> `00000000`) and releases
  the state lock. `game_unverified` / `other_pc_unverified` /
  `proton_unverified` stay `true` per gate.

This closes the fixture-owned portion of the Windows runtime
evidence only. Real-game acceptance (pinned game builds), the
clean-machine protocol and the Steam Deck / Proton / touch protocol
remain open, so `runtime_unverified` stays set per
`documentation/native-verification.md` section 5 and the roadmap RT-6
acceptance. The full record (exact steps, hashes, observations) is in
`tests/windows/fixture_target/README.md` ("Verified direct check
(2026-11-15, 0.51)") and `documentation/native-verification.md`.

### Windows scan fixture runtime evidence (2026-11-15, owned
process/nth scan gate verified in the source runtime; the luacall
gate closed by the new owned luacall binding)

The owned process/nth scan fixture gate documented in
`tests/windows/scan_fixture/README.md` was executed on Windows
`Microsoft Windows NT 10.0.26300.0` x64 (PowerShell
5.1.26100.9818), repo `main` @ `a017d5e` plus the owned luacall
binding lane (the 0.52 content, below). The pre-0.51 repin build
`build/runs/fixture-repin-20261007T115729Z` had been cleaned, so
the fixture was rebuilt from the unchanged source (`scan_target.c`
sha256 `4c939ab3c42aeea7eb2211253af8f7bbb374646afd12d744d06685bb7b72808f`,
single git commit `b6c48cc`; the CT unchanged at sha256
`440a5bf3fdaaae5e2756eed16f8728efd3c65c7c40084e2a0685f2e2c83366db`)
with the same MSVC `cl.exe` 19.44.35229 (BuildTools 2022,
`/W4 /WX /Od /TC`, `/INCREMENTAL:NO`) into run
`native-scan-fixture-20261115T043627Z-cfea6da9` (git-ignored):
`verification.json` status `passed`, `ce_inputs: []`,
`runtime_verified: false` - x64 `NativeScanFixture.exe` sha256
`e54b12801564aed37ad9ee3ed3283459e53f9f69ee8042af73730fc0784c5315`
(PE `0x8664`) and x86 `NativeScanFixture.exe` sha256
`d66756a12c741caf163823a26643bce5c0a0369c8b689fc00f0a3f52fa8a626e`
(PE `0x014C`); `scan_probe.py` re-pinned to the fresh hashes
(documented re-pin practice).

The first x64 gate run (pre-owned-binding, 0.51 content) advanced
the exact-arch/target + patterns and compact-process-scan checks
and then failed the open luacall gate: the CT's second record
(`luaCall(ct2trainerNthAOB(...))`) was refused visibly with
`no luacall binding factory` (fail-closed, before any allocation or
write). The new owned luacall binding (see the 0.52 content
section below) closed the gate. Re-run through the source-runtime
launcher (0.51 in-build venv python, sha256
`5fc3c5244b5eef01a82fbefd1932d1382b79c72fe6e64ffe8df1e3ce3643f02f`,
`ct2trainer.native.launcher.main` with `--plan` /
`--scan-fixture-target` / `--scan-fixture-report`, exit 0), plans +
frozen scan trainers under
`build\windows-fixture\scan-check-20261115T044000Z-scan\`
(git-ignored; x64 plan sha256
`1a84220daa1d98f62668ea1c7761e703e0229de2ea19b1952df9b11fe4b086e5`,
x86 plan sha256
`fa1939cd1213f3471cb1f6fcca97644c048b3f1c23d8a503adbdc6eb9b09554a`):

- **x64 gate**: report `ct2trainer-owned-scan/v1` status `passed`,
  `frozen_runtime: false`, `ce_inputs: []`,
  `owned_markers_absent: true` - 8/8 checks passed:
  exact-architecture-target-and-three-module-patterns-with-private-buffer,
  compact-process-scan-real-held-publication-and-independent-readback,
  nth-module-source-adapter-confirmed-and-journaled,
  earlier-new-match-does-not-rebind-disable-and-both-scopes-restore-exactly,
  fresh-reactivation-rescans-and-saves-current-occurrence,
  target-restart-reapplies-confirmed-wishes-to-fresh-captured-addresses,
  controller-restart-restores-saved-confirmed-records,
  final-off-and-normal-target-cleanup. The nth scan is module-bounded
  (three module occurrences; the `add-first` command adds an earlier
  occurrence while the trainer is active, and the disable provably
  does NOT rebind to it) and journaled per receipt
  (`ct2trainer-nth-aob-result/v1`); terminal receipts in
  schema-valid terminal states (1 `target-exited`, 3 `abandoned`).
- **x86 gate**: same 8/8 pass against the fresh x86 target
  (`d66756a1...`), `target_architecture: x86`,
  `frozen_runtime: false`, `ce_inputs: []`.

The frozen scan gate (the generated `ScanTrainer.exe`,
`frozen_runtime: true`) was re-run at the 0.52 release cut: the
two frozen scan trainers were regenerated from the same plans
with the 0.52 template stub (sha256
`23e8fed027b0e50f5bc1f81f7b7b626b6df951f5de8ba2a0e7c43fefbbf2d4a9`
- the pre-cut trainers carried the pre-binding 0.51 template),
and both reports `ct2trainer-owned-scan/v1` passed -
`frozen_runtime: true`, `ce_inputs: []`,
`owned_markers_absent: true`, 8/8 checks each, plan identity
identical to the source runtime (x64
`1a84220daa1d98f62668ea1c7761e703e0229de2ea19b1952df9b11fe4b086e5`,
x86
`fa1939cd1213f3471cb1f6fcca97644c048b3f1c23d8a503adbdc6eb9b09554a`),
terminal receipts in schema-valid terminal states (1
`target-exited`, 3 `abandoned`) - frozen x64 trainer sha256
`283e50759750774bcd3c3b8c04020a58f87ac3ff94e4f74f233a28305d7745f5`
(16,904,585 bytes), frozen x86 trainer sha256
`8ebc01935a3bb70bfac6439c30c3f3ec8d540368426a8e79c189009a4703cb12`
(16,904,585 bytes). This closes the scan-fixture portion of the
Windows runtime evidence only: real-game, clean-machine and
Deck / Proton / touch acceptance remain open, so
`runtime_unverified` stays set per
`documentation/native-verification.md` section 5 and the roadmap
RT-6 acceptance. Full record in
`tests/windows/scan_fixture/README.md` ("Verified scan gate
(2026-11-15, source runtime)" + "Verified frozen scan gate
(2026-11-15, 0.52 build cut)") and
`documentation/native-verification.md`.

### Windows String fixture runtime evidence (2026-11-15, owned
String gate verified in the source runtime after the 0.52 cut)

The owned String fixture gate documented in
`tests/windows/string_fixture/README.md` was executed on Windows
`Microsoft Windows NT 10.0.26300.0` x64 (PowerShell
5.1.26100.9818), repo `main` @ `3519dcd` (post-0.52; the 0.52
content set is code-identical, so the 0.52 in-build venv python
serves as the source-runtime interpreter with `PYTHONPATH=src`).
The 2026-10-07 repin build
`build/runs/fixture-repin-20261007T115729Z` had been cleaned, so
the fixture was rebuilt from the unchanged source
(`string_target.c` sha256
`9c69ea3549387956551e96d501a5184765d59df36cae2cc32936ca81b0877652`,
single git commit) with the same MSVC `cl.exe` 19.44.35229
(BuildTools 2022, `/W4 /WX /Od /TC`, nonincremental link) into run
`native-string-fixture-20261115T085726Z-b2cade29` (git-ignored):
`verification.json` status `passed`. The fresh builds are
byte-nondeterministic (a second independent rebuild produced
different hashes for both architectures), so
`string_probe.py` `TARGET_SHA256` was re-pinned to the fresh EXEs
(documented re-pin practice, as for the scan lane).

Layout outcome of the rebuild (proved by the children's own
`ct2trainer-owned-string-target/v1` metadata, two independent
rebuilds in agreement):

- x64: identical to the 2026-10-07 layout (`module_bytes`
  `0x2A000`, all buffer / pointer RVAs unchanged) - the x64 CT is
  unchanged (sha256
  `97e36a533db823542bed0830cd07a0eaedc8b1f34ff36d108c2c3edf69e3c10e`)
  and the freshly compiled x64 plan fingerprint is byte-identical
  to the pinned
  `fc1ff36bcfa1bba926cf792a0e62ec619aaaa21866f424a19cbe4d2bb07c59f8`
  (compiler determinism confirmed).
- x86: the static data block sits a uniform 0x40 lower than the
  2026-10-07 build (ascii `0x1DE40` -> `0x1DE00`, utf16
  `0x1DE58` -> `0x1DE18`, fixed `0x1DE88` -> `0x1DE48`, readonly
  pointer `0x1DE98` -> `0x1DE58`, executable pointer `0x1DE9C` ->
  `0x1DE5C`; `module_bytes` unchanged at `0x22000`, guarded-buffer
  spacing and pointer-slot layout unchanged). The x86 CT
  addresses were re-pinned to the fresh layout (all six records,
  incl. the prefix-overlap byte at ascii+1), the probe
  `LAYOUT['x86']` moved with them, and the new pins are CT sha256
  `95e30b8ef100e16414b43d916e1d70ef025131433fd8847fea50f0dc170ff984`
  and plan fingerprint
  `e49036db5a725a08ebaa3e499a74e9dde4913b2d5265a9cf070912f5312c6640`.
  The `TARGET_SHA256` hash gate still bounds every acceptance, so
  a future rebuild with a different layout is refused before any
  child spawn, never mis-tested.

Re-run through the source-runtime launcher (0.52 in-build venv
python, `PYTHONPATH=src`, `ct2trainer.native.launcher.main` with
`--plan` / `--string-fixture-target` / `--string-fixture-report`,
exit 0), plans + reports under
`build\windows-fixture\string-check-20261115T095000Z-string\`
(git-ignored; x64 plan file sha256
`1510ee78b9eca163ed6b6e1210c0512ccb0f951651ba5f7ffcfe84c4081b0a20`,
x86 plan file sha256
`ca3a7e03fc6e54e206d1213fd3d3b2596dcc74711827c579a6b8843a71bf6b1f`):

- **x64 gate**: report `ct2trainer-owned-string/v1` status
  `passed`, `frozen_runtime: false`, `ce_inputs: []`,
  `owned_markers_absent: true` - 14/14 checks passed:
  exact-child-image-identity-architecture-regions-rvas-and-sentinels,
  real-ascii-utf16-surrogate-and-fixed-embedded-zero-reads,
  invalid-encoding-length-and-nul-refuse-before-effect,
  ascii-precise-prefix-held-write-retains-declared-tail-and-guards,
  utf16-units-surrogate-and-aligned-terminator-write-preserves-tail,
  fixed-literal-exact-units-including-embedded-zero,
  read-only-and-rwx-regions-refuse-without-changing-bytes-or-protection,
  freeze-preserves-new-unowned-tails-and-restores-fixed-owned-last-byte,
  fresh-held-freeze-repairs-owned-prefix-only-with-independent-readback,
  frozen-prefix-overlap-refuses-before-effect,
  apply-updates-variable-length-freeze-intent-without-stale-tail-replay,
  live-controller-restart-drops-freeze-and-never-saves-or-replays-string-values,
  target-pid-creation-restart-attaches-fresh-without-value-or-freeze-replay,
  normal-final-close-sentinels-markers-and-owned-target-exit.
- **x86 gate**: same 14/14 pass against the re-pinned x86 target
  (`3c22495e86ace0999b64f10d35e2c276d753d62667daa2347077cc76009f5ab7`),
  `target_architecture: x86`, `frozen_runtime: false`,
  `ce_inputs: []`.

Re-pin before the 0.52.1 cut (2026-11-15, source runtime): the
string lane's pin build had been cleaned before the 0.52.1 release
cut, so the fixture was rebuilt a second time from the same
unchanged source (`string_target.c` sha256
`9c69ea3549387956551e96d501a5184765d59df36cae2cc32936ca81b0877652`,
MSVC `cl` 19.44.35229, `/W4 /WX /Od /TC`, nonincremental link) into
run `native-string-fixture-20261115T174324Z-45f4` (git-ignored),
`verification.json` (schema
`ct2trainer-owned-string-build/v1`) status `passed`,
`ce_inputs: []`. `string_probe.py` `TARGET_SHA256` moved again to
the fresh EXEs (x64
`7b815ff5148180b434a7ebe543411b54e4d5ce90399ed83e4bf8ecc5f77eb0fd`,
x86
`7876bf70a8feab52a5774802708d82f1eab36f435231ba3045c59a7b7a7f0668`);
both pinned CTs are unchanged and the canonical plan fingerprints
(`PLAN_SHA256`) still hold against the freshly compiled plans, so
no compiler drift. Both gates re-ran through the
source-runtime launcher against the fresh targets, plans +
reports under `build\windows-fixture\string-check-20261115T175237Z\`
(git-ignored): both `ct2trainer-owned-string/v1` status `passed`,
14/14 checks per architecture, `source_runtime: true`,
`ce_inputs: []`, `owned_markers_absent: true`.

The frozen String gates (the generated string trainers,
`frozen_runtime: true`) were re-run at the 0.52.1 release cut -
see the 0.52.1 release build record below and "Verified frozen
String gate (2026-11-15, 0.52.1 build cut)" in
`tests/windows/string_fixture/README.md`. This closes the
String-fixture portion of the Windows runtime evidence only:
real-game, clean-machine and Deck / Proton / touch acceptance
remain open, so `runtime_unverified` stays set per
`documentation/native-verification.md` section 5 and the roadmap
RT-6 acceptance. Full record in
`tests/windows/string_fixture/README.md` ("Verified String gate
(2026-11-15, source runtime)") and
`documentation/native-verification.md`.

### Windows x86 debug-hook fixture runtime evidence (2026-11-15,
owned x86 debug-hook gate verified in the source runtime after the
0.52 cut)

The owned x86 debug-hook fixture gate documented in
`tests/windows/debug_hook_fixture/README.md` was executed on Windows
`Microsoft Windows NT 10.0.26300.0` x64 (PowerShell
5.1.26100.9818), repo `main` @ `0367d7b` (post-0.52; the 0.52
content set is code-identical, so the dev venv python serves as the
source-runtime interpreter with `PYTHONPATH=src`). The 2026-10-07
repin build `build/runs/fixture-repin-20261007T115729Z` had been
cleaned, so the fixture was rebuilt from the unchanged source
(`hook_stress_target.c` sha256
`967e035a7aef7b213726d4fd80ffb03d0d214224aabeeebcbda1a27468cc05f1`,
single git commit) with the same MSVC `cl.exe` 19.44.35229
(BuildTools 2022, `/W4 /WX /Od /TC`, nonincremental link) through the
directory's new first-party recipe
`tests/windows/debug_hook_fixture/Invoke-DebugHookFixtureBuild.ps1`
(x86), into run
`native-debughook-fixture-20261115T104212Z-c84316ed` (git-ignored):
`verification.json` (schema
`ct2trainer-owned-debughook-build/v1`) status `passed`.

Unlike the String lane, this re-pin is hash-only: the gate CT is
unchanged (sha256
`6d04714ec6729abf00798d6736eba687c9588c5d4c457c90d9f302f5e442f7c8`,
its entry is an `aobscanmodule` AOB - no fixed RVAs to move) and the
AA program source is unchanged (`SOURCE_SHA256`
`eacbbf87af4c98d7217a3bf0c27b783379a71bc8c0c73a932c08f7dd08553148`
holds), so only `x86_probe.py` `TARGET_SHA256` moved to the fresh x86
EXE (`12f8304ef6857e08a67f5204dbdeff0456d6be3a4861561def8fe68d137c94cb`).
A read-only pre-flight spawn proved the fresh child before the
re-pin (the metadata line contract - pid / pointer_size 4 /
entry_size 9 / integer result/calls/bad/churn/stop - plus the exact
12-byte entry pattern `8B 44 24 04 83 C0 01 90 90 C2 04 00` read back
through the child's own reported entry address, with observed
`result=4`, `calls>30`, `bad=0`); the `TARGET_SHA256` hash gate still
bounds every acceptance, so a future rebuild with a different entry
or protocol is refused before any child spawn.

Re-run through the source-runtime launcher (dev venv python,
`PYTHONPATH=src`, `ct2trainer.native.launcher.main` with `--plan` /
`--x86-fixture-target` / `--x86-fixture-report`, exit 0), plan +
report under `build\windows-fixture\x86-check-20261115T105517Z\`
(git-ignored; plan file sha256
`f1eed5ff928ac90a7cc87a652543b9f5b35d7cd98b6950daaa5f2729f73b0926`,
canonical plan sha256
`81bbc942c9b626af46c924a514f0af91e9da7ab914aba0cf91e18a25f3de7f0d`):
report `ct2trainer-owned-x86/v1` status `passed`,
`frozen_runtime: false`, `ce_inputs: []` - 6/6 checks passed:
canonical_x64_source_plan_refused_before_target_session_or_effect,
explicit_x86_ct_nasm_pushad_pushfd_hook_confirmed_4_to103_and_saved,
x86_lua_pointer_remote_export_and_coordinated_literal_write_independent_readback,
exact_x86_disable_and_retired_executable_retention,
exact_x86_target_exit_finalizes_receipts_and_preserves_saved_on,
saved_x86_on_restores_on_fresh_identity_and_final_disable_closes
(the debugger-coordinated hook evidence carries 8 held thread-context
observations; the restarted target obtained a fresh identity). The
frozen x86 gate (the generated x86 trainer, `frozen_runtime: true`)
is re-run at the next release cut. This closes the x86-fixture
portion of the Windows runtime evidence only: real-game,
clean-machine and Deck / Proton / touch acceptance remain open, so
`runtime_unverified` stays set per
`documentation/native-verification.md` section 5 and the roadmap RT-6
acceptance. Full record in
`tests/windows/debug_hook_fixture/README.md` ("Verified x86 gate
(2026-11-15, source runtime)") and
`documentation/native-verification.md`.

### Windows hook + Lua-record fixture runtime evidence (2026-11-15,
owned hook gate and owned Lua-record gate verified in the source
runtime after the 0.52 cut)

The owned executable-hook fixture gates documented in
`tests/windows/hook_fixture/README.md` were executed on Windows
`Microsoft Windows NT 10.0.26300.0` x64 (PowerShell
5.1.26100.9818), repo `main` @ `cb04cc8` (post-0.52; the 0.52
content set is code-identical, so the dev venv python serves as the
source-runtime interpreter with `PYTHONPATH=src`). The 2026-10-02 pin
build had been cleaned, so the shared x64-only fixture
(`NativeHookFixture.exe`) was rebuilt from the unchanged source
(`hook_target.c` sha256
`ec84fbe293257a847e6eb14d5a56ca72dfd3acc466a4e75b979289c3795d0b7d`,
single git commit) with the same MSVC `cl.exe` 19.44.35229
(BuildTools 2022, `/W4 /WX /Od /TC`, nonincremental link) through the
directory's new first-party recipe
`tests/windows/hook_fixture/Invoke-HookFixtureBuild.ps1` (x64), into
run `native-hook-fixture-20261115T112832Z-137263bc` (git-ignored):
`verification.json` (schema `ct2trainer-owned-hook-build/v1`) status
`passed`, EXE sha256
`37c02a22bff3c1b46033e7ff8ef37338fb3f8c8fa70f8b5e6e3bb0fab1567421`,
PE machine 0x8664.

The re-pin is hash-only: both gate CTs are unchanged on disk
(`hook_trainer.ct` sha256
`41f98a015e72244e55e82cf7c2e09c26e87330f6ce800557a7362b409d1eff56`
holds the `hook_probe.py` pin, `lua_trainer.ct` sha256
`6779cb6ce8f7e03cc4aacf7fb18d6677ecb7e2e520e6ff64335f063c4c74654f`
holds the `LUA_CT_SHA256` pin) and all three Lua-record source
profiles (`LUA_SOURCE_SHA256` / `STATIC_SOURCE_SHA256` /
`FLAG_SOURCE_SHA256`) are unchanged, so only `lua_record_probe.py`
`TARGET_SHA256` moved to the fresh x64 EXE
(`37c02a22bff3c1b46033e7ff8ef37338fb3f8c8fa70f8b5e6e3bb0fab1567421`);
`hook_probe.py` pins no target hash by design (name-attach, the hash
is recorded in the report evidence). A read-only pre-flight spawn
proved the fresh child before the re-pin: the bounded metadata line
contract (pid / entry / result / calls, all integers), the unique
8-byte entry pattern on disk (file offset `0x22e00`, RVA `0x26000`
in the dedicated `.tfnhook` section) read back through the child's
own reported entry address, the packed export pair from the on-disk
export directory (`fixture_result` RVA `0x22bc0`, `fixture_calls`
RVA `0x22bc4`), one common implied image base across all three
metadata addresses, and live callers observed at `result=4`,
`calls>20`; the `TARGET_SHA256` hash gate still bounds every
acceptance, so a future rebuild with a different entry or protocol is
refused before any child spawn.

Re-run through the source-runtime launcher (dev venv python,
`PYTHONPATH=src`, `ct2trainer.native.launcher.main` with `--plan` /
`--hook-fixture-target` / `--hook-fixture-report` and then `--plan` /
`--lua-fixture-target` / `--lua-fixture-report`, both exit 0), plans
+ reports under `build\windows-fixture\hook-check-20261115T135250Z\`
(git-ignored; hook plan file sha256
`9234138b05e8337998255c32cbc7bacf467a7e3592c68ea8dd468e48346268dc`,
canonical plan sha256
`63b98c5ac105e5969d396bd2b0f629316189802e97515a9751df708db177bfcd`,
2/2 supported - Lua plan file sha256
`e15ec3481ba048c08e6788a444c408ba5acd2c5f4afdafe5dc0a4b2f91d5f30c`,
canonical plan sha256
`620f96597653151e1a69d235bc9a8ad15505c9e4012146f94c2986d08570433e`,
2/2 supported, `validate_fixture_plan` OK):

- Hook report `ct2trainer-frozen-hook/v1` status `passed`,
  `frozen_runtime: false`, `ce_inputs: []` - 7/7 checks passed:
  remote-export-value-address-and-original-effect,
  embedded-ct-nasm-iced-debugger-hook-confirmed-and-saved,
  embedded-upstream-lua53-record-write-independent-readback,
  exact-disable-effect-and-saved-wish-cleared,
  retired-cave-remains-readable-before-target-exit,
  exact-target-exit-finalizes-retained-code,
  controller-state-ownership-released (`game_unverified: true` stays
  set per gate).
- Lua report `ct2trainer-frozen-lua-record/v1` status `passed`,
  `frozen_runtime: false`, `ce_inputs: []` - 4/4 checks passed:
  ct_compiler_to_automatic_lua_receipts_owned_write_and_cooperative_worker,
  scoped_code_data_provider_and_dependency_refusal_before_cancellation,
  disable_lua_owned_receipt_main_inverse_raw_undo_and_callback_cancellation,
  fresh_activation_exact_target_exit_finalization_and_confirmed_saved_state_restart.

Both frozen gates (the generated trainer, `frozen_runtime: true`) are
re-run at the next release cut. This closes the hook / Lua-record
fixture portion of the Windows runtime evidence only: real-game,
clean-machine and Deck / Proton / touch acceptance remain open, so
`runtime_unverified` stays set per
`documentation/native-verification.md` section 5 and the roadmap RT-6
acceptance. Full record in
`tests/windows/hook_fixture/README.md` ("Verified hook + Lua-record
gates (2026-11-15, source runtime)") and
`documentation/native-verification.md`.

### Windows global fixture runtime evidence (2026-11-15, owned
global gate verified in the source runtime after the 0.52 cut, both
architectures)

The owned global-allocation fixture gate documented in
`tests/windows/global_fixture/README.md` was executed on Windows
`Microsoft Windows NT 10.0.26300.0` x64 (PowerShell
5.1.26100.9818), repo `main` @ `992326c` (post-hook + Lua-record
lane; the 0.52 content set is code-identical, so the dev venv python
serves as the source-runtime interpreter with `PYTHONPATH=src`). The
2026-10-07 pin build of both targets had been cleaned, so
`NativeGlobalFixture.exe` was rebuilt for x64 and x86 from the
unchanged source (`global_target.c` sha256
`c44cbe404954678ca753f81b17f6d9c1c17d16558755a79bcb982a983ebec6aa`)
with the same MSVC `cl.exe` 19.44.35229 (BuildTools 2022,
`/W4 /WX /Od`) through the directory's committed recipe
`Invoke-GlobalFixtureBuild.ps1` (both archs default, the 16-byte
marker `CT2T-GLB-2026-01` and the probe prologue each verified to
occur exactly once per image) into run
`native-global-fixture-20261115T144546Z-f569` (git-ignored):
`build.json` (schema `ct2trainer-owned-global-build/v1`) status
`passed`, `ce_inputs: []`, x64 EXE sha256
`cd74ef9285309e95251eea5df3181c5134cf4c6487b0965629114a96a188387e`
(146,432 bytes, PE machine 0x8664), x86 EXE sha256
`b69cc968997d1ede53176aaa6c8cdbfebe6deee7838b7f064270f6dc8530bc56`
(121,344 bytes, PE machine 0x14C).

The re-pin is hash-only: both pinned CTs are unchanged on disk
(`global_alloc_x64.ct` sha256
`a27eb49eb76b628c7e3c3703d1018f206f00feab5d5c6e46ea032f53c28f92f6`,
`global_alloc_x86.ct` sha256
`99fab3bdaa7c8beffddbad9a1345801c87127e4a5bb78f6afd3cec807b4be65c`)
and the fixture source is unchanged, so only
`global_probe.py` `TARGET_SHA256` moved for both architectures. The
canonical plan fingerprints (`PLAN_SHA256`) still hold - the compiled
plans match them byte-for-byte, so no compiler drift: x64
`cf8fdfbc77a91ae811ac12cc4c6e4ea797cc168948ae6298f4e473936c661c00`,
x86 `312a753e3df1e71ec8fdb652b98c2880cc5b895febd9aff28e3a8897903b9982`.
A read-only pre-flight spawn proved both fresh children before the
re-pin: the bounded metadata line contract (`ct2trainer-owned
-global-target/v1`, all integer keys, exact sentinel hex), the
marker bytes at `module_base + marker_rva` and the probe prologue at
`module_base + probe_rva` read back byte-exact through independent
`OpenProcess` / `ReadProcessMemory`, one `probe` status reply
(`sequence=1`, `probe_value=0x5A5B5C5D`) and the `quit` exit 0; the
`TARGET_SHA256` hash gate still bounds every acceptance, so a future
rebuild with a different layout or protocol is refused before any
child spawn.

Re-run through the source-runtime controller (dev venv python,
`PYTHONPATH=src`, `global_probe.run_probe(plan, target, report)` per
architecture with fresh `'x'` reports; both plans compiled 2/2
supported - x64 plan file sha256
`1c42341c02f40934f76809c9b0d9b7d71163b4b240b6d858b006460c3213a881`,
x86 plan file sha256
`3a14a5ef5fe3d91b731aa915770c061f258fa1becefac7754584dced6bf6c099` -
plans + reports under
`build\windows-fixture\global-check-20261115T145222Z\`,
git-ignored): both reports `ct2trainer-owned-global/v1` status
`passed`, `source_runtime: true`, `frozen_runtime: false`,
`ce_implementation_inputs: []`, `owned_markers_absent: true` -
14/14 checks passed per architecture (exact-child-image-identity
and module metadata; baseline probe returns the pinned original
constant; global enable allocates RW storage near the marker and
initializes 333; the patched entry returns the held global value
through the real code path; the value-record write through the
symbol lands in the held global storage; disable restores the entry
bytes and retains the global storage; the value symbol is hidden
after disable while the storage remains; the second controller
refuses the live state claim; target exit retires the pool and
removes the terminal receipt; normal close after exit confirms
cleanup; the stale pool journal alone blocks a new controller; a
fresh spawn attaches a fresh identity with the original probe; the
fresh session re-allocates the global and the roundtrip succeeds;
normal final close with sentinels, markers and owned target exit);
plus the recorded live-close fence per architecture (refusal
"Shared globals and their retired consumers remain owned until exact
target exit. Preserve the session and receipts.", entry restored,
storage retained, all markers preserved).

This closes the global-fixture portion of the Windows runtime
evidence only: the frozen re-run (the generated trainer,
`frozen_runtime: true`) happens at the next release cut; real-game,
clean-machine and Deck / Proton / touch acceptance remain open, so
`runtime_unverified` stays set per
`documentation/native-verification.md` section 5 and the roadmap RT-6
acceptance. Full record in
`tests/windows/global_fixture/README.md` ("Verified owned global
gates (2026-11-15, source runtime)") and
`documentation/native-verification.md`.

### Windows clock fixture runtime evidence (2026-11-15, owned
clock gate verified in the source runtime after the 0.52 cut, both
architectures)

The owned local clock fixture documented in
`tests/windows/clock_fixture/README.md` was executed on Windows
`Microsoft Windows NT 10.0.26300.0` x64 (PowerShell
5.1.26100.9818), repo `main` @ `fc20da5` (post-global-lane; the
0.52 content set is code-identical, so the dev venv python serves
as the source-runtime interpreter with `PYTHONPATH=src`). No
re-pin is needed: the fixture consumes no pinned target image -
the clock sources are production code under
`src/ct2trainer/native/clock/` and are unchanged on disk
(`clock_core.h` sha256
`cdf229125da7bfc0da59dbe6e40ec5e55df2d7e9afa5ae08db79924987b4cb4d`,
`clock_core.c` sha256
`d97accc2dd9b30527689b284bea99c66af2f3c6484be795dda85c93191af0245`),
and the gate compares the fresh EXE's integer-conversion vectors
against an in-process arbitrary-precision oracle rather than
against a byte-pinned binary.

Clock EXE gate (`Invoke-ClockFixture.ps1`, both archs default,
MSVC `cl.exe` 19.44.35229 BuildTools 2022, `/W4 /WX /O2`): run
`native-clock-20261115T151926Z-a58a` (git-ignored),
`verification.json` (schema `ct2trainer-clock-verification/v1`)
status `passed` - x64 `NativeClockFixture.exe` sha256
`ffc4403f4087abf5d0b054c3f08704cbb8f480ce0efee426ac8064a5529517cd`
(PE machine 0x8664, 1,146 internal checks, 256 conversion vectors,
exit 0) and x86 `NativeClockFixture.exe` sha256
`8b4db62bf9b56ea1163e85cf54f5d776718d7ec8685e05f9d300e078a3bc1e5a`
(PE machine 0x14C, 1,146 internal checks, 256 conversion vectors,
exit 0). The env-gated oracle tests
(`tests/test_native_clock.py`, run with
`CT2TRAINER_CLOCK_FIXTURE` pointed at each fresh EXE) passed 2/2
per architecture: the local rate / epoch / lease / fault /
concurrency contract check and the 256-case integer-conversion
check against the arbitrary-precision reference (including the
overflow-into-`UINT64_MAX` statuses).

Owned local adapter DLL lane
(`Invoke-ClockAdapterFixture.ps1`, both archs default, production
build without the `-TestPlatformFault` instrumented export,
`/W4 /WX /O2 /MT`): run
`native-clock-adapter-20261115T153125Z-da22` (git-ignored),
`verification.json` (schema
`ct2trainer-clock-adapter-verification/v2`) status `passed`,
`test_only_platform_fault_export: false` - 14 host runs (7 modes
per architecture: fake 79 checks, calibration 19, real 809,
deadline 27, cancel 35, cancel_busy 27, fence_concurrency 25, each
exit 0, each host loading only its exact freshly built DLL): x64
`NativeClockAdapter.dll` sha256
`58ceeb327796a061f79fa8294f5a047bcbf032e1c95997d2adb122fee1d80e7d`
(host `NativeClockAdapterFixture.exe` sha256
`15cef54b914a5e7974583ccdd25e7402bb909e7a053f82237768f68e0c58aba5`)
and x86 `NativeClockAdapter.dll` sha256
`b8174c4af4c89797ebc2670e75075c9f3bb9173cabedbe4765c7e74b09cf18d0`
(host `NativeClockAdapterFixture.exe` sha256
`2daf4a64203a4b54c6a783cf061ae8b49fa9161c707aad0047ac3d573fd42672`).
The optional instrumented lane
(`Invoke-ClockAdapterFixture.ps1 -TestPlatformFault`) passed the
same day: run `native-clock-adapter-fault-20261115T160210Z-fcc5`
(git-ignored), `verification.json` (schema
`ct2trainer-clock-adapter-verification/v2`) status `passed`,
`test_only_platform_fault_export: true` - 16 host runs (the 7
production modes + the instrumented `platform` mode with 19 checks
per architecture, each exit 0): instrumented x64
`NativeClockAdapter.dll` sha256
`f51fdca389cda20349de9318fec75319d7ad68d196f16d898697757bf995e5ac`
(host `NativeClockAdapterFixture.exe` sha256
`4874eef3a4e2322eeb7db5c34fced9315f80cdfc8aa6bd2777f76da2832094ce`)
and instrumented x86 `NativeClockAdapter.dll` sha256
`1aab919b266c31f2c11f3cf0df1413074356d2185f7a33b872000280000e0914`
(host `NativeClockAdapterFixture.exe` sha256
`e0a12c1e5438d19c8fb6c79e7639645de1d5d57beb9eb41bd8d0d59d076a2191`).
Faulted submissions are rejected and a fault during a pending
command produces the explicit snapshot-less fault ACK; the
production DLLs carry no fault-injection export.

This closes the clock-fixture portion of the Windows runtime
evidence only: hook admission/relocation, remote control, static /
dynamic API interception and the game / Proton claims remain open
per the RT-6 acceptance, so `runtime_unverified` stays set per
`documentation/native-verification.md` section 5. Full record in
`tests/windows/clock_fixture/README.md` ("Verified clock gate
(2026-11-15, source runtime)") and
`documentation/native-verification.md`.

### Windows code-patch fixture runtime evidence (2026-11-16 +
2026-11-20, owned code-patch gate verified in the source runtime,
x64 + x86)

The 9th Windows function gate (RT-6 fixture-owned, house pattern per
`global_probe.py`) landed as the code-patch fixture:
`tests/windows/codepatch_fixture/codepatch_target.c` +
`Invoke-CodePatchFixtureBuild.ps1` (owned source sha256
`89f1bef4b4f59fbd6653bd9eb1ff6777d321c740bde30d2741f7af56fe7a52e9`,
7,679 B; recipe sha256
`27f627e804c33f8214f3a6203ee90c75dad67dfa493c23224019413f7ef1c27d`),
the two pinned CTs
`tests/fixtures/codepatch/codepatch_x64.ct` (sha256
`3219ee42a0cab3f40a66fce762c62c6e0b49140e91fcff671759e8354d78bc31`,
1,226 B) / `codepatch_x86.ct` (sha256
`de7be66c3ef09747a7a475539aed9afc2c77af0affb0e8d5ee4aaa50d61369d8`,
1,242 B - four `<CodeEntry>` records each, CheatEngineTableVersion
45, static `NativeCodePatchFixture.exe+<RVA>` addresses, lowercase
hex captures), the new pure gate
`src/ct2trainer/native/codepatch_probe.py` (report schema
`ct2trainer-owned-codepatch/v1`, metadata
`ct2trainer-owned-codepatch-target/v1` exact 19-key set, status
`ct2trainer-owned-codepatch-status/v1`; plan validation binds
`validate_plan` + `plan_architecture` + schema 2 + exact CT sha +
`process_name` + canonical plan fingerprint) and the launcher pair
`--codepatch-fixture-target` / `--codepatch-fixture-report` in
`launcher.py` (orphan flag or mixed gate refused before the plan is
read, exit 2; report reserved by `run_probe`). The gate exercises the
real RT-5 item B `code_patch` record lifecycle against a live owned
target - data-page publish / capture / restore through the ordinary
transaction, overlap refusal, target-changed refusal, already-active
adoption, executable-page routing through the verified hook
coordinator, the restore-mismatch engine block with its
blocked-session close fence, target-exit finalization of the blocked
session, saved-ON replay of both routes on a fresh identity,
replayed disables, normal close after exit - plus a dedicated
recorded live-close fence (a blocked live close on a third owned
target refuses with a `False` return and the exact "code-patch
restore mismatch" reason, touches nothing in the target and preserves
`state.lock` / `session.json` / `state.json` (both saved wishes) /
the `enabled`-state executable journal across the target exit).
External-writer simulation goes through the target's own protocol
(`setdata A|B <hex>`), effects re-proven by the independent
`ProcessMemory` reader.

Built with MSVC `cl.exe` 19.44.35229 (BuildTools 2022, `/W4 /WX
/Od`) through the committed recipe into run
`build\runs\native-codepatch-fixture-20261116T032022Z-bdd3\`
(git-ignored): `build.json` (schema
`ct2trainer-owned-codepatch-build/v1`) status `passed`,
`ce_inputs: []`, x64 EXE sha256
`3f217da553159221216db43c6c8e83481d5da2869edcdf68ca4f66980a9b891f`
(147,456 B, PE machine 0x8664, marker / data_a / data_b / probe
occurrence 1 each), x86 EXE sha256
`288855467feab361c2d27a64a4ff68bb73687923d8e3984003a3c7fe77ae6a85`
(PE machine 0x14C, same occurrence proof). The x64 RVAs were
measured from the live target's metadata line (marker 0x18350,
data_a 0x23000, data_b 0x23008, overlap 0x23004 = data_a + 4, probe
0x11F0); the x86 RVAs were measured statically by a PE section walk
cross-proven byte-exact against the x64 runtime metadata (marker
0x16190, data_a 0x1D000, data_b 0x1D008, overlap 0x1D004, probe
0x11A0). Both pinned CTs compile to the pinned canonical plans (4
supported / selected `code_patch` records, zero blocks / warnings,
counts `{total: 4, supported: 4, actionable: 0, blocked: 0,
headings: 0}`; x64 trainer_id `bbafd3e7ad4b1731`, plan fingerprint
`6b0ce466529127e1497cc1e47e7ca4d3bbaba198564c1bbb701b4c57155cffa3`,
plan file sha256
`cef82a71b2cf082a7764f0fd203a47634106468001f3a0eee5496e1dde9360c8`;
x86 plan fingerprint
`c67846921cafeedb36387e465efa88fdaa95e80c7526bc485df817b8d6a28061`).

Re-run through the source-runtime launcher (dev venv python,
`PYTHONPATH=src`; plan + report under
`build\windows-fixture\codepatch-check-20261116T082357Z\`,
git-ignored): x64 report `ct2trainer-owned-codepatch/v1` status
`passed`, `source_runtime: true`, `frozen_runtime: false`,
`ce_implementation_inputs: []`, `owned_markers_absent: true`,
launcher exit 0 - 14/14 checks passed (exact-child-image-identity
and module metadata; baseline data / exec / marker sentinels; data
enable publishes the Actual bytes and captures the baseline original;
the overlapping record is refused with zero writes while the first
patch is applied; data disable restores the captured original; the
target-changed enable is refused with zero writes; the already-active
state is adopted without a write and the no-write disable leaves the
dirty bytes in place; the executable enable patches the live entry
and the target's own protocol executes it (probe 0x46474849) with
exactly one hook journal; the restore mismatch keeps the record
applied and blocks the engine; the blocked engine refuses actions
and a second controller's live state claim; target exit finalizes
the blocked session through `close-after-blocked` (journal unlinked
on identity-confirmed exit, `state.lock` / `session.json` released,
both saved wishes persisted in `state.json`, shared clean); the
saved-ON replay on a fresh identity re-applies both routes (hook
manager for the executable, transaction for the data, captured
original still the baseline); the replayed disables restore the
exact originals and retain the `retired` terminal receipt; the
normal close after exit confirms cleanup), plus the recorded
live-close fence (see above). The x86 source-runtime run
**passed 14/14** on 2026-11-20 (report stamp
`20261119T235133Z` UTC; plan + report under
`build\windows-fixture\codepatch-x86-check-20261119T235133Z\`,
git-ignored): x86 report `ct2trainer-owned-codepatch/v1` status
`passed`, `source_runtime: true`, `frozen_runtime: false`,
`ce_implementation_inputs: []`, `owned_markers_absent: true`,
launcher exit 0 - the same 14 checks as the x64 run, all
passed, against the pinned x86 target (sha256
`288855467feab361c2d27a64a4ff68bb73687923d8e3984003a3c7fe77ae6a85`,
PE machine 0x14C, pointer width 32, canonical plan fingerprint
`c67846921cafeedb36387e465efa88fdaa95e80c7526bc485df817b8d6a28061`;
the live module metadata confirms the static PE-section-walk
x86 RVA measurement byte-exact - marker 0x16190, data_a
0x1D000, data_b 0x1D008, overlap 0x1D004, probe 0x11A0 - and
the target's own protocol executed the patched probe entry
0x46474849 through the verified hook coordinator with exactly
one journal), plus the same recorded live-close fence (third
owned target, `False` return with the exact "code-patch
restore mismatch: bytes at 0xB8D008 changed externally;
refusing to overwrite foreign bytes" reason, `data_retained:
true`, `state.lock` / `session.json` / `state.json` / the
`enabled`-state executable journal
`9c23522729b64942bc874f4f302e89c2.json` preserved across the
target exit). Machine note: on this VM the x86 target launches
only from an elevated parent - a non-elevated `CreateProcess`
fails with Win32 740 (the name + architecture launch-block
heuristic documented above: any x86 executable with a
"patch"-like name was refused regardless of content, path,
parent or caller context while x64 binaries with the same
names, x86 binaries with clean names and "dispatch" launched
fine; the Smart App Control first-launch hypothesis is
refuted - SAC registry state off / never enabled, no SAC
operations log, no block events - AppLocker / WDAC / SRP are
absent or empty, no MOTW/ADS, no elevation manifest in any
fixture EXE, no third-party AV/EDR). Windows Defender
behavior monitoring is the active enforcer on this VM
(registered AV, PUA protection + realtime + NIS on); a
Defender exclusion for the fixture process + the run paths was
added and read back as registered during the clearance, and
the elevated source-runtime run is the recorded evidence. The
engine semantics are architecture-neutral; both architecture
runs now stand as passing source-runtime evidence, and the
frozen re-run of both architectures happens at the next
release cut (below).

+24 tests (`tests/test_native_codepatch_probe.py` 18 - plan / pin
binding, PE admission, metadata / status contracts, bounded JSON
receive, owned-child cleanup authority, failed-report guarantees;
`tests/test_native_codepatch_launcher.py` 6 - the house admission
pair, orphan / mixed-gate refusal, frozen embedded-plan refusal),
full main suite 5,227 OK / 36 expected skips (repo `main` @
`a4e805d`, the code-patch lane uncommitted at measurement time);
catalog unchanged at the `blocked-catalog-luacall-binding` baseline
(117,809 total / 117,616 supported / 12,974 headings / 104,467
actionable / 193 blocked - the lane touches no table-parsing path:
new probe module, launcher flags, tests, fixture and the release
allowlist fix in `tools/native_build.py` - the two codepatch CTs +
the `tests/windows/codepatch_fixture/` directory). This closes the
code-patch-fixture portion of the Windows runtime evidence only:
the frozen re-run (the generated trainers, `frozen_runtime: true`)
of both architectures happens at the next release cut, following the
eight-lane precedent; real-game, clean-machine and Deck / Proton /
touch acceptance remain open, so `runtime_unverified` stays set per
`documentation/native-verification.md` section 5 and the roadmap
RT-6 acceptance. Full record in
`tests/windows/codepatch_fixture/README.md` ("Verified owned
code-patch gate (2026-11-16 + 2026-11-20, source runtime,
x64 + x86)").

### Full documentation refresh to the 0.52.5 state (2026-12-08, no release cut)

Documentation-only refresh after the 0.52.5 release cut (2026-11-27);
no code, test or release-content change, no new build. Purpose: bring
every "current state" claim in the repository documentation in line
with the 0.52.5 state and record the analysis of the open tasks (a
repo-wide stale-reference sweep ran as a parallel lane). Refreshed
files: README.md (current-status header 0.52.1 -> 0.52.5 +
verification status suite 5,232 -> 5,271), AGENTS.md (the "Latest
verified build" paragraph 0.52.4 -> 0.52.5 with the full hash chain,
0.52.4 moved into the superseded chain), STATUS.md (header date +
achievement table: the independently-built-product row now cites the
0.52.5 build `native-20261127T153032Z-826c36d0` at 5,271 OK / 36,
the Master Trainer row's "still needed" dropped the stale "0.25
build is pending cut" claim, the original-reference-tables row cites
the `blocked-catalog-0523-great-circle` baseline, the
final-platforms row records the 0.52.x Great Circle field cycles as
user-machine evidence, "what happens next" item 5 names the most
immediate open task), plans/TRACKING.md (the Current decision
paragraph - the 2026-10-20 catalog sentence replaced by the current
baseline - + the refresh bullet), plans/reference-table-100-roadmap.md
(status line 2026-11-23 -> 2026-12-08 + the catalog snapshot sentence,
the 2,698-blocked 2026-10-20 figures moved to the historical note),
and this ledger (section 4 "Prioritized open work" rewritten to the
current priorities - the RT-4/RT-5 completion summaries moved out of
the open-work list, their full records stay in the ledger sections +
the TRACKING First-packages table). VERSION / CHANGELOG unchanged (a
cut would be 0.52.6).

**Second pass (same day, after the repo-wide sweep).** The
parallel stale-reference sweep found the remaining currency
claims; all are fixed in the same change: this ledger's status
header (the 0.35-era "Status:" paragraph replaced by the
current 0.52.5 header, the old chain kept below as a dated
historical snapshot), the Confirmed-state chain (extended
through 0.52.5 + the 2026-11-29 observation + the refresh),
the Confirmed-state table rows (Version 0.52.5, Test suite
5,271/36, Latest verified build 0.52.5 with the full hash
chain, the 0.52.4 entry moved to the superseded chain), and
the 0.52.5 release-record closing sentence (reworded: field
CONFIRMATION of the shipped scan-abort fix awaits the field
data - the fix itself shipped in 0.52.5). Also fixed: the
leftover STATUS.md 0.52.1-era chain marker (reframed as a
historical snapshot) + the 0.25-era "latest verified release"
phrase (past tense), the TRACKING.md 0.31-era chain bullet
(reframed), and the status stamps of documentation/usage.md,
build.md (status + example ZIPs + VERSION content +
in-build baseline), native-runtime.md (status + the
release-line/suite paragraph), native-verification.md
(status + Release-version + Full-native-suite rows),
documentation/README.md, derivation.md,
ce-feature-parity-assessment.md,
native-semantic-denominator.md, native-ap11-campaign.md,
native-new-table-candidates.md,
runtime-parity-assessment.md, tests/deck/compatibility-matrix.md,
master_trainer/UI.md ("up to 0.52.5") and plans/README.md.

**Open-task analysis (2026-12-08).** The implementation work sits at
a release boundary: 0.52.5 shipped the Great Circle scan-abort fix +
the widened 0.33 baseline proof; the catalog stands at 117,616
supported / 193 blocked-by-design of 117,809 (baseline
`blocked-catalog-0523-great-circle`, zero delta since 0.52); the
feature matrix is 42/42 (7,475/7,475 over
`w4b4-case30-20261020081722Z`); every owned Windows function gate is
verified in the source + frozen runtimes; the MT roadmap (MT-1..MT-34)
is complete. Every remaining open item is field- or user-gated, in
priority order: (1) the Great Circle crash confirmation - the WER
dumps for the 2026-11-24 crash sessions + the 0.31-vs-0.52.5 A/B run
+ the cross-table Resonance check (the 0.52.5 debug log now emits
`rearm-scan-start` / `scan_transient_abort` / `bytes_scanned` per
rearm attempt); (2) the trusted-CA code-signing certificate for the
durable Smart App Control fix (the mechanism is proven end-to-end
with a self-signed test certificate, 2026-11-21; the signed release
cut activates with the user-supplied PFX); (3) the RT-6 pinned-game
observations for the remaining tables + the AP-11 campaign (0/6,143,
a separate end goal); (4) the Windows clean-machine +
Steam Deck/Proton/touch acceptance (`runtime_unverified` stays set
until both pass); (5) the optional class-d user-symbol imports (the
17 rows become supported through the documented
`<UserdefinedSymbols>` path, the progressive remedy names the next
missing part each time). No code work is pending on this machine.

**New field observation recorded (2026-11-29).** The Great Circle
debug log (`Indiana Jones and the Great Cirle (0.52.2).ct2debug.log`,
Hauswolke) carries one new session after the two 2026-11-24 crash
sessions: 2026-11-29T00:42:25Z, the 0.52.2 trainer (pid 24180,
frozen, trainer_id `f864ba1afac1b8fa`), the same table (sha256
`4e0dc0b54a5d96526d680042fe323bcfc4421327559c201f0b688279fff18c2b`)
and the same 11 saved wishes (identifiers 1, 6, 7, 12, 13, 16, 19,
20, 21, 24, 31); the game was NOT running (`attach-attempt-failed`:
"Expected one exact TheGreatCircle.exe process; found 0"), clean
`engine-close` after ~18 s (`clean: true`, `still_applied: []`). No
crash data. Two positive confirmations from this session: the saved
wishes survived the 2026-11-24 crash sessions intact (state
persistence across a trainer crash), and the trainer degrades cleanly
when the game is absent (the named attach refusal, no crash). The
WER dumps for the two 2026-11-24 crash sessions (00:23:53 on 0.52.1,
11:33:37 on 0.52.2) are still absent from Resilio as of 2026-12-08.

### 0.52.5 release build record (2026-11-27, run
`native-20261127T153032Z-826c36d0`, cut from `main` @ `1595bae`)

0.52.5 is the Great Circle crash case trainer-side
regression fix + widened 0.33 baseline proof release
(patch - see the Great Circle crash case ledger
section "0.52.5: scan-path abort-on-first-transient +
widened 0.33 baseline proof (2026-11-27)" below for the
full evidence chain and the field test protocol): the
widened deterministic replay at 0.33 (`main` @
`6e71739`) is byte-identical vs 0.41 and vs current
main (22 scans / 34 writes / 6 allocations, identical
patterns / counts / addresses / order, clean close;
normalized deep diff TOTAL DIFFERENCES: 0 in both
comparisons; plan canonical sha 0.33 == 0.41
`33fba361396b8ad11e0c97d188be61b0426e140c4b73c159db6c2ba52bcc416f`,
the only plan delta vs main the 15 empty
`unowned_cleanup_dropped: []` fields added by the 0.42
cleanup-parity change, main
`bbf91f7cf9810d3367a1e1ff846ead49e2c3327559d8365130002c42f4e6df45`)
- isolating the 0.39 bounded transient-read retry as
the ONLY new target-touching behavior in the
0.33->0.52.3 window, which until now also applied to
the bounded rearm module scans (the 122 MB GC module,
read in ~1 MiB chunks). The release ships (a) the fix
in `memory.py` - keyword-only `retry_transient` on
`read()` / `_read_exact()` (default `True`, one-shot
reads keep the 0.39 bounded retry) and
`scan_module` / `scan_matches` reading every chunk
with `retry_transient=False`: a transient
ReadProcessMemory failure (299/119/1116/24) aborts
the scan on the first attempt (no extra kernel reads,
no backoff sleep under the memory lock) and records
the abort context in `last_scan_diagnostics`; a
completed scan records `bytes_scanned` and replaces
the stale abort context; (b) the widened scan
forensics in `engine.py` (`rearm-scan-start`
bracketing every rearm attempt, `scan_transient_abort`
/ `bytes_scanned` on the rearm-attempt end event
identity-gated, the named `scan-transient-abort`
event on the byte-patch `_operations` +
program-preflight scan paths; no-op with the plan's
`debug_log` off, on in field builds) and (c) the
widened 0.33 replay proof (git-tracked at
`documentation/evidence/gc-0525-baseline-033/`,
deliberately outside the release allowlist). The
build was cut offline with `scripts/Build-Native.ps1`:
in-build suite 5,271 OK / 36 expected skips, 0
failures - fully green at the canonical build path,
`ce_inputs: []`, `runtime_unverified` deliberately
kept per gate. Source ZIP
`CT2Trainer-0.52.5-source.zip` sha256
`3389b89b880642fc7f972cce03337f15361e24dd07fc9aff2f95d90eef2b7cec`
(14,829,450 bytes) - carries the scan-abort fix, the
widened scan forensics, the +16 tests and the
widened 0.33 baseline proof - and portable ZIP
`CT2Trainer-0.52.5-windows-portable.zip` sha256
`644883c867554633f037d3a4bec35bf3a760d31c266262eefb7490751ad8d1f5`
(49,960,185 bytes; the frozen `CT2Trainer-Master.exe`
(sha256
`204e3a8f86a6b2f0951a3f17160de6c5f5afd61d2fc1ffafaba8550582d8349e`,
17,077,588 bytes) ships next to the converter). The
build ran unsigned by default (`code_signing` report:
signed false / not-configured - no certificate on
this machine, the signed path activates with a
user-supplied trusted-CA PFX); catalog unchanged at
the `blocked-catalog-luacall-binding` /
`blocked-catalog-0523-great-circle` baseline
(117,809 total / 117,616 supported / 12,974 headings
/ 104,467 actionable / 193 blocked - the
scan-abort change touches no table-parsing path, the
0.52.4 precedent). Field confirmation of the shipped
scan-abort fix awaits the field data requested in the
field test protocol (WER dumps + the 0.31-vs-0.52.5 A/B run).

### 0.52.4 release build record (2026-11-26, run
`native-20261126T125152Z-c8a75b03`, cut from `main` @ `7585cc8`)

0.52.4 is the Great Circle crash re-analysis + forensics
release (patch; the user-overruled 0.52.3 "game-side"
attribution re-analyzed at byte level - see the Great Circle
crash case ledger section above for the full evidence chain
and the field test protocol): the 0.41 -> 0.52.3 window is
byte-identical in activation AND steady-state tick-path
target traffic (the replay deep-diff reports TOTAL
DIFFERENCES: 0 across 15 categories; the steady-state tick
path - `poll` / `_check_patches` / `read_value` /
`_run_rearm`, the actual 48-68 s read-only-idle crash window
- differs only in the 0.43 read-side transient-read-skip +
the streak reset on attach; the `ui.py` tick loop is
unchanged in cadence or target traffic and the GC plan
declares no per-record hotkeys, so the 0.45 MT-34 hotkey
path is inert for this table); no statically provable
trainer-side crash mechanism in the window. The release
ships (a) the byte-level replay proof (git-tracked at
`documentation/evidence/gc-0524-replay/`, deliberately
outside the release allowlist), (b) the crash-forensics
debug logging in `engine.py` (the `entry-applied` event in
`_install_program` - entry id, patch addresses / before /
after bytes, allocation addresses / sizes / content sha256 +
bounded content hex, module base / size, gated on the plan
`debug_log` flag which was ON in the field builds; `_run_rearm`
duration_ms + the game-module scan range on every
`rearm-attempt`) and (c) the documented field test protocol
(WER dump harvest, the 0.41 A/B control run, entry
bisection on 0.52.4, the cross-table Resonance check). The
build was cut offline with `scripts/Build-Native.ps1`:
in-build suite 5,255 OK / 36 expected skips, 0 failures -
fully green at the canonical build path, `ce_inputs: []`,
`runtime_unverified` deliberately kept per gate. Source ZIP
`CT2Trainer-0.52.4-source.zip` sha256
`6438cf8138af3fde79bc9123bf4a6a1031cbcde8d621a3c387506b45690960d4`
(14,819,531 bytes) - carries the forensics instrumentation +
the +5 tests - and portable ZIP
`CT2Trainer-0.52.4-windows-portable.zip` sha256
`d083ba7ec55f8c124ab91a947dbc1dfb1e2c5a643f7a417dce9f2d5d76771420`
(49,952,762 bytes; the frozen `CT2Trainer-Master.exe`
(sha256 `5181c50512465b7fe5dbf6ff039addab40dd8791678d2ce19d4c70c2f370e0ba`,
17,076,611 bytes) ships next to the converter). The build ran
unsigned by default (`code_signing` report: signed false /
not-configured - no certificate on this machine, the signed
path activates with a user-supplied trusted-CA PFX); catalog
unchanged at the `blocked-catalog-luacall-binding` /
`blocked-catalog-0523-great-circle` baseline (117,809 total /
117,616 supported / 12,974 headings / 104,467 actionable /
193 blocked - the forensics touch no table-parsing path, the
0.45 precedent). The actual crash fix awaits the field data
requested in the Great Circle crash case section.

### 0.52.3 release build record (2026-11-26, run
`native-20261126T030208Z-a082e323`, cut from `main` @ `421d7c7`)

0.52.3 is the release that ships the Great Circle field fix
(two proven trainer-side defects from the 2026-11-24 field
sessions on the user's "Indiana Jones and the Great Circle"
table, `TheGreatCircle_Plus21_extracted.ct`, which worked up to
0.41 - see the Great Circle field fix ledger section below for
the full field report, root causes and evidence chain): D1 the
direction-aware prefix-cut close validation (the keyword-only
`expect_live_original` flag on `validate_entry_prefix_cut`, the
receipt-driven direction in
`debug_coordinator._check_overwrite_windows`) and D2 the bounded
startup
re-assessment (`_StateStore._assess_recovery_with_retry` wired
into all three stale probes). The build was cut offline with
`scripts/Build-Native.ps1`: in-build suite 5,250 OK / 36
expected skips, 0 failures - fully green at the canonical
build path, `ce_inputs: []`, `runtime_unverified` deliberately
kept per gate. Source ZIP `CT2Trainer-0.52.3-source.zip` sha256
`d9643b3c847b6b109ddb2f924df9200e80594082775be5b3092fa2351815a7c5`
(14,814,477 bytes) - carries the D1 + D2 fixes and the +7
tests - and portable ZIP
`CT2Trainer-0.52.3-windows-portable.zip` sha256
`0ea6e59e38e62bbab4da87c348a957b41867c453809623f335bb98f6eb3e50d8`
(49,951,182 bytes; the frozen `CT2Trainer-Master.exe` sha256
`74e1548a9d1ddb4581419fa423eade1a46680bc96e7da53cb6e3a82bebf6c49b`,
17,076,637 bytes, ships next to the converter; both ZIPs
verified to carry the exact artifacts; the converter EXE sha256
`60e056b1ef70b9ab4859ff98cd38fdb9d07163675be77ca2fecf331fdd62f490`,
33,379,040 bytes; the unsigned template stub sha256
`db9f26a6f9c72edd2e7200f7fd2b15a6ce8e457dd7bfa1b773400d60d914d810`,
16,941,568 bytes). The build ran unsigned by default (no
code-signing certificate on this machine; `build.json`
`code_signing`: converter / master signed false, reason
not-configured; template not signed by design) - the signed
path activates with a user-supplied trusted-CA PFX (the
durable Smart App Control fix; self-signed does not clear
SAC). Catalog state at release: remeasure
`blocked-catalog-0523-great-circle` (2026-11-26) zero delta vs
the `blocked-catalog-luacall-binding` baseline - 117,809 total
/ 117,616 supported / 12,974 headings / 104,467 actionable /
193 blocked, all 151 tables byte-identical, zero newly
blocked, zero unblocked, zero reason changes (no table-parsing
path touched). Field verification on the Hauswolke machine is
pending: the Great Circle table must now close cleanly (D1
fixes the deterministic 0.52.1 close refusal) and the
transient startup refusal must not recur (D2); the game-side
crash attribution (byte-identical compiled plans vs the 0.41
compiler, the trainer read-only after the initial 9/11 wish
restore in both crash windows, the post-`target-exited` close
reporting `still_applied: []`) needs the installed game
version check and, as a control, a run of the original FLiNG
trainer against the same build. Superseded 0.52.2 (build
`native-20261124T033652Z-1da5b40e`).

### 0.52.2 release build record (2026-11-24, run
`native-20261124T033652Z-1da5b40e`, cut from `main` @ `cbbd386`)

0.52.2 is the release that ships the RT-7 in-build suite
determinism content (the per-test leaked Tk interpreter
elimination - `TrainerWindow.release_search_trace()` in
`close()` + explicit root masters at all four `TrainerWindow`
variable sites in `ui.py`, the `_back_to_master` trace release
in `master_trainer/master_ui.py`, the extended
`tests/native_tk_teardown.py` backstop with the fail-closed
named refusal `tk-teardown-refusal:
tk-interpreter-release-failed`, the tray test mock-retention
fixes, +3 env-strip tests in
`tests/test_native_code_signing.py`; full-suite per-test leak
scan START-ROOTS 0 / FINAL-ROOTS 0, zero LEAK-DELTA, versus
the 54 attributed live roots of the 2026-11-23 v3 baseline;
see the RT-7 ledger section below) together with the
six-family fixture rebuild + re-pin for the frozen gate
re-runs at this cut (the pinned fixture builds from
2026-11-15/16 had been cleaned: all six families rebuilt from
the unchanged sources with the committed MSVC recipes into
evidence runs
`build\runs\native-{string,debughook,hook,global,scan,codepatch}-fixture-20261124T031403Z-76b8c44b`
(driver `build\tmp-fixture-rebuild-0.52.2.ps1`, REBUILD-EXIT
0); the probe `TARGET_SHA256` pins moved hash-only - string
x64
`612b8a7175487d50694ddf7bf2558fbb7cdac3ee154e9094045bdc987fec8106`
/ x86
`49f01f5a47fe2f3fb1de927325010897c817bdb1c426d09716c48fab01fec30d`,
x86 debug-hook
`e17e2296c01274bb48c44a41b40f35fba70b4b6bd68c20a138ed320aa888ff5c`,
hook x64
`0f32e7d18670cb3eb3c95723f13e7d11c1742205c5988f8166784865ab9831a6`,
global x64
`757c00f7d0939eaba9233df94eb236a88cae01b60760d37e0eafc1b6907179d1`
/ x86
`8d72d490c7967b4dbac811bf25e8f0b6c9d4060bb30fd3566e1d7403f6f41040`,
scan x64
`67b2e56acee6a9d55948d640700be670ae319c90a0fe97629bfa2880697bfb9d`
/ x86
`a9f25c099334459022f22f0caa361713b1797e058882e053cd34398d345b3f15`,
codepatch x64
`c00029cb983b7786477fb75804d277c04ce56a734d52647d08c5298f640eeb16`
/ x86
`f9027042f57f1b13e7ee4924011932c66028c31ef477a9749d1c64fa65d9428e`;
the pinned CTs, fixture sources and the canonical plan
fingerprints are unchanged, so no compiler drift; 10 of the 11
gates re-verified in the source runtime against the rebuilt
targets under `build\windows-fixture\srccheck-20261124\` - the
codepatch x86 source run stopped at the documented
elevated-parent launch-block (Win32 740), a launch refusal,
not a pin failure). The build was cut offline with
`scripts/Build-Native.ps1` (the first 2026-11-24 attempt
`native-20261124T023554Z-4511373b` failed the version-sync
check before the `__version__` bump landed; the pre-re-pin
cut `native-20261124T024745Z-68f463d1` is superseded by this
re-cut): in-build suite 5,235 OK / 36 expected skips, 0
failures - fully green at the canonical build path,
`ce_inputs: []`, `runtime_unverified` deliberately kept per
gate. Source ZIP `CT2Trainer-0.52.2-source.zip` sha256
`e372b142f40a026826212ce7f40e30ef5906a0e590dc116e4680db86b167757a`
(14,809,824 bytes) - carries the RT-7 determinism content and
the six probe re-pins - and portable ZIP
`CT2Trainer-0.52.2-windows-portable.zip` sha256
`219db7e96b84958158ce1a26dd817393b3f887897969e381b2cdefbfea369727`
(49,942,786 bytes; the frozen `CT2Trainer-Master.exe` sha256
`74550f1f621a84518f906cffd7dd17c3c27581a6687f6a07b48984dc260fabcd`,
17,072,404 bytes, ships next to the converter; both ZIPs
verified to carry the exact artifacts). The build ran
unsigned by default (no code-signing certificate on this
machine; `build.json` `code_signing`: converter / master
signed false, reason not-configured; template not signed by
design) - the signed path activates with a user-supplied
trusted-CA PFX. Catalog state at release: unchanged at the
`blocked-catalog-luacall-binding` baseline 117,809 total /
117,616 supported / 12,974 headings / 104,467 actionable /
193 blocked (no table-parsing path touched). The frozen
re-runs of all eleven owned gates ran at this cut - the
eleven frozen trainers regenerated with the 0.52.2 template
stub (sha256
`20c17ee135c9bfb388612ade31e1cad5ee032768044f29d4099344017c34ce25`),
every report status `passed` with `frozen_runtime: true`
under `build\windows-fixture\frozen-check-20261124T040411Z\`:
string x64 trainer sha256
`7bc9b637b330d71ddd866490d5d2324b421d86b2fb208cbfa13f8ac9a15f47df`
(plan sha256
`c0299324e87d1c47cc4fc3f39b9e1a9e90523bd85b0713f1ce6451548923c0f2`,
14/14), string x86 trainer sha256
`631a81deb14394cc669906fe478a5c8283b7315ac686e102fd8e21871dbd541e`
(plan sha256
`c8af1df0086741635f8d252f5d0269729fe58574a0c91d3b7aa30feb571c5643`,
14/14), x86 debug-hook trainer sha256
`4acf53af9a24b72a7d6686a7dc7add2f75475db0af25a8c135188178df5ea927`
(canonical plan sha256
`81bbc942c9b626af46c924a514f0af91e9da7ab914aba0cf91e18a25f3de7f0d`
- plan identity identical to the source runtime - 6/6),
hook trainer sha256
`39425a0fcd2af08229729258956fa7f8b5d8c7f8193fe589fe6987a262fe5c31`
(canonical plan sha256
`63b98c5ac105e5969d396bd2b0f629316189802e97515a9751df708db177bfcd`
- plan identity identical - 7/7), Lua-record trainer
sha256
`ba487ef5c0441ab3ad49c44b851c84e37cbeefc36f0eb673b26fd6aea9459ff1`
(canonical plan sha256
`620f96597653151e1a69d235bc9a8ad15505c9e4012146f94c2986d08570433e`
- plan identity identical - 4/4), global x64 trainer
sha256
`b8ebc7e868be9482fe1d15c6f473ec5dd1dd91e00ceb4ccdd2e93a338c3a6ac3`
(plan sha256
`bd89b62363e1800424a66efdf5f31b9459d5cc0ee7e9730a081d9773e8601865`,
14/14), global x86 trainer sha256
`11e171e9be4a2b224839eadad0c05c5eba86093c92787755fd0a93e12193c9c6`
(plan sha256
`2f443b73f0ab4e9b7a827f433a20fd4d248ec0f67f541b92553735e9f1af191e`,
14/14), scan x64 trainer sha256
`8f7cabdbe773f05e90a536af8ba508c843eb05e76667c3597e3b16e3f8e10694`
(plan sha256
`20341aaaf462d720f7596856c64b22f23d82e2e0af98a6dc7fae6e7a7bd66b81`,
8/8), scan x86 trainer sha256
`b32146ffeec23c0a121f79a06a59698e1673d23511afdc12d2d1810b0685f790`
(plan sha256
`eb7366efbb471432deccc16e18bb9d7942964eef4fe09e6069f99056292fbafe`,
8/8; the first attempt failed against a transient orphan
`NativeScanFixture.exe` - "Expected exactly one ... found
2" - the retry on a clean process table passed),
codepatch x64 trainer sha256
`b3bbb3eb68d8cb965c317ca9a14c884741bc6171dfe70dcf74045cf14e96241b`
(canonical plan sha256
`6b0ce466529127e1497cc1e47e7ca4d3bbaba198564c1bbb701b4c57155cffa3`
- plan identity identical to the source runtime - 14/14) and
codepatch x86 trainer sha256
`d7898c4b73d59d036795d1b729b555f583fd19725d9613aaac93bd9e47b499ad`
(canonical plan sha256
`c67846921cafeedb36387e465efa88fdaa95e80c7526bc485df817b8d6a28061`
- plan identity identical to the 2026-11-20 source-runtime
run - 14/14; the first frozen x86 code-patch run of the
roadmap, run from an elevated parent per the documented VM
launch-block heuristic with the user-approved UAC consent -
the probe requires the pinned target file name
`NativeCodePatchFixture.exe`, so no clean-name workaround
applies). Feature matrix unchanged (42/42, 7,475/7,475 over
`w4b4-case30-20261020081722Z`); real-game, clean-machine and
Deck / Proton / touch acceptance remain open,
`runtime_unverified` stays set per the RT-6 acceptance.

### 0.52.1 release build record (2026-11-15, run
`native-20261115T181026Z-00f5dfe8`, cut from `main` @ `dc138e0`)

0.52.1 is the release that ships the global-gate
frozen-trainer launcher pair + the string-fixture re-pin +
the release allowlist fix (the
`--global-fixture-target`/`--global-fixture-report` pair in
`launcher.py` in the house pattern - pairs entry, the
report-without-target orphan check, the single-mode
dispatch after the lua dispatch; the global gate has no
string-style plan-load failure reservation, so an orphan
flag or a mixed gate is refused before the plan is read
(exit 2) and a frozen embedded-plan failure is exit 2
without reserving a report, the report itself reserved by
`global_probe.run_probe`; the 6-test
`tests/test_native_global_launcher.py`; the global gate CTs
+ `tests/windows/global_fixture` join the source ZIP
allowlist; the string re-pin - see the String evidence
section above; content commit `dc138e0`). The build was
cut offline with `scripts/Build-Native.ps1`: in-build
suite 5,203 OK / 36 expected skips, 0 failures - fully
green at the canonical build path (identical to the main
suite on the 0.52.1 content set), `ce_inputs: []`,
`runtime_unverified` deliberately kept per gate. Source
ZIP `CT2Trainer-0.52.1-source.zip` sha256
`c65883bf5a5161a0e4846ba4ed9a5c1725678ec363b94728f4d1dbbe603723a6`
(14,763,924 bytes) - carries the global-gate launcher
pair, the release allowlist fix and the string-fixture
re-pin - and portable ZIP
`CT2Trainer-0.52.1-windows-portable.zip` sha256
`35b43cc56da28fc29b7663ee3efb61a953f4b085496176b21016365a1f26056e`
(49,918,368 bytes; the frozen `CT2Trainer-Master.exe`
sha256 `bd0388cbe45b350ee11117b99e55262ade6906e81e72e28c286fa1e3ddfe8316`,
17,074,203 bytes, ships next to the converter). The build
ran unsigned by default (no code-signing certificate on
this machine; `build.json` `code_signing`: converter /
master signed false, reason not-configured; template not
signed by design) - the signed path activates with a
user-supplied trusted-CA PFX. Catalog state at release:
`blocked-catalog-luacall-binding` 117,809 total / 117,616
supported / 12,974 headings / 104,467 actionable / 193
blocked (zero delta vs the 0.52 baseline - this cycle
touches no table-parsing path). The frozen re-runs of the
string (x64 + x86), x86 debug-hook, hook + Lua-record and
global (x64 + x86) gates re-ran at this cut - the seven
frozen trainers regenerated with the 0.52.1 template stub
(sha256
`df004f1afeea2d73fffe1747bb24e8139318311ac59893ea65759a9bf365e040`),
every report status `passed` with `frozen_runtime: true`:
string x64 trainer sha256
`7943372c45f2521b93f65ecbe952ef387efa3612e4907b51fa899291e4120bcc`
(plan sha256
`c0299324e87d1c47cc4fc3f39b9e1a9e90523bd85b0713f1ce6451548923c0f2`,
14/14 checks), string x86 trainer sha256
`e225c9adc45997a820ef0871341a087d1a0c5b885c645c4954e6a7f7e5d238b5`
(plan sha256
`c8af1df0086741635f8d252f5d0269729fe58574a0c91d3b7aa30feb571c5643`,
14/14), x86 debug-hook trainer sha256
`425e81bf49743a09c91df76f5283dda60c89cb844d59a918c0abaf4231bb1813`
(canonical plan sha256
`81bbc942c9b626af46c924a514f0af91e9da7ab914aba0cf91e18a25f3de7f0d`
- plan identity identical to the source runtime - 6/6),
hook trainer sha256
`272f3c755970baf1259e75f98e6ee16c5a16eb6e613b4f4d6692fc16cf96e944`
(canonical plan sha256
`63b98c5ac105e5969d396bd2b0f629316189802e97515a9751df708db177bfcd`
- plan identity identical - 7/7), Lua-record trainer
sha256
`65d2ce70da27281e94b6a9ccbfc2668be2f499922e44437d3351ca8020653c70`
(canonical plan sha256
`620f96597653151e1a69d235bc9a8ad15505c9e4012146f94c2986d08570433e`
- plan identity identical - 4/4), global x64 trainer
sha256
`a96d407911a4223a5d93fc4f706e6c0820ac15674f343bda71d019736e31030e`
(plan sha256
`bd89b62363e1800424a66efdf5f31b9459d5cc0ee7e9730a081d9773e8601865`,
14/14), global x86 trainer sha256
`eef0cea97a3f2666df340a6e80981a2b6a8492c37092007df2c504c5fe09e683`
(plan sha256
`2f443b73f0ab4e9b7a827f433a20fd4d248ec0f67f541b92553735e9f1af191e`,
14/14); trainers + reports under
`build\windows-fixture\frozen-check-20261115T183206Z\`
(git-ignored); see the "Verified frozen ..." records in
the string / x86 debug-hook / hook / global fixture
READMEs.

### Code-signing pipeline field verification + two production re-proof fixes (2026-11-21, post-0.52.1, no release cut)

Field observation (2026-11-21, user machine: Windows 11 ROG
Ally): the 0.52.1 generated trainer is refused by Smart App
Control before any code executes - the unsigned-binary-by-hash
refusal documented in the 0.47 field record (no per-app allow,
the Win11 off switch is one-way). The user-requested UAC
elevation cannot clear this block: the refusal happens before
process start (an elevated unsigned binary is refused the same
way), and the trainer needs no admin rights for a
same-user-session game attach. The durable remedy stays the
0.47 code-signing path with a trusted public CA certificate
(OV or EV); the self-signed test certificate used here is a
mechanism proof only (the 0.47 record: a self-signed
certificate does NOT clear Smart App Control).

Mechanical end-to-end verification of the 0.47 signing pipeline
on this machine (SDK signtool 10.0.26100.0 x64 - discovered by
the production `find_signtool` under the documented bin root,
not on PATH; self-signed test PFX 2,638 B, CN=CT2Trainer Sign
Test, RSA 2048, sha256
`7980b5126f6031a8d042406353b1e5b2286b6b4c220f1074f55206d2be3988d3`;
RFC3161 timestamp via the documented default
`http://timestamp.digicert.com`):

- the production environment seam
  `code_signing.sign_if_configured` (the documented
  `CT2TRAINER_SIGN_PFX` / `CT2TRAINER_SIGN_PFX_PASSWORD`
  contract) signed both 0.52.1 artifacts through the documented
  signtool argv (`sign /v /f <pfx> /p <pwd> /fd SHA256 /tr
  <url> /td SHA256`): the frozen master (17,074,203 B, sha256
  `bd0388cbe45b350ee11117b99e55262ade6906e81e72e28c286fa1e3ddfe8316`)
  -> 17,081,584 B signed (sha256
  `bd122cb2a2bed2ed01f3fbc770347e6da6d8c94c13db107424ba7aa418f695a1`),
  and the frozen string-x64 trainer (16,923,275 B, sha256
  `7943372c45f2521b93f65ecbe952ef387efa3612e4907b51fa899291e4120bcc`)
  -> 16,930,656 B signed (sha256
  `46414630a7234149ccd3e69336c8816dd439fb733e6640c1d4f536d190bafb38`);
  signtool rc 0, "Number of warnings: 0, Number of errors: 0";
- the pure `certificate_table` re-proof passed on both signed
  artifacts (the production seam re-proves the table itself
  after a reported signtool success): WIN_CERTIFICATE revision
  0x0200, certificate type 0x0002 (PKCS#7 signed data - the
  Authenticode type), declared length equal to the security
  directory size; the certificate table is appended after the
  PyInstaller overlay (5 bytes of null padding), the security
  directory RVA carrying the table's file offset (master:
  0x1048820, string trainer: 0x1023A90);
- the PyInstaller CArchive cookie is unchanged by the signature
  (master 0x10487C3, string trainer 0x1022355) and the embedded
  plan survives behind the appended certificate table:
  `bundle.read_embedded_plan` (the 0.47 bounded backwards
  `CT2NATV1` footer scan) returns the identical canonical plan
  sha256
  `c0299324e87d1c47cc4fc3f39b9e1a9e90523bd85b0713f1ce6451548923c0f2`
  as before signing;
- Windows verifies the signature: `Get-AuthenticodeSignature`
  on the signed master finds the certificate table, processes
  the chain and fails only at the trust step (self-signed root -
  expected for a test certificate; a trusted-CA certificate
  passes that step, which is the durable SAC fix);
- the signed master still boots (10 s smoke: PyInstaller onefile
  extraction + Python + Tk running, no early exit) - the
  appended certificate table does not disturb the onefile
  overlay.

Two production defects in the 0.47 pipeline were found by the
verification and fixed (both fail-closed, both with regression
tests in `tests/test_native_code_signing.py`):

1. `sign_executable` signtool-argv merge: the resolved signtool
   path was merged as `{"signtool_path": signtool, **config}` -
   in a dict literal the later `**config` wins, so the
   discovery config's own `signtool_path: None` overrode the
   discovered path and the documented PFX-only contract raised
   a raw `TypeError` instead of honoring the named-refusal
   contract. Fixed to `sign_command({**config, "signtool_path":
   signtool}, path)`; regression test
   `test_discovered_signtool_path_reaches_the_argv`.
2. `certificate_table` re-proof refused every real Authenticode
   signature on two checks: (a) it required `wCertificateType`
   0x0001 (X.509), but signtool Authenticode signatures carry
   0x0002 (PKCS#7 signed data - the Authenticode type); (b) it
   required the security directory RVA to map into a PE
   section, but signtool's layout for PEs with a file overlay
   (every frozen trainer is a PyInstaller onefile executable)
   appends the certificate table after the overlay and sets the
   security directory RVA to the table's file offset - no
   section covers that RVA, yet Windows verifies the signature
   there (proven above with `Get-AuthenticodeSignature`). The
   walk now accepts type 0x0001 (X.509) or 0x0002 (PKCS#7
   signed data) and, when no section covers the security
   directory RVA, applies the same well-formed proof (revision
   0x0200, declared length equal to the directory size,
   bounds) to the file offset - a malformed or truncated table
   at that offset is still the named
   `sign-verification-failed` refusal. Regression tests:
   `test_authenticode_pkcs7_certificate_is_proved`,
   `test_overlay_certificate_appended_after_sections_is_proved`,
   `test_overlay_fallback_refuses_malformed_certificate`,
   `test_overlay_fallback_refuses_length_mismatch` (the
   pre-existing wrong-type test re-pinned to 0x0003).

Full main suite 5,232 OK / 36 expected skips (5,227 + 5 new
tests; canonical build-env discovery). Catalog unchanged at the
`blocked-catalog-luacall-binding` baseline (117,809 total /
117,616 supported / 12,974 headings / 104,467 actionable / 193
blocked - the lane touches no table-parsing path). No release
cut: VERSION / CHANGELOG unchanged; the signed release cut
activates with a user-supplied trusted-CA PFX through the
documented environment contract (fail-closed: a configured
signing that fails never ships an unsigned binary). The frozen
re-runs of the gates stay scheduled for the next release cut.

### Full documentation / README refresh to the 0.52.1 state (2026-11-23, no release cut)

A documentation-only lane (user request): bringing the full
documentation set, the READMEs and the master-trainer review
documents up to the current 0.52.1 state, with the release line
and the canonical facts corrected throughout. No code behavior
change, no release cut (VERSION / CHANGELOG unchanged; a cut
would be 0.52.2), no catalog movement.

Updated to the 0.52.1 state (build
`native-20261115T181026Z-00f5dfe8` cut from `main` @ `dc138e0`,
2026-11-15; full main suite 5,232 OK / 36 expected skips on
`main` @ `9a16d86`, 2026-11-21; catalog baseline
`blocked-catalog-luacall-binding` - 117,809 total / 117,616
supported / 12,974 headings / 104,467 actionable / 193 blocked;
all 151/151 table paths load, every remaining block covered by a
documented gate or a 0.44-0.51 ratification lane):

- release docs (the `tools/native_build.py` `RELEASE_DOC_FILES`
  allowlist): `README.md`, `documentation/README.md`,
  `documentation/usage.md`, `documentation/build.md` (the §3
  code-signing section was already current - only the status
  line and the version examples were refreshed),
  `documentation/native-verification.md`,
  `documentation/native-runtime.md`,
  `documentation/derivation.md`;
- master-trainer review docs (shipped in the source ZIP):
  `master_trainer/UI.md` (status header advanced to the 0.45
  MT-34 state; the Master UI has not changed in the later
  releases up to 0.52.1), `master_trainer/CONCEPT.md` (status
  block now runs MT-1..MT-34), `master_trainer/ROADMAP.md`
  (package-state table gains the MT-32 / MT-33 / MT-34 rows);
  the in-app `ui_flow_text()` copy in `master_ui.py` is kept
  parallel with `UI.md` (the MT-19 pin test
  `tests/test_native_master_ui_mt19.py` stays green);
- local docs: `documentation/native-semantic-denominator.md`,
  `documentation/ce-feature-parity-assessment.md`,
  `documentation/native-ap11-campaign.md`,
  `documentation/native-new-table-candidates.md`,
  `documentation/runtime-parity-assessment.md`,
  `plans/README.md`, `plans/reference-table-100-roadmap.md`
  (header advanced to the current catalog baseline + the
  user/field-gated remaining work),
  `tests/deck/compatibility-matrix.md` (status line; all gates
  remain OPEN - no Proton / Linux / Steam Deck run has been
  performed);
- anchors: this ledger (the "Confirmed state" header now
  enumerates through 0.52.1 + the two post-0.52.1 lanes; the
  Version / Test-suite rows updated to 0.52.1 / 5,232), the
  `STATUS.md` achievement table + "What happens next", and the
  `plans/TRACKING.md` doc-lane bullet.

Deliberately untouched (historical per-build records or
frozen / out-of-scope): `CHANGELOG.md`, the `AGENTS.md` status
block, `documentation/ce-vs-ct2trainer-analysis.md`,
`documentation/reference-gap-assessment.md`,
`documentation/rt5-api-inventory.md`,
`documentation/trainer-ui-design.md`, `TableReferences/README.md`,
`documentation/subagent-lane-rules.md`.

No catalog, feature-matrix or AP-11 movement (no table-parsing
path touched): the full main suite is 5,232 OK / 36 expected
skips (0 failures) on `main` @ `9a16d86` at the canonical path;
`runtime_unverified` stays set per gate.

### Full signed build - Path A mechanism proof (2026-11-23,
post-0.52.1, no release cut)

The first fully green signed build (the Path A mechanism proof
against the documented SAC field block) was cut with
`scripts/Build-Native.ps1` under the documented environment
contract, run `native-20261123T062756Z-441cbd53` (cut from
`main` @ `e1148df`, 2026-11-23; `CT2TRAINER_SIGN_PFX` /
`CT2TRAINER_SIGN_PFX_PASSWORD` set in the build shell, the
self-signed test PFX from the 2026-11-21 lane). Two
determinism fixes were required before the in-build suite would
pass under a live signing env:

- the `run_tests` env-strip (commit `1c3a5a2`): the build
  shell's `CT2TRAINER_SIGN_*` variables no longer leak into the
  test subprocess env - without the strip, `build_trainer`'s
  env-driven default `sign_if_configured` tried to sign the
  non-PE test stubs (signtool `0x800700C1` badexeformat, 16
  failed tests);
- the MT-30 race guard (commit `e1148df`): the
  `test_a_missing_state_folder_is_a_named_refusal` flake
  (observed in an in-build suite run, 2026-11-23) - the MT-24
  analysis worker started by the waiting-view build persists
  `table-analysis.json` into the state home (mkdir) and could
  create the test's "never-created" state folder before the
  refusal check, turning the named refusal into an open; the
  test now pre-installs the established `_StubAnalysisWorker`
  race guard.

Results (run `native-20261123T062756Z-441cbd53`):

- in-build suite green under the live signing env (5,232 OK /
  36 expected skips, 0 failures, `ce_inputs: []`) - the
  env-strip fix is proven end-to-end;
- `build.json` `code_signing` facts (SDK signtool 10.0.26100.0
  x64, RFC3161 timestamp via
  `http://timestamp.digicert.com`):
  - `converter`: `signed: true` ("Number of warnings: 0,
    Number of errors: 0"); the pure `certificate_table`
    re-proof passed (offset 33,376,032, declared length
    7,376); signed 33,383,408 B, sha256
    `f5adeb15713eb94c415a67b6c832bc381f669c91f8eae8cc93e2355eff757c0f`;
  - `master`: `signed: true`; the cert-table re-proof passed
    (offset 17,073,448, declared length 7,376); signed
    17,080,824 B, sha256
    `4988aacec6eaf72b22be042d450cab09209267cd96157c73709bc4e9d4ab6c59`;
  - `template`: not signed by design (a certificate table
    after its `CT2BASE1` trailer would break the converter's
    template check); 16,940,012 B, sha256
    `d154a2da65e2a998f1c1499ed845004d5b1fb17aac26eecd1be496d2e4f03fdd`;
- end-to-end generated-trainer signing through the production
  `sign=None` -> `sign_if_configured` seam (`build_trainer`
  against the new template + the fixture plan): `signed: true`,
  and the embedded plan roundtrips through the appended
  certificate table byte-identically - canonical plan sha256
  `32f30aadc68a06f223be105faecd63c6a1ddf219664168b3ec730eba0e5e1c5c`
  (4 entries) before and after signing; the signed trainer is
  16,950,856 B, sha256
  `a996a8c6e87595a26d8334219727708eca2366c407fec4bd749f0a653797bbac`;
- release ZIPs (version stays `0.52.1` - no release cut on this
  lane; a cut would be 0.52.2): source ZIP
  `CT2Trainer-0.52.1-source.zip` sha256
  `b0c1dcbc59a6861923a89c6a105fb66001af558a7fd4bad936c97c32b27bbb00`
  (14,802,484 B) and portable ZIP
  `CT2Trainer-0.52.1-windows-portable.zip` sha256
  `c23744471643cac35693934073d6dc53c584d846fd22eb1e32e45104800d041d`
  (49,954,974 B) - both carry the lane content (the env-strip,
  the MT-30 race guard, the doc refresh, and this signed
  build).

This is a mechanism proof only: a self-signed certificate does
NOT clear Smart App Control (the 0.47 record + the 2026-11-21
field record). The durable SAC fix stays a user-supplied
trusted-CA (OV / EV) PFX through the documented environment
contract (fail-closed: a configured signing that fails never
ships an unsigned binary) - the signed release cut activates
once the certificate is in hand. No catalog, feature-matrix or
AP-11 movement (no table-parsing path touched): catalog
unchanged at the `blocked-catalog-luacall-binding` baseline
(117,809 total / 117,616 supported / 12,974 headings /
104,467 actionable / 193 blocked). No release cut: VERSION /
CHANGELOG unchanged.

### RT-7 in-build suite determinism: per-test leaked Tk interpreters eliminated (2026-11-23, lane work, no release cut)

The in-build suite (one process, ~5,200 tests) leaked one live Tk
interpreter per trainer window that was torn down without the
production close path - the v3 per-test leak scan baseline (2026-11-23,
`build\tk-leak-scan3-20261123.log`) attributed 54 live roots across 7
test modules (one-leak-per-TrainerWindow invariant). Every surviving
interpreter is a `Tcl_AsyncDelete: async handler deleted by the wrong
thread` abort risk: the 0.25 `native_tk_teardown.py` backstop covers
test-side reference cycles, but not the C-command-table retention
below. Proven mechanism (diagnostics v21-v32, 2026-11-23, against the
exact leaking tests):

- **The C command table outlives `destroy()`.** Every
  Python-registered Tcl command entry holds a strong app reference in
  C memory: `Variable._register` creates a `createcommand` entry whose
  CallWrapper captures the root, and the entry is only removed by
  `deletecommand` (i.e. `Variable.__del__`). The trainer's
  search-field `StringVar` trace is recorded only in the variable's own
  `_tclCommands` list - `Misc.destroy` deletes the root's list only,
  so after a completed `destroy()` the trace entry is the single
  C-table survivor. The C reference keeps app -> CallWrapper -> root ->
  app alive across the GC-untracked `tkapp` object, so the cyclic
  collector never sees the cycle and `Variable.__del__` never runs.
  Measured: a bare root with one surviving `createcommand` entry holds
  app refcount 3 instead of the free baseline 2, and only
  `deletecommand` releases it.
- **`tkinter._default_root` binds masterless variables to the first
  root.** `_default_root` is set only for the FIRST `tk.Tk()` of the
  process (tkinter `__init__.py` L2382-2383); a masterless
  `StringVar()` in multi-root tests binds `var._root` to the wrong
  (first) root and pins it forever. Fixed with explicit masters at all
  four `TrainerWindow` variable sites in `ui.py` (drafts /
  `_status_text` / `_search_text` / `_page_text`); `master_ui.py` was
  already explicit; `converter.py` L141 is masterless but
  single-root production, harmless.
- **Test-side mock retention chains** (tray tests): the TrayIcon class
  mock records its constructor args (incl. the window's
  `_tray_restore` bound method) in `call_args`, and the patcher objects
  stay alive in the TestCase's internal `_cleanups` list even after
  `stop()`; `reset_mock()` clears the call storages but NOT
  `side_effect`, and CPython attaches `__traceback__` to the raised
  exception instance kept in `_mock_side_effect` (frames -> window
  method locals -> window -> root). `reset_mock(side_effect=True)`
  clears it and the flag propagates to child mocks (verified
  `mock.py` L601-630) - but `return_value` is NOT part of
  `_mock_children` in this Python build (proven empirically
  2026-11-23), so the child recursion never reaches the instance mock's
  own child methods (e.g. `show_balloon`) with the flag: the raised
  `RuntimeError` survived in `show_balloon._mock_side_effect`
  (diagnostic v32). Fix: explicit `return_value.reset_mock(
  side_effect=True)` in `MasterTrayWiringBase._safe_close` plus the
  extended clear tuple (root / window / app / icon_cls /
  available_mock / icon_patch).

Changes:

- `src/ct2trainer/native/ui.py` (standalone trainer, ships in the next
  cut): `TrainerWindow.release_search_trace()` (L360) - the
  `trace_remove("write", cbname)` + `deletecommand` pair for the
  search-field trace, idempotent, `TclError`-tolerant - called from
  `close()` (L1276) before `destroy()`; explicit-master `StringVar`s
  at all four sites (L144/167/168/172).
- `src/ct2trainer/native/master_trainer/master_ui.py`:
  `MasterWindow._back_to_master` releases the trainer window's search
  trace before the window graph becomes garbage (MT-19 rebuilds the
  trainer window per table in the shared, surviving interpreter;
  otherwise the trace would keep firing on a destroyed widget and pin
  the dead window for the rest of the session).
- `tests/native_tk_teardown.py` (test-only backstop extension):
  `force_root_release` now runs the production equivalent of
  `release_search_trace()` generically (`_release_variable_traces` -
  mimics `Variable.__del__` for every live variable bound to the app
  being torn down), then verifies via a weakref that the root was
  actually reclaimed; a still-pinned root triggers
  `_drop_interpreter_and_collect` (drop every Python handle to the
  interpreter - `root.tk` plus each widget's / variable's `tk` /
  `_tk` - so the C dealloc runs, then collect again); a root that
  survives even that is the fail-closed named refusal
  `tk-teardown-refusal: tk-interpreter-release-failed` with holder
  attribution (`_describe_holders`) - never a silent leak.
- `tests/test_native_master_tray_geometry.py`: the mock-retention
  fixes above in `_safe_close`; `TrayIconWindowsSmokeTests` now uses
  the house teardown instead of a bare `destroy`.
- `tests/test_native_code_signing.py`: +3 `RunTestsEnvStripTests`
  pinning the `run_tests` env strip from the signed-build cycle
  (subprocess env free of every `CT2TRAINER_SIGN*`, case-insensitive
  and bounded to signing vars; the build process's own environment is
  never mutated, snapshot captured while `run_tests` is executing).

Verification:

- all previously leaking modules green standalone:
  `test_native_master_tray_geometry.py` 62 OK / 1 expected skip
  (`build\tk-leak-tray5.log`), `test_native_master_ui_mt21.py` 14 OK,
  `test_native_master_ui.py` 64 OK, `test_native_hotkey_session_switch.py`
  10 OK, mt19 / sc2_crash_observability / trainer_sounds green;
- full-suite per-test leak scan, single process like the in-build
  suite, live-root count after every test (2026-11-23,
  `build\tk-leak-scan4.log` / `-scan5.log` / `-scan6.log`):
  START-ROOTS 0, **zero LEAK-DELTA lines, FINAL-ROOTS 0** - no leaked
  interpreter anywhere in the suite, versus the 54 attributed roots
  of the v3 baseline; (scan-harness artifacts only, no product
  effect: the first run's 7 loader import errors + 3
  `test_native_lua` child-process import errors were missing
  `sys.path` / `PYTHONPATH` in the scan script itself, fixed in the
  script; the module passes standalone at 64 OK / 1.7 s);
- full main suite: 5,235 OK / 36 expected skips (5,232 + the 3
  env-strip tests);
- catalog unchanged, no table-parsing path touched:
  `blocked-catalog-luacall-binding` baseline - 117,809 total /
  117,616 supported / 12,974 headings / 104,467 actionable /
  193 blocked; all 151/151 table paths load.

No release cut (lane work; a cut would be 0.52.2): VERSION /
CHANGELOG unchanged. The production `release_search_trace()` fixes
ship with the next cut; the deterministic unsigned in-build baseline
is restored.

### Great Circle field fix: close-path prefix-cut validation + bounded startup re-assessment (2026-11-26, branch `native-0.52.3-great-circle-field-fix`)

Field report (Hauswolke machine, 2026-11-24): the user's
"Indiana Jones and the Great Circle" table
(`TheGreatCircle_Plus21_extracted.ct` sha256
`4e0dc0b54a5d96526d680042fe323bcfc4421327559c201f0b688279fff18c2b`,
29,888 B, process `TheGreatCircle.exe`, extracted from the FLiNG
"Indiana Jones and the Great Circle v20250508-v20251014 Plus 21
Trainer") crashes the game on activation with the 0.52.2 build, and
the 0.52.1 trainer fails its close path deterministically; the same
table worked up to 0.41. Field debug logs (local-only evidence, never
shipped): `Indiana Jones and the great Circle
(0.52.1).ct2debug.log` (2026-11-24 00:20Z, two sessions) and
`Indiana Jones and the Great Circle (0.52.2).ct2debug.log`
(2026-11-24 11:32Z) in the user's `Resilio Sync\cheats\Trainers\`.

**D1 — close-path prefix-cut false positive (trainer-side, proven,
deterministic).** 0.52.1 session 2 (re-attach 00:24:03, user close
00:24:14): `engine-close-failed` with the traceback
`close()` → `_disable` → `_coordinated` →
`debug_coordinator._hold/_run` → `_check_overwrite_windows` →
`hooks.validate_entry_prefix_cut`. The table's Stealth Mode / No
Reload entries are 2-byte prefix-cut patches (`db 90 E9` over a 6-byte
conditional jump, the 0.15 shape). At disable time the held receipt
`expected` is the replacement bytes (hooks.py `_coordinated` receipt
construction: `bytes` if `state == "enabled"`, else `original`), so
the receipt check (live == expected) in
`_check_overwrite_windows` passes, but the live-prefix comparison
inside `validate_entry_prefix_cut` was direction-blind — it compared
the live site against the captured `original` while the site
legitimately still holds the replacement ⇒ deterministic
"Entry patch bytes changed before validation; recompile without
mutating." on every prefix-cut entry at close, i.e. the trainer could
not close a running session of this table at all. Fix: keyword-only
`expect_live_original: bool = True` on `validate_entry_prefix_cut`
(`hooks.py`; the stage default is unchanged); in the disable
direction (`False`) the live prefix is compared against `raw`
(replacement) with the disable-specific message "Entry patch bytes
changed before disable; recompile without mutating." The boundary
walk + post-patch decode are direction-agnostic (in the disable
direction the walk decodes the replacement stream — no false
rejection; external mutation stays caught in both directions by the
caller's live == expected receipt check, which runs first).
`_check_overwrite_windows` now passes
`expect_live_original=not (expected == replacement and expected !=
original)` (receipt-driven; an `original == replacement` receipt
keeps the stage comparison). The stage call site in `hooks.py` keeps
the default.

**D2 — startup assessment transient interruption (trainer-side,
proven).** 0.52.2 first launch (11:32:18): the read-only recovery
assessment was interrupted by a transient state-directory inventory
change ("Recovery hashes, file identities, or directory inventory
changed during process proof", `recovery.py` L1012, raised as
`_AssessmentError(ValueError)` and converted to a reason) — the
second observation round of the process proof never ran, so every
recorded process (owner, target) was left with a single observation.
`ProcessEvidence.proven_dead` requires exactly two observations ⇒
the misleading "Exact process … is not proven dead in both
observations (absent)" refusal, even though the state was stable:
six seconds later (relaunch 11:32:24) the same state classified
`StaleStateRecoverable` and the trainer attached cleanly at
11:32:38. Fix (engine.py `_StateStore`): `_ASSESSMENT_INTERRUPT_REASONS`
(the two inventory-change reason strings) + `_assessment_interrupted`
(True iff an interrupt reason is present or any recorded process has
fewer than two observations) + `_assess_recovery_with_retry(probe,
exclusive_controller_claim=False)` — on an interrupted assessment,
re-assess exactly once after `time.sleep(1.5)`, keeping the first
assessment when the retry raises or is itself still interrupted;
genuine ineligibility (a live or unprovable owner, a live target) is
never retried. Wired into all three probes: `_stale_fence_probe` and
`_stale_artifacts_probe` with `exclusive_controller_claim=True`,
`_stale_lock_probe` with the default claim-less read-only assessment.

**Crash attribution (game-side, needs field confirmation).** The
compiled plan of the table is byte-identical between the last working
0.41 compiler (`c724a7e`) and current `main` (`f43a99c`): 46 entries /
40 supported / 38 actionable / 6 blocked / 2 headings; after dropping
the empty `unowned_cleanup_dropped: []` markers the 0.42 cleanup-parity
change added to 15 script entries, the canonical serializations are
byte-identical (evidence `side/evidence/greatcircle-plan-diff.json`,
raw sha256 `042fe6f7…` vs `a36a16b1…`, normalized
`934c33ce…` in both; raw plan files `greatcircle-plan-041.json` /
`greatcircle-plan-current.json`). The 0.42→0.52.2 engine diff was
triaged in full: every change is defensive / compile-time, no new
target writes. In both crash sessions the trainer performed no target
writes after the initial wish restore (9/11 restored; ids 6/16 are the
alternate-build ScanMiss pair, consistent with the table's own
"Enable only one of each A/B variant" heading), the last pre-exit
event is a transient Win32 299 verify-skip (symptom, not cause), and
the post-`target-exited` `engine-close` reports `still_applied: []`
(both module bases — 0x7ff70b2a0000 / 0x7ff6d7b30000, ASLR — and the
122,609,664-byte module size match). The game is not installed on
this VM (no live repro); the leading hypothesis is a game update past
the trainer's v20251014 baseline. Field check requested: confirm the
installed game version and, as a control, run the FLiNG trainer
against the same build.

**Tests + measurement.** +7 tests: 5 D1 in
`tests/test_native_debug_coordinator.py` `EntryWindowTests` (disable
direction passes with live == replacement; drifted live is still
refused by the "receipt differs" receipt check; direct
disable-direction calls pass on an intact replacement and are refused
with the disable-specific message on drift; the stage direction still
refuses an already-patched site with the historical message; note:
for the 2-byte `90 E9` shape the tail check is vacuous in the disable
direction — `E9` always consumes its 4-byte displacement, so the
boundary walk always completes), and 2 D2 in
`tests/test_native_stale_lock.py` `StaleRecoveryRetryTests` (a
transient identical-content rewrite of `state.json` on exactly the
second probe call ⇒ `StaleStateRecoverable`, exactly 7 probe calls —
1 owner pre-probe + 2 of the interrupted first assessment + 4 of the
clean retry — and one `sleep(1.5)`; a persistent churn ⇒ both
assessments interrupted ⇒ `StateError` with the inventory-change
reason, exactly 5 probe calls, proving the retry is bounded to one).
Targeted: `test_native_debug_coordinator` 32 OK, `test_native_stale_lock`
12 OK; recovery-adjacent modules (global_recovery /
live_target_takeover / recovery / recovery_assessment /
stale_artifacts / stale_lock_selfheal / state_force / state_takeover)
140 OK / 1 skip; full main suite **5,250 OK / 36 expected skips, 0
failures** (+7: the D1 + D2 tests). Catalog remeasure
`blocked-catalog-0523-great-circle` (2026-11-26, the 0.40 three-chunk
151-table spec): 117,809 total / 117,616 supported / 12,974 headings
/ 104,467 actionable / 193 blocked — **zero delta vs
`blocked-catalog-luacall-binding`**: all three chunk outputs
byte-identical to the 0.51 chunks (sha256 chunk1
`bf1768ca52a7c3c40108a89b0577d8f17a1b136afb84f1646f6f49bc81c04429`,
chunk2 `70b82023e72d41038080b35cd7967396e967dce9c7aa4e29bc57bdb6419e82eb`,
chunk3 `51bfdfa32ef1bca2fb5f44fb6c80f43c2a88b71afa70ebce5b169145b4e6aec8`),
zero newly blocked, zero unblocked, zero reason changes, all 151
tables byte-identical. GC static audit
`side/evidence/greatcircle-audit-0523.json`
(`ct2trainer-static-corpus-audit/v1`, spec
`greatcircle-audit-spec.json`): 46 / 40 / 38 / 6 / 2, the 6 blocked
rows are the `GetCurrency` group (id 33: the direct
"Required symbol 'GetCurrency' is not registered anywhere in this
table" row + ids 34-38: the `ap` / `currency_1` / `currency_2` /
`currency_3` / `range_check` "no unique supported provider" cascades)
— blocked by design, the table requires the `GetCurrency` symbol
import; the audit names the remedy, no Lua executed, no remote
writes, `runtime_verified: false`.

Scope decision: the optional `target-exited` `exit-verify`
observability event was **not** included — 0.52.3 stays strictly the
two proven field defects (D1 + D2); the field logs already carry
`target-exited` plus the post-exit `engine-close` with `still_applied`.

No release cut in this section; the 0.52.3 release build record
follows the merge.

### Great Circle crash case: 0.52.5 scan-path abort-on-first-transient + widened 0.33 baseline proof (2026-11-27, branch `native-0.52.5-gc-scanfix`)

Follow-up to the 0.52.4 crash-case release after the user
re-confirmed the regression is trainer-side ("a version
after 0.4 does something different and indeed crashed
the game"; the game itself is unchanged, and the table
worked with pre-0.4 builds). The 0.52.4 replay
(0.41 vs 0.52.3) had already proven byte-identical
target traffic, so this cycle widened the comparison
window to the last reliably field-proven 0.33-era
state (Resilio carries 0.31+ builds, so 0.33 is the
practical oldest comparable tree; 0.33 = `main` @
`6e71739`, worktree `side/wt-033`).

**Widened 0.33 baseline replay - byte-identical vs
0.41 and vs current main.** A deterministic replay of
the GC table (sha256
`4e0dc0b54a5d96526d680042fe323bcfc4421327559c201f0b688279fff18c2b`)
against the synthetic memory was generated at 0.33 and
deep-diffed against the 0.41 and main replays from the
0.52.4 cycle. Artifacts are git-tracked at
`documentation/evidence/gc-0525-baseline-033/`
(README, replay harness `gc_replay.py`, normalized
diff harness `gc_replay_diff_norm.py`,
`replay-033.json`, both normalized diffs, the 46-file
window filestat, and the coordinator-window diffs):
22 scans / 34 writes / 6 allocations / 0 resolves /
18 protects, identical patterns, counts, addresses
and order; identical module diff (0); identical
`scan_counts` (24) / `read_counts` (1005); clean
close in all three (`applied: []`, `blocked: false`).
The normalized deep diff (wishes compared on
label/result; the by-design ScanMiss traceback
tree-path/line-number artifact normalized) reports
**TOTAL DIFFERENCES: 0** for 033 vs 041 and 033 vs
main. Plan canonical shas: 0.33 == 0.41 =
`33fba361396b8ad11e0c97d188be61b0426e140c4b73c159db6c2ba52bcc416f`;
main = `bbf91f7cf9810d3367a1e1ff846ead49e2c3327559d8365130002c42f4e6df45`
(the only plan delta is the 15 empty
`unowned_cleanup_dropped: []` fields added by the
0.42 cleanup-parity change - inert for this table,
see `plan-diff-041-main.txt`).

**The only new target-touching behavior in the
0.33 -> 0.52.3 window.** 0.39 introduced the bounded
transient-read retry in `memory._read_exact`
(transient set {299, 119, 1116, 24}, up to 4
attempts, 0.05 -> 0.25 s backoff). It was intended
for one-shot reads (patch verification, pointer
chains, write readback), but the scan loops run
through the same `read()`, so it also applies to the
bounded rearm module scan (the GC game module is
122,609,664 bytes, read in ~1 MiB chunks, field
duration ~0.2-0.9 s per attempt). On a transient
kernel read failure during that scan: 0.33 aborted
the scan on the first attempt; 0.52.x retried the
failed chunk up to three extra times with backoff
sleeps while the engine memory lock was held. Both
crashes (0.52.1 session 1, 0.52.2) occurred in
steady-state idle between rearm scans, ~60-77 s
after attach, the last logged events being
`patch-verify-skipped` (Win32 299, streak 1) ~260 ms
before `target-exited`, with zero trainer writes in
either session.

**Mechanical doubt (on record).** Kernel-mediated
ReadProcessMemory cannot crash the target; the retry
delta changes the number of read attempts and
timing, not the bytes touched. The synthetic replay
cannot exhibit it (the synthetic memory never fails
transiently), so the read-attempt delta (1 vs up to
4 per failed chunk + backoff sleeps under the lock)
is the single statically defensible, testable
difference in the window - and is fixed
conservatively.

**The fix (`memory.py`, shipped in 0.52.5).**
`read()` / `_read_exact()` gain keyword-only
`retry_transient` (default `True`, so all existing
one-shot callers - incl. the `_write_checked`
readback - keep the 0.39 bounded retry). The
`scan_module` / `scan_matches` loops read every
chunk with `retry_transient=False`: a transient
failure aborts the scan on the first attempt and
records the abort context (chunk address, module
offset, Win32 code, bytes read) in
`last_scan_diagnostics`; non-transient codes and
partial transfers fail immediately in both modes; a
completed scan records `bytes_scanned` and replaces
any stale abort context. The 0.43 TGC
verify-skip streak in `_check_patches` is kept
(read-side, trainer-local state only, no kernel
traffic delta vs 0.33).

**Widened scan forensics (`engine.py`, shipped in
0.52.5).** `rearm-scan-start` brackets every rearm
attempt (identifier, label, attempt, max, module
scan range); the `rearm-attempt` end event carries
`scan_transient_abort` (address / offset / Win32
code / bytes read) when the attempt's own scan died
on a read failure, otherwise the completed scan's
`bytes_scanned` - restricted by an object-identity
check (`is not`) against a per-attempt snapshot, so a
stale abort from an earlier scan is never reported;
the byte-patch `_operations` scan branch and the
program-preflight scan path emit the named
`scan-transient-abort` event with a `transient_abort`
detail for a fresh abort context and keep the plain
`scan-failed` shape otherwise. Evidence-side only:
no target operations, and every log call is a no-op
when the plan's `debug_log` flag is off (field
builds have it on).

**Tests and measurement.** +16 tests: new
`tests/test_native_scan_transient_abort.py` (10 -
retry contract: disabled mode aborts on the first
attempt with exactly one kernel call and no sleep,
default mode keeps the 0.39 retry (299 then 119 then
success -> 3 calls, sleeps 0.05/0.1 s), non-transient
Win32 5 fails immediately in both modes, partial
results are never retried; scan layer: exact
`scan_module` abort-diagnostics dict, immediate
non-transient abort, `bytes_scanned` on success,
stale-abort replacement guard, `scan_matches`
aborts in the first chunk and after a successful
chunk) and `tests/test_native_scan_forensics.py`
(6 - `rearm-scan-start` ordering, fresh-abort
`scan_transient_abort` on the rearm end event with
arm drop, preflight `scan-transient-abort` +
`entry_errors`, stale-abort not reported via the
identity guard, success rearm carries
`bytes_scanned`, `_operations` scan-branch log
shapes fresh/stale/success). Fixture re-pins in
`test_native_memory.py`, `test_native_scan.py`,
`test_native_aob_first_match.py`,
`test_native_process_aob.py`, `test_native_hooks.py`
and `test_native_lua_work_budget.py`. Full main
suite 5,271 OK / 36 expected skips (5,255 + 16);
catalog not remeasured - the change touches no
table-parsing path, so the baseline stays
`blocked-catalog-0523-great-circle` /
`blocked-catalog-luacall-binding` (117,809 total /
117,616 supported / 193 blocked).

**Field confirmation requested.** (a) WER dumps for
the 00:23:53 (0.52.1) and 11:33:37 (0.52.2) crash
sessions - not present in Resilio as of 2026-11-27;
(b) A/B field run: 0.31 (control, last known
good) vs 0.52.5, same table and wish set, multiple
sessions - the 0.52.5 debug log now emits
`rearm-scan-start` and `scan_transient_abort` /
`bytes_scanned` per rearm attempt, so any transient
kernel failure during a scan is pinpointed
(address, offset, Win32 code, bytes read, scan
in flight at crash time); (c) cross-table
Resonance check to rule out GC-specific
interactions. If 0.52.5 runs crash-free where
0.52.1/0.52.2 crashed, the scan-retry delta is
confirmed as the regression; if a crash persists,
the new scan forensics + WER dumps narrow the
remaining candidate classes.
**Status 2026-12-08:** still pending - no WER dumps in
Resilio; the only new field session is the 2026-11-29 0.52.2 clean
start without the game running (recorded in the 2026-12-08
documentation-refresh section).

### Great Circle crash case: static target-traffic replay proof + crash-forensics instrumentation (2026-11-26, branch `native-0.52.4-gc-forensics`)

Follow-up to the 0.52.3 Great Circle field fixes after the user
overruled the "game-side" crash attribution: the game build did not
change and the table worked with the 0.41 trainer, so the regression
is in the trainer runtime between 0.41 (`main` @ `c724a7e`) and
0.52.3. The 0.52.3 D1/D2 fixes stand as proven trainer-side defects,
but they do not explain the in-game crash (observed on 0.52.1 and
0.52.2, before D1/D2 existed).

**Static window analysis `c724a7e..cbbd386` — fully-enumerated
negative result.** Every changed runtime file in the window was
diffed hunk-by-hunk. The engine/runtime hunks are read-side
transient handling (0.39 transient-read retry, 0.40 transient-write
retry, 0.43 TGC verify-skip streak), trainer-local (tray, MT-34
hotkey session switch defaulting on with the same published
bindings, state journal, 0.52.3 D1/D2 close/startup paths) or
table-irrelevant (Lane A/B/C grammar, 0.46 register/size keywords,
0.48 trailing offsets, the 0.52 luacall binding factory — the GC
table is pure AA, no record references a Lua call).
`link_program` (the runtime assembler) is hunk-free in the window;
`memory.allocate()` / `HookManager.allocate()` / `global_alloc.py` /
`aob_scan.py` are unchanged; the 0.42 cleanup-parity change only
adds the inert `unowned_cleanup_dropped` program field;
`lua_host.py` is additive-only (no Lua part of this table executes);
the 0.47 `bundle.py` footer back-scan is a no-op for unsigned
builds. Evidence files (git-ignored `side/evidence/`):
`alloc-diff-041.txt`, `lua_host_diff.txt`, `link-diff-041.txt`. The
`debug_coordinator.py` window diff (12+/3-) is ONLY the 0.52.3 D1
close-path fix (receipt-driven `expect_live_original` in
`_check_overwrite_windows`) — it affects the disable/close
validation of prefix-cut entries and cannot cause an
activation-phase crash.

**Deterministic target-traffic replay — byte-identical negative
result.** The git-tracked harness in
`documentation/evidence/gc-0524-replay/` (`gc_replay.py`,
parameterized: tree root + table path + output JSON) drives one
tree's `TrainerEngine` with the GC table, the field wish set
`[1, 6, 7, 12, 13, 16, 19, 20, 21, 24, 31]` and an identical
synthetic module image (the field module size 122,609,664 B; the 11
known AOB patterns planted at their exact field RVAs from the 0.52.2
session log — the 9 enabled wishes scan 11 anchors because No Reload
(`aobreload_1` + `aobreload_2`) and Items Won't Decrease
(`aobfood` + `aobuseitem`) each carry two; the A/B-variant patterns
`aobhealth2` / `aobammo2` deliberately absent → ScanMiss, exactly as
in the field). Every
target-memory call is recorded (scans, writes, resolves,
allocations, protects, releases, module diff). Run against clean
worktrees at `c724a7e` (0.41) and `421d7c7` (0.52.3):

- connected in both; 9 of the 11 wishes enabled in both; wishes 6 and
  16 (the alternate A/B builds) ScanMiss in both — by design, as in
  the field;
- 22 scans: identical patterns, match counts, first-match
  addresses and order;
- 34 writes: 22 module patches + 12 cave writes, identical
  address / size / data in the same order;
- 6 allocations: identical sizes (4096 B) and near-targets,
  deterministic addresses, identical contents;
- 0 resolves; identical protects / releases; identical
  `scan_counts` (24) / `read_counts` (1005);
- 11 applied patch ranges, identical before/after bytes:
  stealth-mode prefix-cut `0x11f0cf3 0f87→90e9`, health
  `0x13ffa46 f30f101c82→e9b5e50f06`, reload_1
  `0x1461d19 8b501403d6→e9e2c20c06`, reload_2 prefix-cut
  `0x14672e8 0f84→90e9`, oxygen `0x15120d5 7606→eb04`, use-item
  `0x1a60123 ffcb→6690`, currency `0x1a60bdb
  418bf0488bda→e920d4ae0590`, ammo `0x1c7947f
  8b5720488bcb→e97c4b8a0590`, durability `0x1c79592
  f30f58420c→e9694a8c05`, stamina `0x1d1eeba
  4103400c660f6ec0→e941f17e05909090`, food `0x1e0308c
  ffc8→6690`;
- clean close in both: post-close module diff = 0, `applied: []`,
  `blocked: false`.

`diff-summary.txt` records **TOTAL DIFFERENCES: 0** (artifacts
`replay-041.json` + `replay-main.json`, ~72 KB each; the compiled
plans are functionally identical — canonical serialization
byte-identical apart from the empty 0.42-era
`unowned_cleanup_dropped: []` markers and generation metadata).

Because the crash window (48–68 s read-only-idle after restore) is
inside the steady-state tick loop and not covered by the replay, the
tick / verification / value-read path was diffed separately
(`steady-tick-path-diff.txt`, extracted methods `poll` /
`_check_patches` / `read_value` / `_run_rearm`): the only difference
is the 0.43 TGC transient-read-skip handling (a read-side error
path — transient Win32 read failures skip the verification tick,
bounded by `VERIFY_SKIP_STREAK_LIMIT=30`, fail-closed) and the
matching streak reset on attach. No write, allocation, scan,
protect or release behavior differs in the steady-state path — in
both trees the trainer performs only verification reads and the
armed re-arm scans while idle.

**Conclusion and remaining candidate classes.** For this table the
trainer's target traffic — the content and order of every read,
scan, write, allocation, protection and restore — is unchanged
between 0.41 and 0.52.3. A crash caused by the trainer writing
different bytes, to different addresses, in a different order is
ruled out. What the replay cannot prove: process-level
timing/environment differences (the replay uses a synthetic module
base `0x140000000`; the field base was `0x7ff70b2a0000`, field
address = `0x7ff70b2a0000 + rva`; kernel allocation addresses are
nondeterministic in both versions) and non-memory causes. In both
crash sessions the trainer's last side activity before the exit was
rearm scanning + verification reads (read-only idle); the trailing
Win32 299 verify-skip is a symptom of the dying process, not a
cause.

**0.52.4 forensics instrumentation (`engine.py`).** To make the
next field crash cross-referenceable:

- `entry-applied` debug event, fired once per enabled entry in
  `_install_program` after both the allocation-only commit and the
  stage+publish branch (i.e. after the target writes): `patches`
  (address, captured original hex, replacement hex from the live
  receipt) + `allocations` (address, size, content sha256, hex
  content bounded at 16 KiB, `content_truncated` marker above) +
  `module_base` / `module_size`; gated on the plan `debug_log`
  flag (on in the user's field builds).
- `rearm-attempt` events (ScanMiss / other-failure / ok) gain
  `duration_ms` (bounded timing around the re-arm pass) and the
  game-module `scan_range` (`"hexbase-hexend"`).

+5 tests in `tests/test_native_entry_forensics.py` (enable logs the
exact patch + cave with sha256 / live-content match; disable
restores without a second `entry-applied`; no event without the
`debug_log` flag; both rearm attempt shapes carry timing + range).
Full main suite **5,255 OK / 36 expected skips, 0 failures** (+5).
Catalog unchanged at the `blocked-catalog-luacall-binding` /
`blocked-catalog-0523-great-circle` baseline (117,809 total /
117,616 supported / 12,974 headings / 104,467 actionable / 193
blocked — the forensics logging touches no table-parsing path).

**Field test protocol (requested of the Hauswolke machine,
2026-11-26).**

1. WER dump / crash log of the two known crash windows
   (0.52.1: 2026-11-24 00:23:53; 0.52.2: 2026-11-24 11:33:37) —
   `C:\ProgramData\Microsoft\Windows\WER\ReportArchive|Queue`
   (`TheGreatCircle-*.wer` / minidump). An AV address near a
   patched RVA cross-references the replay's 11 patch ranges
   (field address = `0x7ff70b2a0000 + rva`); an AV in a cave
   region points at allocation placement.
2. A/B control: the 0.41 trainer
   (`native-20261110T210856Z-5811040c`) with the same 11 wishes
   and the same in-game behavior, idling ≥ 3 minutes after
   activation. The ~60–77 s delayed crash timing makes in-game
   behavior a confound that must be controlled.
3. Entry bisection with the 0.52.4 trainer (debug log on): prime
   suspects entry 13 "Infinite Ammo" (`aobammo`, patch
   `0x1c7947f`) and entry 21 "Infinite Item Durability"
   (`aobdurability` anchor `0x1c79584`, patch `0x1c79592` — the
   two patch sites sit inside the same code block, anchors 261 B
   apart), entry 24 "Stealth Mode" prefix-cut (`0x11f0cf3`),
   entry 31 "AP & Currencies Multiplier" (`0x1a60bdb`); enable
   subsets to isolate the crash trigger. The 0.52.4
   `entry-applied` events record the exact patch bytes of every
   enabled entry in the debug log.
4. Cross-table check: does the Resonance 0.52.2 trainer also
   crash? (Its `build.json` arrived with the field artifacts; no
   crash debug log exists for it.) Separates table-specific from
   build-specific causes.

No release cut in this section; the 0.52.4 release build record
follows the merge.

### 0.52 release build record (2026-11-15, run
`native-20261115T070952Z-14405931`, cut from `main` @ `26e6ebc`)

0.52 is the release that ships the owned luacall binding + the
Windows scan-fixture lane (the production
`luacall_binding_factory` behind the engine's
`_require_luacall_binding` gate - the owned reviewed nth-AOB
helper route for records whose AA envelope carries
`luaCall(...)` references, wired at the trainer / Master /
scan-gate construction sites, engine default stays fail-closed;
the scan fixture re-pin + the owned process/nth scan gate
verified in the source runtime; see the 0.52 content section
and the "Windows scan fixture runtime evidence" section above).
The build was cut offline with `scripts/Build-Native.ps1`:
in-build suite 5,197 OK / 36 expected skips, 0 failures -
fully green at the canonical build path (identical to the main
suite on the 0.52 content set), `ce_inputs: []`,
`runtime_unverified` deliberately kept per gate. Source ZIP
`CT2Trainer-0.52-source.zip` sha256
`4ab1445befb795a40387d6ab69b0bf7b5f333b73cd62d2769b3083cab6969a7b`
(14,729,777 bytes) - carries the owned luacall binding
(`src/ct2trainer/native/luacall_binding.py` +
`tests/test_native_luacall_binding.py`) - and portable ZIP
`CT2Trainer-0.52-windows-portable.zip` sha256
`2009c3f1a959766ab793c6b6b57d89dcfb27143b4b1a8c03b78665d450fbd2cf`
(49,899,983 bytes; the frozen `CT2Trainer-Master.exe`
sha256 `29f99e7a069a5a51d03b765ff40d8573684ba3567ec48f4f85fcc26722895903`,
17,072,825 bytes, ships next to the converter). The build
ran unsigned by default (no code-signing certificate on
this machine; `build.json` `code_signing`: converter /
master signed false, reason not-configured; template not
signed by design) - the signed path activates with a
user-supplied trusted-CA PFX. Catalog state at release:
`blocked-catalog-luacall-binding` 117,809 total / 117,616
supported / 12,974 headings / 104,467 actionable / 193
blocked (zero delta vs `blocked-catalog-051-residual` - the
binding + wiring touch no table-parsing path; the remaining
193 blocked rows are the documented design / gate residuals
of the 0.51 residual census, unchanged). The frozen scan
gate (the generated `ScanTrainer.exe`, `frozen_runtime:
true`) re-ran at this cut - the two frozen scan trainers
regenerated with the 0.52 template and both reports
`ct2trainer-owned-scan/v1` passed, 8/8 checks each,
`ce_inputs: []`, `owned_markers_absent: true`, plan identity
identical to the source runtime; see the "Windows scan
fixture runtime evidence" section above.

### 0.51 release build record (2026-11-15, run
`native-20261115T023110Z-4ed2835e`, cut from `main` @ `35542f4`)

0.51 is the release that ships the post-0.50
residual-census ratification lane (the five remaining
unrated residual classes of the 193-row catalog census
pinned as blocked by design with counter-proofs; tests
only, zero catalog delta; see the 0.51 content section
below). The build was cut offline with
`scripts/Build-Native.ps1`: in-build suite 5,184 OK / 36
expected skips, 0 failures - fully green at the canonical
build path (identical to the main suite on the 0.51
content set), `ce_inputs: []`, `runtime_unverified`
deliberately kept per gate. Source ZIP
`CT2Trainer-0.51-source.zip` sha256
`a1cc1b3eb33aca8ff7a041d999f5714a84aec238e782f396f5e6eb7385d4f525`
(14,717,423 bytes) - carries the post-0.50
residual-census ratification lane
(`tests/test_native_residual_ratification.py`) - and
portable ZIP
`CT2Trainer-0.51-windows-portable.zip` sha256
`53923298adf229d526995274c98f3bd7476d124ca2d0fc13577392571395a675`
(49,894,393 bytes; the frozen `CT2Trainer-Master.exe`
sha256 `1dff59f006370da718ecf343e66d6cdf78ad7b462bb7468348a4dbbdeb5893bb`,
17,071,049 bytes, ships next to the converter). The build
ran unsigned by default (no code-signing certificate on
this machine; `build.json` `code_signing`: converter /
master signed false, reason not-configured; template not
signed by design) - the signed path activates with a
user-supplied trusted-CA PFX. Catalog state at release:
`blocked-catalog-051-residual` 117,809 total / 117,616
supported / 12,974 headings / 104,467 actionable / 193
blocked (zero delta vs `blocked-catalog-050-provider21`:
record-level diff per table - zero count diffs, zero
newly blocked, zero unblocked, zero reason changes, all
151 tables byte-identical; tests-only lane). The
remaining 193 blocked rows are the documented design /
gate residuals (80 `BaseAddress` by design until the
documented user import, 28 DS2 encoded-Lua + 15
CatValues out of scope, 17 class-d value-symbol rows
ratified by the 0.49 import-ratification lane, 2
HeroHealthVFTable out of scope, 17
no-unique-supported-provider rows ratified by the 0.50
Provider-21 lane (Cronos `gun` x3 WP-37 `pBase` handover,
Cyberpunk `healthPtr` x4 the table's own `$proces` typo,
DS2 `KeyHandlerThread` x3 Lua envelope handover, DS2
`freecam_enabled` the `g_Instance` per-symbol report, DS2
`InventoryItemProperties_call_dest` the bare call target,
ForgottonAnne usemono x2 out of parity scope, RiftApart
`HeroHealthVFTable` x2 (provider 1030 "Modify Damage
Packet") encoded embedded-Lua out of scope RT-5G), 11
KeyHandlerThread WP-37 external ownership (ratified by
the 0.51 lane), 6 RE2 AP-08.7 custom value types, 4
usemono > 7.5 out of parity scope (ForgottonAnne x2 by
the 0.50 lane + Little Kitty x2 by the 0.51 lane),
2 + 2 relative-ancestor refusals kept by design, 2
createthread / threadWait RT-5G, 1 pBase Cronos, 1
trailing-token (the rayman `Made by` row, by design), 5
single-row named AA-syntax / DISABLE re-init refusals
(AtomicHeart 73 / Cyberpunk2077 159 / P3R-v4 229 /
TheSinkingCity 258084 ratified by the 0.51 lane; the
Cyberpunk2077 259 `$proces` typo row by the 0.50
lane); AP-11 stays open by definition (0/6,143).

### 0.50 release build record (2026-11-14, run
`native-20261114T223759Z-086989d6`, cut from `main` @ `4f747ce`)

0.50 is the release that ships the Provider-21 parity lane
(the CE 7.5 comment-to-EOF + shared-globalalloc keep-first
parity fixes + the tests-only ratification of the 17
by-design rows of the 21-row "no unique supported provider"
census; see the 0.50 content section below). The build was
cut offline with `scripts/Build-Native.ps1`: in-build
suite 5,171 OK / 36 expected skips, 0 failures - fully
green at the canonical build path (identical to the main
suite on the 0.50 content set), `ce_inputs: []`,
`runtime_unverified` deliberately kept per gate. Source
ZIP `CT2Trainer-0.50-source.zip` sha256
`79c841e9bd7978fdc954a783f7f6989b79d82da9d10a95c35e66a20b7ee6520b`
(14,709,622 bytes) - carries the Provider-21 parity lane
(`aa_program.py` + `aa.py` + `compiler.py` +
`tests/test_native_provider21_ratification.py` + the
re-pins in `tests/test_native_aa_named_refusals.py` /
`tests/test_native_aa_literals.py` /
`tests/test_native_rt42_runtime_provider.py` /
`tests/test_native_assembler.py` /
`tests/test_native_global_engine.py`) - and portable ZIP
`CT2Trainer-0.50-windows-portable.zip` sha256
`fc89315877b0c60b53db8bde568e0c751002f0912e9ad1726f6373eb50f59187`
(49,891,552 bytes; the frozen `CT2Trainer-Master.exe`
sha256 `417708d985bfb0f84530b0fe3703aa7788db81e10e48915218fc875cf236aab6`,
17,071,577 bytes, ships next to the converter). The build
ran unsigned by default (no code-signing certificate on
this machine; `build.json` `code_signing`: converter /
master signed false, reason not-configured; template not
signed by design) - the signed path activates with a
user-supplied trusted-CA PFX. Catalog state at release:
`blocked-catalog-050-provider21` 117,809 total / 117,616
supported / 12,974 headings / 104,467 actionable / 193
blocked (net -5 vs the 0.49 baseline: exactly the 5 rows
unblocked - the Cyberpunk2077 380/381 `weaponPtr`
dependents (Fix 2) + the SonicFrontiers 1337230409 "Pin
Ball" provider (Fix 1) + its 1337230410 / 1337230411
`pPinBall` dependents - zero newly blocked, zero reason
changes, the other 148 tables byte-identical; the 17
by-design no-unique-provider rows stay blocked until the
documented condition is met, as ratified by the lane).
The remaining 193 blocked rows are the documented design
/ gate residuals (80 `BaseAddress` by design until the
documented user import, 28 DS2 encoded-Lua + 15
CatValues out of scope, 17 class-d value-symbol rows
ratified by the 0.49 import-ratification lane, 2
HeroHealthVFTable out of scope, 17
no-unique-supported-provider rows ratified by the 0.50
Provider-21 lane (Cronos `gun` x3 WP-37 `pBase` handover,
Cyberpunk `healthPtr` x4 the table's own `$proces` typo,
DS2 `KeyHandlerThread` x3 Lua envelope handover, DS2
`freecam_enabled` the `g_Instance` per-symbol report, DS2
`InventoryItemProperties_call_dest` the bare call target,
ForgottonAnne usemono x3 out of parity scope, RiftApart
`HeroHealthVFTable` x2 (provider 1030 "Modify Damage
Packet") encoded embedded-Lua out of scope RT-5G), 11
KeyHandlerThread WP-37 external ownership, 6 RE2 AP-08.7
custom value types, 4 usemono
> 7.5 out of parity scope, 2 + 2 relative-ancestor
refusals kept by design, 2 createthread / threadWait
RT-5G, 1 pBase Cronos, 1 trailing-token (the rayman
`Made by` row, by design), 5 single-row named
AA-syntax / DISABLE re-init refusals - was 6; the
SonicFrontiers 1337230409 "Pin Ball" provider row
"Unterminated source block comment." is the one unblocked
by Fix 1); AP-11 stays open by definition (0/6,143).

### 0.49 release build record (2026-11-14, run
`native-20261114T184922Z-4b721a9e`, cut from `main` @ `20c63c1`)

0.49 is the release that ships the FO4 "Player Editor"
shape-3 dynamic-variable Lua symbol provider (the embedded-
Lua symbol provider lane) + the remaining class-d user-
symbol import ratification (see the 0.49 content section
below). The build was cut offline with
`scripts/Build-Native.ps1`: in-build suite 5,155 OK / 36
expected skips, 0 failures - fully green at the canonical
build path (identical to the main suite on the 0.49 content
set), `ce_inputs: []`, `runtime_unverified` deliberately
kept per gate. Source ZIP `CT2Trainer-0.49-source.zip`
sha256 `e2adfb4d6153d0293e1be70e43d15f71a5b8ecd6889b7ecb74ec79cc9179ce24`
(14,699,553 bytes) - carries the shape-3 dynamic-variable
Lua symbol provider lane (`lua_symbol_providers.py` +
`tests/test_native_lua_variable_symbol_providers.py`) and
the remaining class-d user-symbol import ratification
(`tests/test_native_user_symbol_import_remaining.py`) -
and portable ZIP
`CT2Trainer-0.49-windows-portable.zip` sha256
`4139bf2079f11ca7fba8c41b1d0c1bd201d146abdd3f8171bbafa18a7a931675`
(49,888,023 bytes; the frozen `CT2Trainer-Master.exe`
sha256 `d3ada53a7ebc6c160be55608046a286ba98028a1858cc2d950a64327a529d63b`,
17,070,681 bytes, ships next to the converter). The build
ran unsigned by default (no code-signing certificate on
this machine; `build.json` `code_signing`: converter /
master signed false, reason not-configured; template not
signed by design) - the signed path activates with a
user-supplied trusted-CA PFX. Catalog state at release:
`blocked-catalog-049-variable` 117,809 total / 117,611
supported / 12,974 headings / 104,462 actionable / 198
blocked (net -8 vs the 0.48 baseline: exactly the 8
Fallout4 "Player Editor" stat rows unblocked (Fallout4.CT
ids 946-952 + 956), zero newly blocked, zero reason
changes, the other 150 tables byte-identical; the 17
class-d value-symbol rows stay blocked by design until the
user imports the symbols, as ratified by the lane). The
remaining 198 blocked rows are the documented design /
gate residuals (80 `BaseAddress` by design until the
documented user import, 28 DS2 encoded-Lua + 15 CatValues
out of scope, 17 class-d value-symbol rows ratified by the
0.49 import-ratification lane, 2 HeroHealthVFTable out of
scope, 21 no-unique-supported-provider, 11 KeyHandlerThread
WP-37 external ownership, 6 RE2 AP-08.7 custom value types,
4 usemono > 7.5 out of parity scope, 2 + 2 relative-
ancestor refusals kept by design, 2 createthread /
threadWait RT-5G, 1 pBase Cronos, 1 trailing-token (the
rayman `Made by` row, by design), 6 single-row named
AA-syntax / DISABLE re-init refusals); AP-11 stays open by
definition (0/6,143).

### 0.48 release build record (2026-11-14, run
`native-20261114T133842Z-8ee6999f`, cut from `main` @ `5d467dc`)

0.48 is the release that ships the CE 7.5 trailing-offset parity
compatibility lane (see the 0.48 content section below). The build
was cut offline with `scripts/Build-Native.ps1`: in-build suite
5,127 OK / 36 expected skips, 0 failures - fully green at the
canonical build path (identical to the main suite on the 0.48
content set), `ce_inputs: []`, `runtime_unverified` deliberately kept
per gate. Source ZIP `CT2Trainer-0.48-source.zip` sha256
`feb962e5628027f1ee79acbc16cb10a4dfe36ef5a3de7f4cf4f3681d9cc37f0b`
(14,682,168 bytes) - carries the trailing-offset parity lane
(`address_expression.py` + `tests/test_native_trailing_offsets.py`) -
and portable ZIP `CT2Trainer-0.48-windows-portable.zip` sha256
`352069d184e93f19f6ec56ce9236bedc168b09e66da7c3ac2af15b13615d3a85`
(49,879,644 bytes; the frozen `CT2Trainer-Master.exe` sha256
`9843d6dce2445af3bc883f12b9b16f6b5eb2c0fbfa2c86dae986c77c65383f10`,
17,066,255 bytes, ships next to the converter). The build ran
unsigned by default (no code-signing certificate on this machine;
`build.json` `code_signing`: converter / master signed false, reason
not-configured; template not signed by design) - the signed path
activates with a user-supplied trusted-CA PFX. Catalog state at
release: `blocked-catalog-048-trailing` 117,809 total / 117,603
supported / 12,974 headings / 104,454 actionable / 206 blocked (net
-4 vs the 0.47 baseline: exactly the four qt-ds rows unblocked, zero
newly blocked, zero reason changes, the other 149 tables
byte-identical; the rayman row stays blocked by design). The
remaining 206 blocked rows are the documented design / gate
residuals (80 `BaseAddress` by design until the documented user
import, 70 required symbols not defined in their table, 21
no-unique-supported-provider, 11 KeyHandlerThread WP-37 external
ownership, 6 RE2 AP-08.7 custom value types, 1 trailing-token (the
rayman `Made by` row, by design), 4 usemono > 7.5 out of parity
scope, 2 + 2 relative-ancestor refusals kept by design, 2
createthread / threadWait RT-5G, 1 pBase Cronos, 6 single-row named
AA-syntax / DISABLE re-init refusals); AP-11 stays open by
definition (0/6,143).

### 0.47 release build record (2026-11-14, run `native-20261114T011046Z-ee5cecee`, cut from `main` @ `6e1940e`)

0.47 is the release that ships the optional code signing for the frozen and generated trainer executables (the Smart App Control handling - see the 0.47 content section below). The build was cut offline with `scripts/Build-Native.ps1`: in-build suite 5,108 OK / 36 expected skips, 0 failures - fully green at the canonical build path (identical to the main suite on the 0.47 content set), `ce_inputs: []`, `runtime_unverified` deliberately kept per gate. Source ZIP `CT2Trainer-0.47-source.zip` sha256 `436a330aeceb70a51c2fc5585085a133b25ea6f05aedcdfa25353aa9042d436d` (14,675,788 bytes) - carries the code-signing package (`code_signing.py` + `tests/test_native_code_signing.py` + the bundle footer-scan) and the SAC user docs (`usage.md` section 8, `build.md` section 3) - and portable ZIP `CT2Trainer-0.47-windows-portable.zip` sha256 `146ee9cd99a12865779ba1daff9e66fa0855be20a7a847d0bd47a513e74bc3a5` (49,879,105 bytes; the frozen `CT2Trainer-Master.exe` sha256 `a770f9689a5744a49aa26ec911437f0fcd09a05631e85edcfea92061b6658453`, 17,066,832 bytes, ships next to the converter). The build ran unsigned by default (no code-signing certificate on this machine; `build.json` `code_signing`: converter / master signed false, reason not-configured; template not signed by design) - the signed path activates with a user-supplied trusted-CA PFX, and a signed build's certificate table is re-proven before publication. Catalog state at release: unchanged at `blocked-catalog-046-regsize` 117,809 total / 117,599 supported / 12,974 headings / 104,450 actionable / 210 blocked - no table-parsing path touched; the remaining 210 blocked rows are the documented design / gate residuals (80 `BaseAddress` by design until the documented user import, 70 required symbols not defined in their table, 21 no-unique-supported-provider, 11 KeyHandlerThread WP-37 external ownership, 6 RE2 AP-08.7 custom value types, 5 trailing-token, 4 usemono > 7.5 out of parity scope, 2 + 2 relative-ancestor refusals kept by design, 2 createthread / threadWait RT-5G, 1 pBase Cronos, 6 single-row named AA-syntax / DISABLE re-init refusals); AP-11 stays open by definition (0/6,143).

### 0.46 release build record (2026-11-13, run `native-20261113T185658Z-e543af1a`, cut from `main` @ `b348184`)

0.46 is the release that ships the AA extended-register `l` alias + `dqword` size-keyword parity compatibility lane (see the 0.46 content section below). The build was cut offline with `scripts/Build-Native.ps1`: in-build suite 5,071 OK / 36 expected skips, 0 failures - fully green at the canonical build path (identical to the main suite on the 0.46 content set), `ce_inputs: []`, `runtime_unverified` deliberately kept per gate. Source ZIP `CT2Trainer-0.46-source.zip` sha256 `c49323d56d8feab0652f676d86a739fb6204cff6ddeed8e4b326e43020ee4d62` (14,661,247 bytes) - carries the register / size parity lane (`aa_program.py` + `tests/test_native_aa_register_aliases.py`) - and portable ZIP `CT2Trainer-0.46-windows-portable.zip` sha256 `1b130db71508e42b98c4127ebcec766bc79cd65aabdd563ed59d4b058bfc9fe9` (49,857,331 bytes; the frozen `CT2Trainer-Master.exe` sha256 `18306034231d6632ba15f4f23f62e611dd2c9b73e14db634d99f6cdccb7e8857`, 17,069,499 bytes, ships next to the converter). Catalog state at release: `blocked-catalog-046-regsize` 117,809 total / 117,599 supported / 12,974 headings / 104,450 actionable / 210 blocked (net -11 vs `blocked-catalog-lane-b`: exactly 11 rows unblocked - the 9 direct register / size rows (DS2 `r13l`, HellPie / RAGE2 / Sinking City `r15l`, SOTTR `r8l` + `r11l`, YakuzaLikeADragon `r9l`, Fallout4 + SOTTR `dqword`) plus 2 provider cascades (Fallout4 record 1057 `fZoomIntevalMultiplier`, SOTTR record 15385 `dMinHealth`, whose symbol providers are the two now-supported dqword records); zero newly blocked, zero reason changes, the other 147 tables byte-identical). The remaining 210 blocked rows are the documented design / gate residuals (80 `BaseAddress` by design until the documented user import, 70 required symbols not defined in their table, 21 no-unique-supported-provider, 11 KeyHandlerThread WP-37 external ownership, 6 RE2 AP-08.7 custom value types, 5 trailing-token, 4 usemono > 7.5 out of parity scope, 2 + 2 relative-ancestor refusals kept by design, 2 createthread / threadWait RT-5G, 1 pBase Cronos, 6 single-row named AA-syntax / DISABLE re-init refusals - the 79 required-symbol rows drop to 70 with the 9 direct rows unblocked, and the 23 no-unique-provider rows drop to 21 with the 2 cascades resolved); AP-11 stays open by definition (0/6,143).

### 0.45 release build record (2026-11-13, run `native-20261113T144426Z-572d5b30`, cut from `main` @ `58d6c8f`)

0.45 is the release that ships the per-session hotkey switch (MT-34, the WeMod QoL adopted from the 0.43 candidate list) + the trainer-tick-sound field fix (see the 0.45 content section below). The build was cut offline with `scripts/Build-Native.ps1`: in-build suite 5,062 OK / 36 expected skips, 0 failures - fully green at the canonical build path (identical to the main suite on the 0.45 content set), `ce_inputs: []`, `runtime_unverified` deliberately kept per gate. Source ZIP `CT2Trainer-0.45-source.zip` sha256 `3bdd783359623d273de15e90f4f0acc524d3ecbda64f925c3cf59de9d4e27416` (14,657,388 bytes) - carries MT-34 (`engine.py` + `ui.py` + `tests/test_native_hotkey_session_switch.py`) and the trainer-tick-sound field fix (`trainer_sounds.py` + `tests/test_native_trainer_sounds.py`) - and portable ZIP `CT2Trainer-0.45-windows-portable.zip` sha256 `58bac73098b219e3049668b55877e8a3e4fd758e6e1917b058da128e416eb4e2` (49,854,120 bytes; the frozen `CT2Trainer-Master.exe` sha256 `f882add64b2fc0f9d66cb88ed2142684e71736de326b28f72ddb007186aa2d05`, 17,069,125 bytes, ships next to the converter). Catalog state at release: zero delta at `blocked-catalog-lane-b` 117,809 total / 117,588 supported / 12,974 headings / 104,439 actionable / 221 blocked - MT-34 and the sound fix touch no table-parsing path, so the catalog is unchanged; the remaining 221 blocked rows are the documented design / gate residuals (80 `BaseAddress` by design until the documented user import, 79 required symbols not defined in their table, 23 no-unique-supported-provider, 11 KeyHandlerThread WP-37 external ownership, 6 RE2 AP-08.7 custom value types, 5 trailing-token, 4 usemono > 7.5 out of parity scope, 2 + 2 relative-ancestor refusals kept by design, 2 createthread / threadWait RT-5G, 1 pBase Cronos, 6 single-row named AA-syntax / DISABLE re-init refusals); AP-11 stays open by definition (0/6,143).

### 0.44 release build record (2026-11-13, run `native-20261112T233337Z-1dc678c6`, cut from `main` @ `ab11893`)

0.44 is the release that ships the deferred compatibility-lane cycle against the 537-blocked post-0.43 census - all three lead cases (Lane C class-d `BaseAddress` import proof, Lane A dynamic Lua symbol registration, Lane B nested relative-address staging; see the three Lane sections above). The build was cut offline with `scripts/Build-Native.ps1`: in-build suite 5,049 OK / 36 expected skips, 0 failures - fully green at the canonical build path (identical to the main suite after the Lane B merge), `ce_inputs: []`, `runtime_unverified` deliberately kept per gate. Source ZIP `CT2Trainer-0.44-source.zip` sha256 `026886a700282a56c40568f30d2a4ebc57d6390a59cd59c42fd3f7f5dc8d49ff` (14,648,668 bytes) - carries the deferred compatibility-lane cycle (Lane C `tests/test_native_baseaddress_import.py`, Lane A `lua_program.py` + `lua_symbol_providers.py` + `tests/test_native_lua_define_providers.py` + `tests/test_native_lua_name_list_providers.py`, Lane B `compiler.py` + `engine.py` + `tests/test_native_staged_pointer_chain.py`) - and portable ZIP `CT2Trainer-0.44-windows-portable.zip` sha256 `656bf7106fd86a5a21532cf476b91f82cfafe2287ef5bf3d3ba41b6d2d9d6f36` (49,885,729 bytes; the frozen `CT2Trainer-Master.exe` sha256 `02e4731ef30ce320f71594f37cb176402be64849a90656c785d474dbc50d6112`, 17,084,284 bytes, ships next to the converter). Catalog state at release: `blocked-catalog-lane-b` 117,809 total / 117,588 supported / 12,974 headings / 104,439 actionable / 221 blocked (net -316 vs `blocked-catalog-043-tgc`: 182 + 134 unblocked, zero newly blocked, zero reason changes; exactly the 4 lane tables changed, the other 147 byte-identical). The remaining 221 blocked rows are the documented design / gate residuals (80 `BaseAddress` by design until the documented user import, 79 required symbols not defined in their table, 23 no-unique-supported-provider, 11 KeyHandlerThread WP-37 external ownership, 6 RE2 AP-08.7 custom value types, 5 trailing-token, 4 usemono > 7.5 out of parity scope, 2 + 2 relative-ancestor refusals kept by design, 2 createthread / threadWait RT-5G, 1 pBase Cronos, 6 single-row named AA-syntax / DISABLE re-init refusals); AP-11 stays open by definition (0/6,143).

### 0.52 content: the owned luacall binding + the
Windows scan-fixture lane (2026-11-15, root-direct on
`main`, content commit `26e6ebc`)

0.52 ships the owned luacall binding - the production
`luacall_binding_factory` behind the engine's
`_require_luacall_binding` gate - closing the open luacall
gate for the two reviewed nth-AOB helper names, plus the
Windows scan-fixture lane (the fixture re-pin and the owned
process/nth scan gate verified in the source runtime; the
frozen scan gate re-ran at the 0.52 build cut, record
above).

- **`src/ct2trainer/native/luacall_binding.py`** - the
  new owned binding module: `OwnedNthAobPort` is a real,
  callable, unit-tested AOB port on the engine's
  attached target memory - module-bounded through
  `memory.module` (an unknown module keeps the named
  `OSError` refusal), 1-based occurrence selection,
  wildcard-tolerant pattern, the identity captured at
  call time as the expected identity (a restarted or
  unprovable target is refused before any address is
  returned), a bounded read-only pass - a scan never
  writes target memory (`memory.scan_matches(pattern,
  start=base, end=base+size, max_results=65536)`); no
  attached memory is the named `NthAOBError` refusal.
  `OwnedLuaCallBinding` covers exactly the two reviewed
  helper names (`lua_aobscan` / `ct2trainerNthAOB`,
  `aa_luacall.AOB_FUNCTIONS`; both spellings satisfy
  `validate_luacall_binding`'s exact name + line check)
  with the stable `aob_port`.
  `owned_luacall_binding_factory` returns a fresh owned
  binding per call; the binding and its port are
  stateless (the port reads the engine's attached
  memory at call time).
- **The engine gate** (`engine._require_luacall_binding`):
  the contract is unchanged - the compiler embeds the
  static luaCall plan; before the record's Lua may run
  the gate proves factory -> binding ->
  `validate_luacall_binding` coverage; without a factory
  the record is refused visibly with
  `no luacall binding factory` before any allocation or
  write (the fail-closed default stays, mirroring the
  clock binding); a plan naming any other Lua function
  stays refused by exact name - the owned route proves
  the reviewed helper names only, and the generic
  table-Lua route remains open (AP-11).
- **Wiring at the construction sites only** - the
  standalone trainer (`ui.py`), the Master trainer
  (`master_trainer/master_ui.py`) and the owned scan
  gate (`scan_probe.py`, both engine constructions).
- **`scan_probe.py` re-pin** - the pre-0.51 fixture
  repin build had been cleaned, so the scan fixture was
  rebuilt from the unchanged source (`scan_target.c`
  sha256
  `4c939ab3c42aeea7eb2211253af8f7bbb374646afd12d744d06685bb7b72808f`,
  single git commit `b6c48cc`; the CT unchanged at
  sha256
  `440a5bf3fdaaae5e2756eed16f8728efd3c65c7c40084e2a0685f2e2c83366db`)
  with the same MSVC `cl` 19.44.35229 (BuildTools 2022,
  `/W4 /WX /Od /TC`, `/INCREMENTAL:NO`) into run
  `native-scan-fixture-20261115T043627Z-cfea6da9`;
  `TARGET_SHA256` re-pinned to the fresh x64
  `e54b12801564aed37ad9ee3ed3283459e53f9f69ee8042af73730fc0784c5315`
  / x86
  `d66756a12c741caf163823a26643bce5c0a0369c8b689fc00f0a3f52fa8a626e`
  (documented re-pin practice; hashes verified against
  the fresh EXEs).
- **Tests** - `tests/test_native_luacall_binding.py`
  (13 tests): the port (occurrence 1/2/3 over the
  module-bounded addresses 0x1040 / 0x1060 / 0x1080,
  module-bounds pin, wildcard, missing-occurrence
  refusal, identity/liveness-change refusal via
  `after_scan`, unknown-module `OSError` propagation,
  no-attached-memory refusal); the binding (exact name
  coverage `frozenset(AOB_FUNCTIONS)`, stable port,
  both spellings satisfy the gate, a generic name
  refused by exact name + line, a fresh factory per
  call); the engine end-to-end route through the
  production factory (the activation journals address /
  bytes / `match_count` into `nth_aob_results` + the
  receipt symbols; the disable provably uses the
  captured address with zero rescans after an earlier
  new occurrence is added; the generic record is
  refused by exact name).

Full main suite on `main` after the content commit:
**5,197 OK / 36 expected skips, 0 failures** (5,184
from the 0.51 content + 13 new binding tests). Catalog
remeasure `blocked-catalog-luacall-binding` (3-chunk
static audit, all 151 reference tables,
`lua_executed=false`, `remote_writes=false`,
`runtime_verified=false`; chunk totals 49,233 /
67,471 / 1,105): 117,809 total / 117,616 supported /
12,974 headings / 104,467 actionable / 193 blocked -
zero delta vs `blocked-catalog-051-residual` (the
binding + wiring touch no table-parsing path).

The scan-gate runtime evidence (x64 + x86, 8/8 checks
each, source runtime; the first run failed the open
luacall gate fail-closed with `no luacall binding
factory`) is recorded in the "Windows scan fixture
runtime evidence" section above, in
`tests/windows/scan_fixture/README.md` ("Verified scan
gate (2026-11-15, source runtime)") and in
`documentation/native-verification.md`.

### 0.51 content: the post-0.50 residual-census
ratification lane (tests only, zero catalog delta)
(2026-11-15, root-direct on `main`, content commit
`35542f4`)

0.51 pins the five remaining unrated residual classes of
the 193-row catalog census
(`blocked-catalog-050-provider21`) as blocked by design -
every other residual row is already covered by a
documented gate or by a 0.44-0.50 ratification lane.
`tests/test_native_residual_ratification.py` (13 tests,
6 clusters, synthetic fixtures mirroring the real-table
shapes, no real-table path references) pins, per
cluster, the exact block reason as measured in the
census + the counter-proof that the rows resolve once
the documented condition is met (no hidden second gate).

- **DS2 `KeyHandlerThread` x11** (87498 / 87500 / 87502 /
  87507 / 87508 / 87509 / 87510 / 87511 / 87513 / 87514 /
  87516): every record allocates the SAME symbol name
  `KeyHandlerThread` through a Lua-generated
  `alloc(KeyHandlerThread, 0x1000, process)` line
  (`process` is the CE module-name Lua global,
  ProcessHandlerUnit.pas L186-189) and registers /
  releases it in the static `{$asm}` envelope; the
  static program never lists the Lua-generated
  allocation, so each record's own `dealloc` drops to
  `unowned_cleanup_dropped` in the first pass, and the
  0.42 cleanup-parity re-check then finds the name
  live-registered by every other supported record and
  re-blocks each record with the prefixed WP-37 handover
  refusal, owner = first other entry in entry order
  (the mutual 87498 <-> 87500 attribution of the
  census). CE 7.5 breaks the same way at runtime - the
  later record's `registersymbol` overwrites the shared
  name, so the earlier record's disable-phase
  `dealloc` frees the later record's live thread block:
  the table is a one-record-at-a-time test harness, and
  the static model cannot prove multi-activation
  safety. Counter-proofs: a single record stays
  supported (its own release is an in-program cleanup)
  and per-record unique alloc names resolve every
  record.
- **AtomicHeart-Win64-Shipping 73 "Unlimited Energy":**
  the DISABLE line
  `unregistersymbol(energyBkp)dealloc(newmem)` glues a
  second directive onto the first: CE 7.5 consumes the
  whole line at the first directive (the
  unregistersymbol handler, autoassembler.pas
  L2492-2525) and silently discards the glued dealloc
  (a leaked block; the record works), while CT2Trainer
  keeps the named parse refusal because teaching the
  parser to swallow trailing directive content would
  mask real authoring errors. Counter-proof: the same
  record with the directives on separate lines.
- **P3R-v4 229 "No money lost weapon/crane?":**
  `reassemble(moneylost_gain+4,5)` - CE 7.5 reassemble
  is single-argument (autoassembler.pas L2413-2452;
  rsWrongSyntaxReAssemble "Wrong syntax.
  Reassemble(address)", L113), so the trailing `,5`
  breaks the address expression even in CE.
  Counter-proof: the single-argument form.
- **Cyberpunk2077 159 "Find Name":** `assert(true)` - CE
  7.5 assert requires the two-argument
  `assert(address, bytestring)` form (autoassembler.pas
  L2023-2030) and raises
  rsWrongSyntaxASSERTAddress1122335566 for the comma-less
  line; the record is a debug helper whose Lua lookup
  runs first and whose assert then fails - broken in CE
  as well. Counter-proof: the two-argument form.
- **TheSinkingCity Remastered 258084 "Fast Travel":** the
  DISABLE phase writes `bFastTravel: db 0` to the
  record's own ENABLE
  `globalalloc(bFastTravel,1,$process)` with changed
  bytes: in CE the global persists session-lifetime and
  the line is a plain data write (the record works),
  while CT2Trainer's O19 shared-global contract (RT-4.5,
  `global_alloc.py` - a direct global cursor on an
  initialized global in DISABLE starts a reset that
  must repeat the exact ENABLE initializer bytes: equal
  or empty = CE no-op, changed = named
  changed-reinitialization refusal) deliberately fails
  closed because the engine's global-pool lifecycle and
  recovery journal do not journal a changed
  re-initialization. Counter-proof: repeating the exact
  ENABLE initializer.
- **Little Kitty, Big City 1 / 2:** the `usemono()`
  directive on the first static envelope line targets a
  Cheat Engine newer than 7.5 - out of parity scope by
  design, here in the Static AA envelope prefix form
  (the plain form is pinned by the 0.50 ForgottonAnne
  cluster). Counter-proof: the record without the
  directive.

Full main suite on `main` after the content commit:
**5,184 OK / 36 expected skips, 0 failures** (5,171
from the 0.50 content + 13 new ratification tests).
Catalog remeasure `blocked-catalog-051-residual`:
117,809 total / 117,616 supported / 12,974 headings /
104,467 actionable / 193 blocked - zero delta vs
`blocked-catalog-050-provider21` (record-level diff per
table: zero count diffs, zero newly blocked, zero
unblocked, zero reason changes, all 151 tables
byte-identical).

### 0.50 content: the Provider-21 parity lane (CE 7.5
comment-to-EOF + shared-globalalloc keep-first parity +
the 17-row ratification) (2026-11-14, root-direct on
`main`, content commit `4f747ce`)

0.50 ships the two CE 7.5 source parity fixes + the
tests-only ratification of the by-design rows of the
21-row "no unique supported provider" census of the
post-0.49 catalog.

- **Fix 1 (comment-to-EOF parity):** an unterminated
  `{ ... }` or `/* ... */` block comment is stripped
  silently to the end of the source in
  `aa_program._clean_source` and `aa._without_comments` -
  CE `removecomments` (read-only reference:
  autoassembler.pas L732-798) keeps the comment state to
  the end of the text and has no error path; the
  quoted-string-without-closing-quote refusal stays
  named; a comment that swallows a section marker removes
  that section, so the section contract refuses the
  stripped program with its own named reason ("Both
  ENABLE and DISABLE sections are required."). Unblocks
  the SonicFrontiers 1337230409 "Pin Ball" provider
  (valid program + trailing unterminated brace comment)
  and its two `pPinBall` dependents (1337230410 "Score" /
  1337230411 "Lives").
- **Fix 2 (shared-globalalloc parity):** a compatible
  duplicate provider set (every declarer allocates the
  same shared global with the same size and flags, the
  `global_alloc.shared_provider_compatible` contract)
  now collapses keep-first in `compiler._dependencies`
  instead of refusing the dependents as ambiguously
  provided - CE `globalalloc` (read-only reference:
  autoassembler.pas L2103-2148) calls the symbol
  lookup-first `SetUserdefinedSymbolAllocSize`
  (symbolhandler.pas L3713+) and reuses the existing
  same-process allocation by name, and
  `GlobalPool.acquire` keeps the same name-keyed,
  exact-flag contract, so every compatible declarer
  resolves to the identical address regardless of
  activation order; the keep-first scope
  (`provider_alternatives`) now covers the compatible
  sets as well, so the RT-4.2 (R3) fallback reaches them
  too - when the kept (document-first) declarer is
  itself blocked, the dependent hands its requirement to
  the first still-supported alternative declarer, which
  is runtime-equivalent because the pool reuses the
  global by name; the "Unselected symbol provider
  conflicts with the selected shared global" branch
  stays reachable only for full sets the compatibility
  check rejects. Unblocks the two Cyberpunk2077
  `weaponPtr` dependents (380 "Item Level 1" / 381
  "Item Level 2") - the two rows RT-4.1 had documented
  as the "pinned shared-global contract" regressions.
- **Ratification (tests only):**
  `tests/test_native_provider21_ratification.py` (14
  tests, 7 clusters, synthetic fixtures mirroring the
  real-table shapes) pins the 17 remaining rows as
  blocked by design - per cluster: the provider's exact
  block reason, the dependents' exact generic refusal,
  and the counter-proof that the rows resolve once the
  documented provider condition is met (no hidden second
  gate): Cronos `gun` x3 (the provider releases the
  externally owned `pBase` - the WP-37 named handover),
  Cyberpunk `healthPtr` x4 (the table's own
  `aobscanmodule(..., $proces, ...)` typo - CE fails the
  same row: `getmodulebyname` misses, the
  `getAddressFromName` fallback misses, the aobscanmodule
  handler aborts with rsAAModuleNotFound,
  autoassembler.pas L1073-1145, no `$proces` special case
  anywhere in CE), DS2 `KeyHandlerThread` x3 (the Lua
  providers' static AA envelope releases the externally
  owned symbol - the prefixed handover), DS2
  `freecam_enabled` (the provider references the
  nowhere-registered `g_Instance` - the actionable
  per-symbol report), DS2
  `InventoryItemProperties_call_dest` (bare call target
  in the table source only - the generic wording, not
  the missing-definition report), ForgottonAnne usemono
  x3 (out of parity scope by design: targets a CE newer
  than 7.5), RiftApart `HeroHealthVFTable` x2 (rows 1031 /
  1032, provider 1030 "Modify Damage Packet" - the
  provider's registration lives in an encoded embedded-
  Lua block with a `createThread` entry point, out of
  scope by design, RT-5G; the documented static-import
  remedy is the counter-proof).
- **Re-pins:** the O25 named-refusal pin (4 -> 5, incl.
  the new comment-to-EOF pins) in
  `tests/test_native_aa_named_refusals.py`, the
  data-dialect pin in `tests/test_native_aa_literals.py`,
  the rt42 keep-first pins (21 -> 22, incl. the new
  compatible-set fallback pin) in
  `tests/test_native_rt42_runtime_provider.py`, and the
  two in-place parity re-pins (the trailing unterminated
  C-comment inertness in `tests/test_native_assembler.py`,
  the compatible-declarer keep-first binding in
  `tests/test_native_global_engine.py`).
- The RT-4.1 ledger note that documented Cyberpunk2077
  380/381 as the "pinned shared-global contract"
  regressions is superseded by this 0.50 refinement (the
  append note is recorded next to it); the note's
  accidental-resolution analysis stays accurate as
  history.
- **Catalog:** remeasure `blocked-catalog-050-provider21`
  - 117,809 total / 117,616 supported / 12,974 headings
  / 104,467 actionable / 193 blocked (net -5 vs
  `blocked-catalog-049-variable`: exactly the 5 rows
  above unblocked, zero newly blocked, zero reason
  changes, the other 148 tables byte-identical; record-
  level diff verified per table).
- Full main suite 5,171 OK / 36 expected skips
  (5,155 + 16). VERSION 0.49 -> 0.50 with the content
  change.

### 0.49 content: FO4 "Player Editor" shape-3 dynamic-
variable Lua symbol provider + the remaining class-d user-
symbol import ratification (2026-11-14, root-direct on
`main`, content commit `20c63c1`)

0.49 ships the shape-3 dynamic-variable symbol provider
(the last of the embedded-Lua symbol provider shapes
against the reference tables) + the tests-only class-d
user-symbol import ratification.

- **Shape 3 (the FO4 "Player Editor" lead case):** a
  record's `{$lua}` walks a runtime table and registers
  each entry under its name through a variable that
  ranges over a flat literal string array - the exact
  lead-case shape (`local pointers =
  {"str","per","end","cha","int","agi","luck","xp"}`,
  `local ptr = pointers[id]`,
  `unregisterSymbol(ptr)` / `registerSymbol(ptr, i + 4,
  true)`). The bounded static derivation in
  `lua_symbol_providers.extract_lua_symbol_providers`
  (flat string arrays only, string constants only, the
  exact `local var = ARRAY[i]` single-index binding with a
  variable index, one binding per variable, one array
  definition per name, same part) makes the array's
  string constants the record's staged provides. The
  lead case's table re-keying (`ARRAY[k] = v`) changes no
  value and is ignored. Out of bound (unproven,
  dependents keep the named missing-provider block): row
  tables, numeric or identifier cells, constant indices
  (the full array would over-prove), double-index tails
  (the shape-2 indirect form), re-bound variables,
  unbound arrays, non-local bindings, call arguments,
  more than MAX_PROVIDERS derived names - every shape
  pinned. Registration evidence is collected from the
  preamble + enable lua parts (the logic may live in
  preamble-defined functions, shape-2 precedent);
  release evidence from the disable-phase lua parts only
  - an enable-phase `unregisterSymbol(var)` next to the
  registration is the re-entrance guard
  (unregister-before-register), not a deactivation
  release (the literal-shape release phasing). The
  strict-pair / one-shot adoption rule and the
  MAX_PROVIDERS valve are unchanged: the derived names
  join the same sets; the WP-56 first-letter spellings
  count as the same call.
- **Tests:** +15 in
  `tests/test_native_lua_variable_symbol_providers.py`
  (the FO4-shape one-shot + re-entrance-guard pin, the
  strict-pair, all 9 out-of-bound shapes, the
  MAX_PROVIDERS valve, the WP-56 spelling, forged
  `provides` refused by both validators; engine:
  byte-exact activation through the hosted Lua surface +
  the scan-miss fail-closed named "did not confirm its
  declared symbol exports" refusal with no target
  writes). Catalog remeasure
  `blocked-catalog-049-variable`: 117,809 total /
  117,611 supported / 12,974 headings / 104,462
  actionable / 198 blocked (net -8 vs
  `blocked-catalog-048-trailing`: exactly the 8
  Fallout4 "Player Editor" stat rows unblocked
  (Fallout4.CT ids 946-952 + 956), zero newly blocked,
  zero reason changes, the other 150 tables
  byte-identical).
- **Class-d import ratification (tests only):** the 17
  residual class-d value-symbol rows of the post-0.48
  census (roadmap class d: "probed: no Delphi handling -
  user/Lua symbol") are proven against the documented
  import path on synthetic shapes mirroring the real
  tables (6 x `g_GameLibSystemAssets` HorizonForbiddenWest
  - the [ Pointers/Structures ] heading chain, the
  +0 / +0+80 / +0+88 leaves; 5 x `HeroSystem` RiftApart -
  the HeroSystem -> HeroLocal -> HeroHealth /
  HeroTimeScaleManager / HeroXPManager heading chain,
  the branch rows' 2-hop offset lists flattened into
  single expressions by the compiler; 3 x `pGrav`
  YLILWin64 - the bare offset-list row, the nested
  expression row `[[pGrav]+20]+18` and the one-
  dereference row `[pGrav]+10`; 2 x
  `MapLastLeftClickCoordinates_Pointer` AtomicHeart
  v1.2 - the `[symbol]`-dereference heading chain; and
  the one Kena module-qualified operand
  `Kena-Win64-Shipping.UResourcesComponent::FreeResources`,
  whose dependency walk names three symbol parts
  (FreeResources, Kena, Win64 - importing all three
  unblocks the row, the full managed name as a single
  user symbol does NOT cover the decomposition, the
  progressive remedy names the next missing part each
  time, probed against the real table)). Every row
  blocked with the exact named class-d message while the
  symbol is undefined, fully supported (and NOT staged -
  the UDS address is static) once the
  `<UserdefinedSymbols>` entries exist, free of record
  dependencies (the WP-46 UDS zero-candidate fallback in
  `compiler._dependencies`), resolved byte-exactly
  through the engine (the flattened expression chains
  and the offset-list `resolve_pointer` path). The 2
  HeroHealthVFTable rows of RiftApart (921 / 1030) stay
  out of scope: their registration lives in an encoded
  embedded-Lua block (`loadTableFiles` -> `findTableFile`,
  Ascii85 `<Files>`) with a `createThread` entry point,
  not a static symbol import. +13 tests in
  `tests/test_native_user_symbol_import_remaining.py`.
  Full main suite 5,155 OK / 36 expected skips
  (5,127 + 28). VERSION 0.48 -> 0.49 with the content
  change.

### 0.48 content: CE 7.5 trailing-offset parity (2026-11-14,
root-direct on `main`, content commit `5d467dc`)

0.48 ships the compatibility lane against the 210-row
post-0.47 catalog census: the five "Unexpected trailing
address expression tokens." rows.

- **Census:** the four value-record addresses `[mats]20` /
  `[mats]28` of qt-ds-1 and qt-ds-2 (records 130674 + 130675 in
  each, next to their supported `[mats]` / `[mats]+8` /
  `[mats]+10` / `[mats]+18` siblings) plus the
  raymanlegends_dvt `Made by` string address (record 4).
- **CE evidence (read-only reference):** `TSymhandler.tokenize`
  (symbolhandler.pas L3073-3140) splits `[mats]20` into the
  tokens `[`, `mats`, `]`, `20`; the `]` pointer dereference
  (L5516-5553) resolves the bracket range and replaces it with
  the dereferenced hex value; the arithmetic accumulation
  (L5603-5655) computes each remaining non-operator token with
  `StrToQWordEx('$'+token)` and adds it (`+` is the default
  operation) - CE reads `[mats]20` as `[mats]+0x20` (hex
  default), while `[mats]0x20` / `[mats]$20` / `[mats]#42`
  fail the arithmetic and `[a](b)` enters CE's record-by-
  description lookup path (L5461-5494).
- **Fix:** the bounded grammar extension in
  `address_expression.parse_expression` gives one value atom
  directly after a `]` token an implicit `+` operand - unless
  it is an explicit operator (`+` `-` `*` `/`), a closing or
  repeating bracket, a `(`, or a 0x/$/#-prefixed number; a
  `[` after `]` is included (CE resolves both dereferences and
  adds their values). Byte stability: no supported expression
  can contain `]` followed by a value atom, so every supported
  address parses byte-identically - only expressions that failed
  to parse before change shape. Documented clean-room
  extension: `[[mats]20]` parses as the regular `[[mats]+20]`
  (CE's nested digit-merge concatenates the hex digits); the
  rayman `Made by` two-atom shape (no closing bracket) stays
  refused by design - authoring junk CE also fails.
- **Tests:** +19 in `tests/test_native_trailing_offsets.py`
  (AST identity with the explicit-plus form, the CE hex
  default, byte-exact deref+offset resolution against a fake
  pointer memory, the synthetic qt-ds plan shape -
  `alloc(mats,8,...)` + `registersymbol(mats)` + the
  trailing-offset records - fully supported with the symbol
  requirement, and every refused shape pinned with the exact
  named reason). Full main suite 5,127 OK / 36 expected
  skips (5,108 + 19). Catalog remeasure
  `blocked-catalog-048-trailing`: 117,809 total / 117,603
  supported / 12,974 headings / 104,454 actionable / 206
  blocked (net -4 vs the 0.47 baseline: exactly the four
  qt-ds rows unblocked, zero newly blocked, zero reason
  changes, the other 149 tables byte-identical; the rayman
  row stays blocked by design). VERSION 0.47 -> 0.48 with
  the content change.

### 0.47 content: optional code signing for the frozen and
generated trainer executables (2026-11-14, root-direct on `main`)

0.47 ships the Smart App Control handling for the frozen and
generated trainer executables (the field block observed
2026-11-14 on the 0.46 trainer): Smart App Control (Windows
Security) refuses unsigned binaries by their binary hash,
offers no per-app "allow" option, and on Windows 11 turning
it off is a one-way switch - the durable fix is an
Authenticode signature from a code-signing certificate
issued by a trusted public CA (OV or EV; a self-signed
certificate does not clear Smart App Control).

- **Layer:** the new pure `code_signing.py` layer,
  configured through environment variables only (never
  persisted): `CT2TRAINER_SIGN_PFX` (the PFX certificate
  store file), `CT2TRAINER_SIGN_PFX_PASSWORD`, optional
  `CT2TRAINER_SIGNTOOL` (explicit signtool.exe, default
  discovery under the Windows SDK bin roots, highest
  version wins) and `CT2TRAINER_SIGN_TIMESTAMP_URL`
  (default `http://timestamp.digicert.com`).
- **Wiring:** `tools/native_build.py` signs
  `CT2Trainer-Converter.exe` and `CT2Trainer-Master.exe`
  after freezing (the template stub is deliberately NOT
  signed: it is never run directly, and a certificate table
  after its `CT2BASE1` trailer would break the converter's
  template check) and reports the per-EXE signing facts in
  `build.json` under `code_signing`; `bundle.build_trainer`
  signs every generated trainer before publication (the
  `sign` keyword is the injectable test seam, defaulting to
  the environment-driven `sign_if_configured`), and the
  trainer `.build.json` gains the `signed` flag.
- **Proof:** signing is signtool `sign /v /f <pfx>
  [/p <pwd>] /fd SHA256 [/tr <url> /td SHA256] <path>`
  (bounded 300 s timeout, stdout captured), and after a
  reported success the certificate table of the PE is
  re-proven by the pure `certificate_table`
  security-directory walk (WIN_CERTIFICATE revision 0x0200,
  certificate type 0x0001, declared length equal to the
  security directory size) - so a signed file is never
  shipped unproven.
- **Fail-closed:** the named `SigningRefusal` codes
  `sign-not-win32`, `sign-signtool-unavailable`,
  `sign-certificate-missing`, `sign-failed`,
  `sign-verification-failed` - a configured signing that
  fails refuses the build / the trainer generation, it
  never ships an unsigned binary. Without
  `CT2TRAINER_SIGN_PFX` nothing is signed and every
  produced byte is identical to the unsigned flow (this
  build: unsigned, reason not-configured).
- **Footer scan:** `bundle.read_embedded_plan` no longer
  assumes the footer at the end of the file: a bounded
  backwards `CT2NATV1` magic scan (tail window 1 MiB, the
  documented certificate-tail bound) where every candidate
  is proved against the plan checksum, so the plan
  survives the certificate table that signtool appends
  after the footer; a magic occurrence inside the tail
  that does not verify is skipped, never accepted, and a
  tail beyond the window is the named refusal (a
  checksum-failing candidate where no valid footer exists
  keeps the old named "checksum mismatch" refusal).
- **Tests:** +37 (new `tests/test_native_code_signing.py`
  32: config resolution, named refusals, SDK discovery,
  argv construction, the signtool seam over injected
  runners, the synthetic-PE certificate-table walk,
  sign-and-verify fail-closed; `tests/test_native_bundle.py`
  +5: certificate-tail roundtrip, fake-magic-in-tail,
  bounded-scan refusal, signing wiring + report flag).
  Full main suite 5,108 OK / 36 expected skips (5,071 +
  37). Catalog delta none - the change touches no
  table-parsing path (117,809 total / 117,599 supported /
  210 blocked unchanged). VERSION 0.46 -> 0.47 with the
  content change.

### 0.46 content: AA extended-register `l` alias + `dqword`
size-keyword parity (2026-11-13, root-direct on `main`)

0.46 ships the compatibility lane against the 221-row
post-0.44 census: the nine direct "Required symbol" rows of
the CE register / size spellings the clean-room token sets
did not admit.

- **Recognition:** CE `TSingleLineAssembler.getreg`
  (Assemblerunit.pas L3160-3167) accepts the `l` 32-bit alias
  R8L..R15L (the low-dword register); CE `dqword` is the
  128-bit operand size (the disassembler spells the 128-bit
  size `dqword ptr`). The clean-room token sets admitted
  neither, so `r8l`..`r15l` / `dqword` entered every
  program's symbol requires as undefined symbols and the nine
  corpus rows (DS2 record 25442 `r13l`, HellPie record
  328923 `r15l`, RAGE2 record 142 `r15l`, Sinking City
  record 1993 `r15l`, SOTTR records 14377 `r8l` + 15764
  `r11l`, YakuzaLikeADragon record 49847 `r9l`, Fallout4
  record 81 + SOTTR record 12615 `dqword`) blocked with the
  named "Required symbol" refusal. `r8l`..`r15l` join
  `_REGISTERS` (the extended-register suffix family gains
  `l`) and `dqword` joins `_KEYWORDS` (the size family).
- **Normalization:** the pinned NASM 3.02 assembles neither
  CE spelling (`r13l` -> "symbol `r13l` not defined",
  `dqword` -> "symbol `dqword` not defined"), so the NASM
  source generation normalizes through the new bounded
  `_CE_TO_NASM_SPELLING` table: `rXl` -> `rXd` (the 32-bit
  form NASM spells with `d`) and `dqword` -> `oword` (the
  same 128-bit size CE's `xmmword` already maps to). The
  existing `xmmword` / `ymmword` / `zmmword` rewrites are
  folded into the same table.
- **Byte proof:** through the pinned NASM, `mov r13l, eax`
  assembles byte-identically to `mov r13d, eax` (`41 89
  C5`, the REX.B low-dword encoding) and `movdqu dqword
  [rsp], xmm0` to `movdqu oword [rsp], xmm0` (`F3 0F 7F
  04 24`) - the bytes CE's `getreg` would produce. +9 tests
  in `tests/test_native_aa_register_aliases.py`
  (recognition, normalization, symbol-requirement,
  byte-identity).
- **Catalog:** remeasure `blocked-catalog-046-regsize`
  117,809 total / 117,599 supported / 12,974 headings /
  104,450 actionable / 210 blocked (net -11 vs
  `blocked-catalog-lane-b`: the 9 direct rows plus 2
  provider cascades - Fallout4 record 1057
  (`fZoomIntevalMultiplier`) and SOTTR record 15385
  (`dMinHealth`), whose symbol providers are the two
  now-supported dqword records; zero newly blocked, zero
  reason changes, the other 147 tables byte-identical).
  VERSION 0.45 -> 0.46 with the content change.

### 0.45 content: per-session hotkey switch (MT-34) + the
trainer-tick-sound field fix (2026-11-13, root-direct on `main`)

0.45 ships the per-session hotkey management adopted from the 0.43
candidate list (MT-34) and the trainer-tick-sound field fix.

- **MT-34 Per-session hotkey management:** the trainer header gains
  one control, "Hotkeys: on/off", in every trainer (standalone +
  Master - no header byte-identity test exists, same treatment as
  "Re-attach").  The engine carries the new session flag
  `session_hotkeys_enabled` (default True; a fresh engine starts on;
  never persisted - session-scoped by design).  The new public
  `set_session_hotkeys(enabled)` flips the flag, logs the
  `hotkeys-session-switched` debug event, and reconciles through the
  existing `_hotkey_sync`: "off" forces the published-binding live
  set empty, so every model binding is unregistered from the
  controller AND its OS mirror released from the bridge (the existing
  disable path - nothing new is published while off); "on"
  re-publishes the table-declared hotkeys of the live records in
  activation order (the table's defaults - there is no per-record
  override surface, so disable-all and reset-to-defaults converge on
  one switch).  The plan-level bindings are never mutated, the
  ordinary toggle / dispatch paths are unaffected while off (an
  activation still applies its memory effect; it simply publishes no
  hotkey until the switch returns), and the row hotkey display
  (`hotkey_registered_keys`) reads back the live registration state -
  with the switch off every row shows unregistered, which is the
  intended signal.  The UI handler `_toggle_session_hotkeys` (ui.py)
  flips the engine flag and mirrors the label; the poll tick keeps
  the label in sync with the engine state (the `detach_btn` pattern).
- **The trainer-tick-sound field fix (2026-11-13):** the 0.24 tick
  sounds (on / off / attach) were silently dead in the field -
  verified on this machine (Python 3.15): the stdlib
  `winsound.PlaySound` wrapper raises
  `RuntimeError("Cannot play asynchronously from memory")` for
  `SND_MEMORY | SND_ASYNC`, so every `play_sound` call was swallowed
  by the never-raises guard and returned "refused: audio
  unavailable" (the UI ignored the result - total silence, manual
  toggles, group toggles, hotkey toggles AND the attach tick alike).
  `trainer_sounds.py` now mirrors the CE 7.5 reference behavior
  (RCDATA ticks played asynchronously from memory) clean-room: bind
  `winmm.PlaySoundW` directly via ctypes - the house attribute-access
  pattern (explicit `argtypes` / `restype`, `use_last_error`, guarded
  like `hotkey_bridge`; the Python 3.15 two-arg prototype constructor
  is dead, attribute access is the working seam) - against one
  persistent `create_string_buffer` per kind (the SND_MEMORY buffer
  must outlive the async playback); named refusals "refused: winmm
  unavailable" and "refused: PlaySoundW failed (Win32 <code>)"
  (via `ctypes.get_last_error`); `clear_sound_cache()` drops the
  buffer cache too.  Live-verified: all three kinds return
  "played".
- +13 tests: new `tests/test_native_hotkey_session_switch.py` (10:
  the engine default-on / off-releases-all (model + OS mirror, named
  unbound dispatch, display rows unregistered, plan byte-untouched,
  activation state unaffected) / on-restores-table-defaults /
  activations-while-off-publish-nothing (first-wins intact on
  re-enable) / double-set-no-op / toggle-path-unaffected-while-off,
  plus the real-Tk UI: button present with the "Hotkeys: on" label,
  click flips flag + label, off/on through the control
  release/restore the baseline binding set, poll keeps the label in
  sync) and the reworked `tests/test_native_trainer_sounds.py`
  PlaybackTests (5 -> 8: the winmm seam mocked at
  `_bind_play_sound_w` - memory+async flags + persistent buffer,
  the Win32-code named refusal, the unavailable-winmm refusal, and a
  live winmm smoke that accepts "played" or a named refusal, never
  a raise).  Full main suite 5,062 OK / 36 expected skips
  (5,049 + 13).  Catalog unchanged: MT-34 and the sound fix touch no
  table-parsing path (`blocked-catalog-lane-b` stands: 117,809 total
  / 117,588 supported / 221 blocked); the MT-9 gate re-checks each
  table independently at load time.  VERSION 0.44 -> 0.45 with the
  changelog entry + `__version__` package constant sync in the same
  change (guarded by `test_version_matches_root_version_file`).

### 0.42 content: CE 7.5 cleanup parity + the API-export registry extension (2026-11-11, root-direct on `main`)

0.42 ships the two remaining bounded compatibility classes of the
805-row root-cause census - the second wave of the CE 7.5 parity
program.

- **The CE 7.5 cleanup parity (B):** a disable-phase cleanup name
  that NO program owns is a silent no-op in CE 7.5
  (`autoassembler.pas` L2492-2525 `unregistersymbol` appends it to
  the deletion list without an ownership check; L2625-2669 `dealloc`
  searches only this program's allocation set, read-only reference).
  CT2Trainer now matches it: the name is dropped from the program
  node and recorded in the new program field
  `unowned_cleanup_dropped` (sorted, deduped, casefold) instead of
  refusing the program, and the record stays supported. A name
  live-registered by another supported record keeps the WP-37
  handover refusal - the owning record releases that symbol exactly
  once on its own deactivation, so a second release from a foreign
  program is a real cross-record hazard, not a CE no-op. Because the
  first-pass entry compile runs without the table-wide ownership
  context, the drop is only provisional there: a plan-level
  re-check (after the Wave B1 loop) re-blocks a
  first-pass-supported record when one of its dropped names is (a) a
  WP-37 handover name (record-Lua registerSymbol/unregisterSymbol
  pairs or allocation-only programs - the owner may be the record
  itself) or (b) in any other supported record's entry-level
  `provides` - with the named single-form reason "Program may not
  unregister or deallocate the externally owned symbol X (owned by
  record N)." (the "Static AA envelope: " prefix kept for envelope
  records); the old Wave B1 doubled-composite reasons no longer
  occur.
- **The API-export registry extension (C):** the bounded Windows API
  export registry (RT-4.2 R7) gains `sleep` (kernel32.dll) and
  `showwindow` (user32.dll) - the corpus thread idioms
  (HorizonForbiddenWest records `mov rcx,10 / call Sleep`;
  APlagueTaleRequiem / Resonance console-open threads `call
  ShowWindow`) now resolve with the exact `api_exports` marker, the
  same contract as the existing user32 entries (requires ==
  [export], link-time resolution against the target's live PE export
  table, named fail-closed refusal on an absent export; a bare API
  name in a value address expression keeps the classic
  unsupported-provider refusal). The CE 7.5 tree has no
  GetProcAddress/kernel32 AA handling (it resolves via the symbol
  handler over target modules); the bounded registry + link-time
  resolution is the clean-room equivalent.
- +9 tests (new `tests/test_native_aa_cleanup_parity.py`: the
  program-level no-op shapes incl. sorted/dedup + wildcard/external
  scoping + the label-only re2 trigger; the plan-level handover
  re-block + the unowned cascade unblock (the re2 12997 root shape -
  the provider stays supported and the dependent `rootsym+8`
  resolves with dependency_ids [1]); the Sleep/ShowWindow markers;
  the value-expression boundary) and 4 modules updated
  (`test_native_assembler`, `test_native_luacall_symbol_only`,
  `test_native_rt42_runtime_provider`, `test_native_lua_symbol_
  handover` - the single named reason), plus the deterministic MT-24
  race guard in `test_native_master_ui` (a queue-only stub analysis
  worker for the rescan pending-marker test - the daemon thread
  could finish the one-entry table's compile before the assertion,
  making the "..." marker racy). Full main suite 4,926 OK / 35
  expected skips (4,917 from the 0.41 content + 9 new); catalog
  remeasure `blocked-catalog-042-cleanup`: 117,809 total / 117,272
  supported / 12,974 headings / 104,123 actionable / 537 blocked
  (-268 vs `blocked-catalog-041-digit-labels` - the 3-chunk delta
  audit vs the 0.41 chunks: zero newly blocked, 268 unblocked - 26
  `Sleep` + 2 `ShowWindow` + 24 direct cleanup-ownership rows + 216
  provider cascades: the HFW `pInventoryItemResource` /
  `pAttackInfo` / `PlayerCharacter` thread cascades, the DS2
  `KeyHandlerThread` dependents, the re2 `rootsym` cascade - 12
  still-blocked rows carry the more specific named handover reason:
  DS2 `KeyHandlerThread` x10 (record 87498) + x1 (record 87500),
  `pBase` x1 (record 1337263367)); feature matrix unchanged (42/42,
  7,475/7,475 over `w4b4-case30-20261020081722Z`); AP-11 0/6,143.
  VERSION bumped to 0.42 with the changelog entry in the same
  change (incl. the `__version__` package constant sync, guarded by
  `test_version_matches_root_version_file`). The 0.42 build
  `native-20261111T044023Z-04112d15` was cut from `main` @
  `377f760` (2026-11-11): in-build suite 4,926 OK / 35 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept per
  gate; source ZIP `CT2Trainer-0.42-source.zip` sha256
  `f44d248303b302b8621e80efc7c6faff476d0f27887b729546bf42c639839415`
  (14,589,013 bytes) - carries the CE 7.5 cleanup parity fix
  (`aa_program.py` + `compiler.py` +
  `tests/test_native_aa_cleanup_parity.py`) and the API-export
  registry extension - and portable ZIP
  `CT2Trainer-0.42-windows-portable.zip` sha256
  `305832ddc03487542c9a889e150b96f45c1576fa5e56819276da54b9388a5c40`
  (49,821,481 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `35389c7611715b494418b2c5bcdbd48e84f8d55a55f3deab556c4aa4d6aefd1c`,
  17,051,026 bytes, ships next to the converter).

### 0.41 content: the AA typed-constant package (the CE StrToQWordEx contract) + the digit-leading-label CE 7.5 parity fix (2026-11-10, root-direct on `main`)

0.41 ships the compatibility lane along the
reference-table-100 roadmap - the two remaining Death
Stranding "Load Table" roots (record 130605: root #1 the
`(int)0.00` decimal-cast operand, root #2 the
`0CurrentWeight:` digit-leading label line) whose failure
blocked the ~243-row "no unique supported provider" cascade.
- **The AA typed-constant package:** the full typed family
  `(int|float|double|dword|qword|word|byte)` as instruction
  operand, data literal and `define` value - the integer
  family follows the CE `StrToQWordEx` contract (read-only
  reference): a `0x`/`$`-prefixed or pure-hex literal parses
  as an integer, a decimal / exponent form parses as a float
  and truncates toward zero, and an out-of-range value is
  the named refusal "Typed constant exceeds the {type}
  representation." instead of a silent wrap; the float /
  double family stays finite-only with the named `Inf` /
  `-Inf` / `NaN` spellings, and a hex literal over a float /
  double type keeps the pre-existing cast no-op. The dialect
  boundary is deliberate: a typed constant parses pure
  digits DECIMAL (the CE contract), while the unsized AA
  dialect keeps its hex-by-default reading - 41 corpus rows
  now assemble with the CE-correct bytes (byte-changing
  parity fixes, every record stays supported, incl. the
  Borderlands3 `cmp [flag],(byte)2` byte-compare) and the
  two decimal-form DS `(int)0.00` rows assemble for the
  first time; the define flow needed no code change (corpus
  census: 164 `define(` calls, exactly 7 `(float)` idioms -
  the APlagueTale
  `define(movespeedmultiplierdefault,(float)0.64)` stays
  byte-stable as `0AD7233F`).
- **The digit-leading-label CE 7.5 parity fix:** the CE 7.5
  label-name contract (`autoassembler.pas`
  `getPotentialLabels` L707-730 + the main path L2843-2900,
  read-only reference) - a `name:` line is a positional
  label definition iff `trystrtoint64('$'+name)` fails -
  implemented as the `_symbol_name_token()` predicate (the
  `_LABEL_NAME` / `_HEX_NAME` / `_LITERAL_TOKEN` shapes) at
  all eight cursor / symbol sites in `aa_program.py`:
  letter-starting names are byte-stable against the pre-fix
  behavior (incl. letter-leading all-hex like `ABC`); a
  digit-leading name is a program-local label only while it
  is not fully hex-parseable and not a value literal (the
  `0x`/`$`-hex and `#N`-decimal spellings the typed-constant
  substitution emits into operand streams), so
  `0CurrentWeight:` keeps the owned allocation region for
  the following `resb 8` padding while `0078:` / `11105:`
  keep the classic externally-provided symbol cursor and the
  `0x...` literal tokens never enter the program's
  requirements; the link walk's `key not in resolved` guard
  keeps digit-leading SCAN symbols (the Octopath1
  `8PathBattleResult` / `8PathSteal` aobscanmodule pairs) on
  the classic resolution path (corpus census: 267 distinct
  digit-leading label names, 262 all-hex unchanged, 5
  non-hex: the DS trio + the Octopath pair, both
  regression-guarded).
- +38 tests (`tests/test_native_aa_typed_constants.py` 23 -
  the `_typed_bits` contract: the integer-family
  `StrToQWordEx` parse (0x/$ hex, decimal, exponent,
  truncation-toward-zero), the out-of-range named refusal,
  the finite-only float / double family, the named Inf /
  NaN spells, the cast no-op boundaries, the NASM byte pins
  incl. the DS root `mov [rax+000002BC],(int)0.00` ->
  `C780BC02000000000000`; `tests/test_native_aa_digit_labels.py`
  15 - the `_symbol_name_token` predicate, the prepare-level
  label binding, the all-hex symbol-cursor parity, the typed
  literals never entering the requirements, the NASM byte
  pins: the digit-vs-letter byte-stable blocks, the DS root
  idiom, the duplicate digit-label refusal with letter
  parity, the inlined Octopath aobscanmodule replica). Full
  main suite 4,917 OK / 35 expected skips (4,879 from the
  0.40 content + 38 new); catalog remeasure
  `blocked-catalog-041-digit-labels`: 117,809 total /
  117,004 supported / 12,974 headings / 103,855 actionable /
  805 blocked (-248 vs `blocked-catalog-040-process-id` -
  the 3-chunk delta audit vs the 0.40 chunks: zero newly
  blocked, 248 unblocked (the DS pair 122+121=243 rows, root
  record 130605 + the "no unique supported provider"
  cascade: PlayerStats, PlayerBattery, CurrentWeight, ...)
  plus 5 x `dq (double)Inf` records (AtomicHeart / HellPie /
  Oregon / Scorn / Callisto), zero reason changes); feature
  matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION
  bumped to 0.41 with the changelog entry in the same change
  (incl. the `__version__` package constant sync, guarded by
  `test_version_matches_root_version_file`). The 0.41 build
  `native-20261110T210856Z-5811040c` was cut from `main` @
  `c724a7e` (2026-11-10): in-build suite 4,917 OK / 35
  expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.41-source.zip` sha256
  `05ef6cabca08adcca8a084722581b7d553966e480e28274a4a72f4b31b9c1964`
  (14,580,191 bytes) - carries the AA
  typed-constant package (`aa_program.py` +
  `tests/test_native_aa_typed_constants.py`) and the
  digit-leading-label CE 7.5 parity fix
  (`tests/test_native_aa_digit_labels.py`) - and portable
  ZIP `CT2Trainer-0.41-windows-portable.zip` sha256
  `533bee676d0ed5c487741cb4919af8f4370f2bee1c5c26181ed5f3f0c3753a77`
  (49,814,303 bytes; the frozen
  `CT2Trainer-Master.exe` sha256
  `ce07c42cf22c57eeeffa08be74ff562d3a7dcfca5f4c2d14121c784acd24c6f`,
  17,049,435 bytes, ships next to the converter).
- The DeathStrandingDC Update31 pair (243 rows) is now fully
  supported - the last blocked cascade of the 0.40 catalog
  outside the documented createThread / cleanup-ownership /
  runtime-provider rows; Octopath stays at 0 blocked. The
  live-target runtime confirmation stays in the RT-6 / field
  lane (`runtime_unverified` kept per gate).

### 0.40 content: the Master Trainer process identification in picker + details (MT-31) + the bounded zero-transfer transient-write retry in `memory.py` (2026-11-10, root-direct on `main`)

0.40 ships the adopted 0.40 candidates from the online
evaluation (the Cheat Engine forum "Open Process By PID"
thread: the multi-instance indistinguishability problem -
several running instances of the same game name with no way
to tell them apart; the WeMod UI threads: the layout /
visibility / trainer-options requests remain covered by the
0.36 multi-column grid and the 0.37 per-table process
binding; the Game Cheats Manager front end: tags / search /
filters / last-used -> covered by MT-13/15/18/27, auto-update
/ online catalog -> out of scope; the zhisync / game.cheat
online catalog -> out of scope; the game launch integration
-> still out of scope - no install-path data in the read-only
table model) plus the reliability lane that completes the
0.39 read-side symmetry: the transient WRITE failure now gets
the same bounded retry the transient READ failure got in
0.39, completing the read / write transient pair.
- **MT-31, the process identification in picker + details:** the
  use case's "choose which table runs against which
  process" direction - MT-10/11/28 persist the attach mode
  and the process binding, but the picker and the
  table-details "Running now" row could not TELL the
  candidates apart: several instances of the same game name
  render as identical name + PID rows, and the PID is the
  only discriminant. The `ProcessSnapshotEntry` gains the
  optional identification fields `path` (the full image
  path), `creation_time` (the process start, Unix epoch
  seconds) and `pointer_size` (4 / 8, the target bitness),
  all default `None` (refused / unavailable - fail-closed:
  the row keeps the byte-stable name + PID form, the `pid`
  / `name` decision fields are never touched). The snapshot
  listers stay cheap (name + PID only, the 30 s auto-rescan
  tick keeps its contract); the bounded per-candidate
  enrichment runs only where the user asks for it - the
  process picker rows and the table-details "Running now"
  row, never per poll tick: `enrich_candidates` applies the
  platform `default_process_enricher` (the injectable test
  seam) to each entry of the bounded candidate set, every
  per-entry failure fails closed (the entry stays
  unenriched, a non-entry result is refused as well). The
  Windows backend opens the process with
  `OpenProcess(PROCESS_QUERY_INFORMATION)` only - no other
  rights - and asks `QueryFullProcessImageNameW` /
  `GetProcessTimes` (FILETIME ticks -> Unix seconds via the
  11644473600 s epoch delta) / `IsWow64Process2` (I386 ->
  4, AMD64 -> 8, anything else unknown), the handle closed
  in a finally, a refused handle / query / missing export
  keeps the entry unenriched, no error propagates. The
  Linux/SteamOS backend takes the `/proc/<pid>/exe` link
  target (under Proton the compatibility-prefix path of the
  bound Windows EXE) and the `starttime` field 22 of
  `/proc/<pid>/stat` plus the system `btime` at
  `SC_CLK_TCK` (the bitness is not provable from `/proc`
  and stays `None`; any read failure keeps the entry
  unenriched). `process_picker.py`: `candidate_display_text`
  - name + PID always (byte-stable against the pre-0.40 row
  format while unenriched), the proved facts appended as
  "  -  " joined (path / "started YYYY-MM-DD HH:MM" via
  `format_creation_time` / "64-bit" / "32-bit"); a `None`
  fact never renders. `table_details.py`:
  `table_detail_lines(..., running_entries=None)` - the
  enriched "Running now" row (sorted by PID, "; "-joined)
  with the pre-0.40 PID-only form while `None`.
  `master_ui.py`: the picker enriches its bounded candidate
  set before rendering (the listbox widens 48 -> 76 to fit
  the facts on one row), the details window passes the
  enriched running entries; the waiting-view "Running now"
  line keeps its cheap name + PID form (never enriched).
  Zero load-path effect - the MT-9 gate re-checks the table
  independently at load time; the attach decision (the PID
  pin) is unaffected by the enrichment.
- **The bounded zero-transfer transient-write retry:** the
  write-side symmetry of the 0.39 transient-read retry - a
  `WriteProcessMemory` call that FAILED with the
  field-observed transient set {299, ERROR_MORE_DATA=119,
  ERROR_BAD_LENGTH=1116, ERROR_INVALID_ID=24} and
  transferred NOTHING is now retried in
  `memory._write_checked` with the bounded exponential
  backoff (exactly 4 attempts, backoff 0.05 -> 0.25 s, the
  sleep under the caller's lock, the snapshot-retry /
  read-retry precedent); a partial transfer (a call that
  moved any bytes, failed or not) or any non-transient code
  is NEVER retried and lands in the existing uncertain-write
  protocol unchanged (fail-closed - the "never silently
  retries a PARTIAL write" contract holds; after the budget
  the original error surfaces as before).
- +46 tests (`tests/test_native_master_ui_mt31.py` 12 - the
  master Tk wiring: the picker enrichment + row rendering,
  the details "Running now" row, the fail-closed refusal
  paths; `tests/test_native_memory_write_retry.py` 7 - the
  bounded retry: the {299, 119, 1116, 24} transient set, the
  4-attempt budget, the 0.05 -> 0.25 s backoff sequence, the
  zero-transfer precondition, the partial transfer never
  retried, the original error after the budget, the
  non-transient code never retried; the MT-31 additions in
  `tests/test_native_master_process_watch.py` +23 - the
  `ProcessSnapshotEntry` identification fields, the
  `enrich_candidates` bounded loop + fail-closed per-entry
  refusal, the Windows enricher (mocked Win32 seam), the
  procfs enricher (SYMLINKS_OK-guarded),
  `format_creation_time`;
  `tests/test_native_master_process_picker.py` +4 - the
  `candidate_display_text` byte-stable base + fact
  rendering, a refused fact never renders; baseline pinning
  in the MT-12 / MT-22 / MT-28 UI tests - the details-window
  and waiting-view assertions gain the new rows). Full main
  suite 4,879 OK / 35 expected skips (4,833 from the 0.39
  content + 46 new; the 5 SYMLINKS_OK-guarded procfs
  enrichment tests are expected skips where the symlink seam
  is unavailable, alongside the 4 pre-existing symlink
  tests); catalog zero delta `blocked-catalog-040-process-id`
  (the 3-chunk audit byte-identical vs
  `blocked-catalog-039-autoload`, 2026-11-10): 117,809 total
  / 116,756 supported / 60,161 staged / 103,607 actionable
  / 12,974 headings / 1,053 blocked - **zero delta** (zero
  newly blocked, zero reason changes); feature matrix
  unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION
  bumped to 0.40 with the changelog entry in the same change
  (incl. the `__version__` package constant sync, guarded by
  `test_version_matches_root_version_file`). The 0.40 build
  `native-20261110T093203Z-82c49872` was cut from `main` @
  `e611e9e` (2026-11-10): in-build suite 4,879 OK / 35
  expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.40-source.zip` sha256
  `46ad5dd9f9adc872e320dd4aec2362e007020ae879bba0cc8fe0621e44c34c40`
  (14,569,029 bytes) - carries the MT-31 process
  identification (`process_watch.py` enrichment layer +
  `tests/test_native_master_ui_mt31.py`) and the bounded
  transient-write retry
  (`tests/test_native_memory_write_retry.py`) and the
  reviewable `master_trainer/UI.md` - and portable ZIP
  `CT2Trainer-0.40-windows-portable.zip` sha256
  `5075586c7b0f3251749c8e3e60ec0db7fea251db39190b59b63273a4e9b10bd6`
  (49,809,535 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `52f6da1cebfc44a0dc791d4b5758112342b5a1d42c9fc9656901a16d1a5eb03f`,
  17,048,910 bytes, ships next to the converter).
- The read / write transient pair is now complete: the
  0.39 half (the Win32 error 299 transient read failure,
  `memory._read_exact`) and this 0.40 half
  (`memory._write_checked`) both ship bounded retries, both
  fail closed on a partial transfer. The remaining
  reliability work stays in the RT-6 / field lane
  (live-target runtime confirmation, `runtime_unverified`
  kept per gate).
### 0.39 content: the Master Trainer per-table auto-load policy (MT-29) + state folder / debug log quick access (MT-30) + the bounded transient-read retry in `memory.py` (2026-11-10, root-direct on `main`)

0.39 ships the adopted 0.39 candidates from the online
evaluation (the WeMod community thread re-read: the layout /
visibility / trainer-options requests remain covered by the 0.36
multi-column grid and the 0.37 per-table process binding; the code
survey of Game-Trainer-Manager: pin-to-top -> MT-18 exists, local
search -> MT-13/14 exists, detailed logs / debug mode -> the
adopted MT-30 signal, Steam launch / online catalog / themes /
bilingual -> out of scope for the private own-use model) plus the
reliability lane closing the documented open issue of the 0.38
ledger. The 0.38 ledger had recorded the field-observed
transient "ReadProcessMemory failed (Win32 error 299)" (0.22 /
0.30 / 0.31 field logs, Proton) as the upstream trigger of the
stale state on Deck, with `--force` as the recovery - the bounded
retry was explicitly left as a separate reliability lane. 0.39
is that lane: the transient read failure is now retried inside
`memory._read_exact` instead of surfacing as a failed receipt
verification.
- **MT-29, the per-table auto-load policy:** the use case's
  "choose which table runs" direction. `table-autoload.json`
  schema 1 under the state home, keyed by the table content
  sha256 - the same identity as the MT-24 analysis, MT-27 notes
  and MT-28 attach sidecars, so a policy survives a rename and
  follows a content-identical file to another root. Only the
  non-default policy persists - one `manual-only` entry per
  table; the absence of an entry is the documented automatic
  default (the MT-24 sidecar precedent, no master-state schema
  bump). A manual-only table is never auto-loaded: no auto-load
  request and no picker - the waiting line shows the stable
  named detail "auto-load suppressed (all N bound table(s) for
  this process are manual-only; load one explicitly)" instead,
  and an open choice is dropped back to waiting. Every explicit
  load path (double-click / Enter, "Load this table", the "Load
  table" picker, `Recent:`) keeps working unchanged. The policy
  set is a zero-arg callable re-evaluated on every orchestrator
  tick (a policy change applies from the next tick); a table
  without a content sha cannot carry a policy (the documented
  MT-27 identity rule). The row context menu offers the toggle
  ("Auto-load: manual only" / "Auto-load: automatic" - the label
  names the action, the pin-toggle convention; immediate persist
  + status line; the disabled "Auto-load policy (no content sha)"
  item for a table without a content sha); the MT-22
  table-details window gains the "Auto-load policy" row; the
  waiting-view filter matches the persisted policy text.
  Display-side only - the MT-9 gate re-checks the table
  independently at load time.
- **MT-30, state folder / debug log quick access:** the waiting
  view gains two master-only header buttons - "State folder..."
  and "Debug log..." (the standalone trainer header stays
  byte-identical, the MT-21 discipline) - opening the persisted
  state home (the master-state document, the table index, the
  per-table sidecars, and the `forced-recovery/` archives
  created by the 0.38 `--force` forced start) and the trainer
  debug log at its exact `debug_log.default_log_path()` in the
  platform file manager / default handler. The pure
  `state_access.py` layer carries the named
  `StateAccessRefusal` codes (`state-folder-bad` /
  `state-folder-missing` / `debug-log-bad` / `debug-log-missing`
  / `no-opener` / `bad-path` / `opener-failed`); every refusal
  lands in the status line - never a dialog, never a crash.
- **The bounded transient-read retry:** the field-observed
  transient "ReadProcessMemory failed (Win32 error 299)" (no
  public Windows constant is named for 299, so it is documented
  as a field-observed transient code) is now retried in
  `memory._read_exact` with the bounded exponential backoff: the
  transient set {299, ERROR_MORE_DATA=119, ERROR_BAD_LENGTH=1116,
  ERROR_INVALID_ID=24} (the same codes the module-snapshot retry
  treats as transient), exactly 4 attempts, backoff 0.05 ->
  0.25 s (the sleep under the caller's lock, the snapshot-retry
  precedent); a partial result (a successful call that
  transferred fewer bytes) is NOT retried - an unexpected
  state, not a transient error code; after the budget the
  original error is raised unchanged (fail-closed, no silent
  success).
- +73 tests (`tests/test_native_master_autoload.py` 33 - the
  pure `table_autoload` layer: the schema-1 store contract, the
  content-sha keying, the manual-only-only persistence
  (absence = auto default), the rename survival, the
  no-content-sha refusal, the LRU bound;
  `tests/test_native_master_ui_mt29.py` 14 - the master Tk
  wiring: the orchestrator `manual_only` tick re-evaluation, the
  suppressed auto-load (no request, no picker, the stable named
  waiting detail), the open-choice drop-back, the explicit-load
  paths unaffected, the context menu toggle + persist + status
  line, the no-content-sha disabled item, the details row, the
  filter match; `tests/test_native_master_ui_mt30.py` 20 - the
  two header buttons: the state-home open, the debug-log open,
  every named `StateAccessRefusal` code in the status line, the
  master-only header (standalone byte-identical), the opener
  injection seam; `tests/test_native_memory_read_retry.py` 6 -
  the bounded retry: the {299, 119, 1116, 24} transient set,
  the 4-attempt budget, the 0.05 -> 0.25 s backoff sequence,
  the partial result never retried, the original error after
  the budget, the non-transient code never retried); the 7
  baseline updates (3 in `tests/test_native_master_notes.py`,
  2 in `tests/test_native_master_ui_mt22.py`, 2 in
  `tests/test_native_master_ui_mt24.py` - the details-window
  and waiting-view assertions gain the new rows). Full main
  suite 4,833 OK / 30 expected skips (4,760 from the 0.38
  content + 73 new); catalog zero delta
  `blocked-catalog-039-autoload` (the 3-chunk audit
  byte-identical vs `blocked-catalog-038-force`, 2026-11-10):
  117,809 total / 116,756 supported / 60,161 staged /
  103,607 actionable / 12,974 headings / 1,053 blocked -
  **zero delta** (zero newly blocked, zero reason changes);
  feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped
  to 0.39 with the changelog entry in the same change (incl.
  the `__version__` package constant sync, guarded by
  `test_version_matches_root_version_file`). The 0.39 build
  `native-20261110T051241Z-57bf7d47` was cut from `main` @
  `17a22f7` (2026-11-10): in-build suite 4,833 OK / 30
  expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.39-source.zip` sha256
  `14163e7475477c177be339d06fd5ba7b9a7016667405669b084faed25035a923`
  (14,549,960 bytes) - carries the MT-29 auto-load policy
  (`table_autoload.py` pure layer + `table-autoload.json`
  schema 1, `tests/test_native_master_autoload.py` +
  `tests/test_native_master_ui_mt29.py`), the MT-30 state
  folder / debug log quick access (`state_access.py` pure
  layer, `tests/test_native_master_ui_mt30.py`) and the
  bounded transient-read retry
  (`tests/test_native_memory_read_retry.py`) and the
  reviewable `master_trainer/UI.md` - and portable ZIP
  `CT2Trainer-0.39-windows-portable.zip` sha256
  `7d5d7903f1be5df0eac0f1067d5c2ca596321a41ea37381e033e5deb175ec8b6`
  (49,800,752 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `e0db5b2e2f41ec816089486ca57a2c0b1424523e7ee8450335053923ab629e47`,
  17,042,819 bytes, ships next to the converter).
- The documented open issue of the 0.38 ledger (the Win32
  error 299 transient read failure, `memory._read_exact` with
  no bounded retry) is now closed: the bounded retry ships in
  this release. The remaining reliability work stays in the
  RT-6 / field lane (live-target runtime confirmation,
  `runtime_unverified` kept per gate).

### 0.38 content: the `--force` forced start for the documented SteamOS state-lock dead end (2026-11-09, root-direct on `main`)

0.38 ships the user-requested `--force` startup parameter (2026-11-09
field request) - the reliability fix for the recurring SteamOS
problem that the trainer does not start at all because of the state
lock. The dead end was documented by the user's Indiana Jones and
the Great Circle Proton field logs (the 0.22 / 0.30 / 0.31
`.ct2debug.log` files): an interrupted recovery transaction left
`recovery.lock` behind, the recovery-eligibility assessment stopped
classifying the state (the recorded target process is neither proven
dead nor target-role-only), and the conservative refusal "A recovery
transaction owns this state" fired on every start - on SteamOS the
user cannot easily delete the state folder, so the trainer stays
unusable for hours. The 0.31 log proves the engine's process probe
detects trainer PIDs correctly under Proton (the probe worked; the
dead end is an assessment-eligibility issue, not a broken probe).
Adopted: the `--force` forced start - skip the state-lock safety
prompts, auto-recover the provably stale, quarantine the
unclassifiable - with one hard data-safety boundary that stays even
under `--force`: a proven-alive trainer-side owner is never
displaced.
- **The `--force` forced start:** accepted by the frozen trainer EXE
  (`launcher.py`), the source CLI `run` + `master` commands
  (`__main__.py`) and the frozen `CT2Trainer-Master.exe`
  (`tools/native_master.py`); the master wiring is
  `run_master(..., force=)` -> `MasterApp.force` -> the `_start_load`
  loop (auto recovery without prompt, forced reclaim via
  `default_state_dirs(plan, app.state_dir_for(plan))`, live-conflict
  refusal, the `except StateError` clause before the generic
  `except Exception`; the status line + fail-closed loop guard
  unchanged). Semantics: (a) a recoverable stale state
  (`StaleStateRecoverable`, the state-lock owner proven dead) or
  unfinished receipts (`StaleArtifactsRecoverable`) is archived
  through the tested `perform_stale_recovery` path without the
  `askyesno` confirmation dialog; (b) the fence dead end - the plain
  `StateError` "A recovery transaction owns this state" (incl. the
  "state.lock already exists" probe fallback) - triggers the new
  bounded forced reclaim in the pure `state_force.py` layer
  (`force_reclaim`): every recorded trainer-side owner (the state
  lock, the recovery fence, the session record, the matching shared
  process claims under `_process_sessions`) is probed with the
  tested process probe (one observation, one retry on a transient
  "unknown"); a proven-alive trainer-side owner is still refused with
  its named reason - the one hard data-safety boundary that stays
  even under `--force` (the `LiveStateConflict` path now refuses
  without the termination prompt); every other case (proven-dead
  owner, unprovable owner: transient probe failure, legacy lock
  without a creation identity, unparseable document) quarantines the
  blocking artifacts (`state.lock`, `recovery.lock`, `session.json`,
  `state.json.tmp`, `oneshot.json.tmp`, the hook receipts /
  global-pool, this trainer's shared claims) into a timestamped
  `forced-recovery/<UTC stamp>-<trainer id>/` archive next to the
  state folder, with the evidence document `force-reclaim.json`
  (`ct2trainer-forced-reclaim/v1`: owner observations, moved files
  with size + sha256, the preserved `state.json`); the saved
  `state.json` (the user's saved wishes) is always preserved, so the
  saved toggles survive the forced reclaim; the engine default state
  directories are factored out as `default_state_dirs` (single fact
  shared by the engine claim and the reclaim path); debug-log events
  `state-force-recovered` / `state-force-reclaimed` /
  `state-force-refused` / `state-force-failed`. On Steam / SteamOS:
  `--force` in the game's launch options (Properties -> Launch
  Options) so the Proton-wrapped trainer starts without any dialog.
- +27 tests (`tests/test_native_state_force.py` 13 - the pure
  `force_reclaim` layer: the proven-alive state-lock owner refusal
  (state untouched), the dead-owners quarantine with the saved-state
  preservation, the dead fence owner reclaim, the own shared claim
  moved + the foreign claim kept, the live shared-claim owner
  refusal, the no-artifacts no-op, the unprovable-owner quarantine
  with evidence, the non-Windows no-probe refusal, the corrupt lock
  quarantine, the hooks / global-pool reclaim, the legacy lock
  quarantine, the moved-bytes-preserved-with-sha proof, the
  archive-collision refusal; `tests/test_native_master_force.py` 8 -
  the master Tk wiring: the forced stale-state / stale-artifacts
  auto recovery without prompt, the stale-recovery failure
  fail-closed start refusal, the fence dead-end reclaim + start, the
  reclaim refusal fail-closed, the live-conflict refusal without
  prompt, the custom state dir addressed by the reclaim, the
  non-force app still prompts; `tests/test_native_ui_recovery_flow.py`
  +6 `RunTrainerForceFlowTests` - the `run_trainer(force=)` branches:
  the forced stale-state / stale-artifacts auto recovery without
  prompt, the stale-recovery failure exit, the fence dead-end
  reclaim + start, the reclaim refusal exit, the live-conflict
  refusal without the termination prompt).
- Full main suite 4,760 OK / 30 expected skips (4,733 from the
  0.37 content + 27 new --force tests); catalog remeasure
  `blocked-catalog-038-force` (3-chunk deep-equal audit over the
  151 reference tables, 2026-11-09): 151/151 loaded, 0 load
  errors, 117,809 total / 116,756 supported / 60,161 staged /
  103,607 actionable / 12,974 headings / 1,053 blocked - **zero
  delta** vs `blocked-catalog-037-attach` (per-table
  count/reason/sha changes: 0); feature matrix unchanged (42/42,
  7,475/7,475 over `w4b4-case30-20261020081722Z`); AP-11 0/6,143.
  VERSION bumped to 0.38 with the changelog entry in the same
  change. The 0.38 build `native-20261109T211151Z-03e89050` was
  cut from `main` @ `da1e68f` (2026-11-09): in-build suite 4,760
  OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.38-source.zip` sha256
  `e2b466adc7abfb191bbd2b50f8304739a1e82cbf487099d4ecd6fd77cc3f3d0c`
  (14,521,497 bytes), portable ZIP
  `CT2Trainer-0.38-windows-portable.zip` sha256
  `df5ccfa373c8f5deb6be85f36e75941a1c0b3a9f13afae23c03f1644f9290fc4`
  (49,781,948 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `5d2cc5544eb6a29f1c3283f05e809e392d0038a1f59456c9d52f0356e519231d`,
  17,026,316 bytes, ships next to the converter).
- Documented open issue (not part of 0.38): the Win32 error 299
  transient read failure during a live `PatchConflict` receipt
  verification on Proton (`memory._read_exact` has no bounded
  retry) remains the upstream trigger of the stale state on Deck -
  `--force` recovers from it; the bounded retry stays a separate
  reliability lane.
### 0.37 content: Master Trainer per-table process binding persistence (MT-28) (2026-11-09, root-direct on `main`)

0.37 bundles the per-table process binding persistence of the
Master Trainer (the adopted 0.37 candidate from the online
evaluation recorded in `master_trainer/ROADMAP.md`, the "0.37
per-table process binding" section - a re-read of the WeMod
community thread "UI customization"
(community.wemod.com/t/ui-customization/371434) - the thread's
layout / visibility requests remain covered by the 0.36
multi-column grid - plus a code audit of the Master Trainer attach
flow that found the gap against the use case's core requirement
("choose which table runs and which process it attaches to -
remember the configuration"): MT-11 persists the attach mode
(auto / ask), and the picker's chosen PID is "pinned for the
session" only (`master_ui.py` `_attach_pin`, honoured by the
injected memory factory until that process exits); a restart
loses the per-table process choice and the user must re-pick it.
Adopted: MT-28 - the per-table process binding persistence.
Remaining candidates (updated): the game launch integration
(needs install-path data; out of scope for the read-only table
model).
- **MT-28 per-table process binding persistence:** the user's
  explicit process choice (every picker origin: auto-load,
  explicit load, table choice, re-attach after a detach) is
  remembered per table against the table content sha256 (the same
  identity as the MT-24 analysis and the MT-27 notes documents, so
  a remembered choice survives a rename and follows a
  content-identical file to another root). The persisted document
  is `table-attach.json` (schema 1, under the state home; strict
  key-set / field validation of the master-state discipline - an
  unknown field is a named `AttachRefusal`, never a silent drop;
  checksummed canonical-JSON envelope; `ATTACH_ENTRIES_LIMIT` =
  1024 entries, `evict_oldest` by `updated_at`, ties by sha256 -
  deterministic; a refused document is treated as absent,
  documented, never a silent reset). The pure layer lives in
  `table_attach.py` (`binding_entry`, the document bytes / load /
  save, `evict_oldest`, `AttachStore`, `binding_target` - honour
  the stored PID only while it is one of the live candidates
  whose name still matches the bound process - case-insensitive,
  the same rule the picker and the memory factory use; a stale or
  foreign PID yields the documented fallback; `details_attach_lines`
  - the MT-22 details-window "Remembered process" row).
  `master_ui.py`: `MasterApp.attach_store`; the process picker
  gains `preselect_pid` (the remembered row is preselected - the
  picker still opens in `ask` mode, the documented contract);
  `_binding_candidate` (the persisted binding for a table's
  content sha, or None - a table without a content sha cannot
  carry a binding, the documented MT-27 identity rule); the
  binding is consulted in `_auto_load` (a live binding outranks
  the documented smallest-PID rule in `auto` mode; preselected in
  the picker in `ask` mode), `_load_selected_table`,
  `_picker_chosen` (the table-choice path) and
  `_detach_or_attach` (the `attach` origin addresses the loaded
  table through the sidecar sha); `_remember_attach_choice`
  persists the explicit choice before the picker state is torn
  down (a refused choice is not persisted, no status-line noise on
  the hot pick path). Zero load-path effect - the MT-9 gate
  re-checks the table independently at load time.
- +68 tests (`tests/test_native_master_attach.py` 53 - the pure
  `table_attach` layer: the schema-1 document round-trip, the
  strict key-set / field validation refusals, the checksummed
  envelope, the entry shape validation, `evict_oldest` order
  (`updated_at`, ties by sha256), `AttachStore` set / get / has /
  clear, refused documents treated as absent, `binding_target`
  (live + name match, stale, foreign), `details_attach_lines`;
  `tests/test_native_master_ui_mt28.py` 15 - the Tk wiring: the
  `MasterApp.attach_store` sidecar, the picker preselect in `ask`
  mode (with / without / stale binding), the persistence of the
  explicit choice from every origin (auto-load, explicit, choice,
  attach via the sidecar sha), the `auto`-mode honouring (live
  binding outranks the smallest-PID rule; stale / missing binding
  keeps the pre-0.37 behavior), the no-content-sha guard, the
  MT-22 details-window "Remembered process" row) + the baseline
  details-line assertion updates in
  `tests/test_native_master_ui_mt22.py` (2),
  `tests/test_native_master_notes.py` (2) and
  `tests/test_native_master_ui_mt24.py` (2).
- Full main suite 4,733 OK / 30 expected skips (4,665 from the
  0.36 content + 68 new MT-28 tests); catalog remeasure
  `blocked-catalog-037-attach` (3-chunk deep-equal audit over the
  151 reference tables, 2026-11-09): 151/151 loaded, 0 load
  errors, 117,809 total / 116,756 supported / 60,161 staged /
  103,607 actionable / 12,974 headings / 1,053 blocked - **zero
  delta** vs `blocked-catalog-036-grid` (per-table
  count/reason/sha changes: 0); feature matrix unchanged (42/42,
  7,475/7,475 over `w4b4-case30-20261020081722Z`); AP-11 0/6,143.
  VERSION bumped to 0.37 with the changelog entry in the same
  change. The 0.37 build `native-20261109T154005Z-4ad8e339` was
  cut from `main` @ `27dbf0d` (2026-11-09): in-build suite 4,733
  OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.37-source.zip` sha256
  `a49bdd7d738de9551a1d971430ed9f7b0a212ec0d4a2afd8667e1f87ec61d301`
  (14,506,715 bytes), portable ZIP
  `CT2Trainer-0.37-windows-portable.zip` sha256
  `5cdb23b24c0757cb047ddd72ae673614fc6bccee960747079849fe325785c3ce`
  (49,762,223 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `c2a1a6948fa28248d36a6defa5a116867620261e55bdcfe1e144cd301060a9de`,
  17,017,090 bytes, ships next to the converter).

### 0.36 content: Master Trainer multi-column trainer grid (MT-21) (2026-11-09, root-direct on `main`)

0.36 bundles the multi-column trainer grid of the Master Trainer
(the adopted 0.36 candidate from the online evaluation recorded in
`master_trainer/ROADMAP.md`, the "0.36 multi-column trainer grid"
section - WeMod's cheat list multi-column layout: the official WeMod
community thread "UI customization"
(community.wemod.com/t/ui-customization/371434, 2025-09-11) records
the staff-confirmed behavior - "The cheat list collapses to a
single column under a certain size so nothing is hidden. There are
also minimum width constraints to prevent it from ever being
hidden" - i.e. a multi-column cheat list with the clamped
single-column collapse and a per-column width floor, the exact
multi-screen / multi-monitor use case the thread is about; the
2025-09-22 follow-up in the same thread (trainer options "highly
compacted ... unreadable" on a portrait / narrow display)
corroborates the width-floor requirement).
Adopted: MT-21 - the multi-column trainer grid. Remaining
candidates (updated): the game launch integration (needs
install-path data; out of scope for the read-only table model).
- **MT-21 multi-column trainer grid:** the trainer row grid can
  run in up to three side-by-side columns. The requested column
  count (1 / 2 / 3, default 1) persists in the master state
  (`master-settings.json` schema 8 -> 9, `grid_columns`; strict
  int validation in 1..3; a schema-8 document carrying the field
  is refused as an unknown field; schema-1..8 documents promote
  with the documented default 1) and is handed to the trainer
  window on table load. The trainer header gains the **"Columns:
  N"** cycle button (master only - the standalone trainer header
  stays byte-identical and always renders the single column):
  1 -> 2 -> 3 -> 1, immediate re-render, the requested count
  persisted through the callback on every change. The pure grid
  layer lives in `ui_rows.py`: `build_grid` (per-column row
  lists; `columns == 1` byte-stable against `build_rows`;
  otherwise the reference rows are emitted at the full width,
  split into top-level units (`row_units` - a section with its
  children never splits across columns; an indented row without a
  top-level unit is a named refusal), the width-independent unit
  heights flow shortest-column-first (`flow_units`, ties to the
  lower column index) and each column is re-emitted at its own
  width with the column x0 baked into every row rectangle
  (`column_layout`, equal widths, the leftover pixels to the
  leftmost columns; the columns always fill the width exactly));
  `effective_columns` clamps the requested count to what fits
  (two columns need 652 px, three need 984 px; a column never
  falls below the `MIN_COLUMN_WIDTH` 320 px floor). `ui.py`:
  `TrainerWindow(..., columns=1, on_columns_changed=None)` with
  named kwarg validation; per-column pagination and per-column
  hit-testing (x picks the column, y the row inside that column
  with its own page offset); the right-anchored renderer
  positions derive from the baked `row.hit` rectangles.
  `master_ui.py`: the app loads / persists the preference and the
  handoff carries `columns` + the cycle callback (the named
  app-level refusal is swallowed by the window handler - the
  window can only produce 1 / 2 / 3 by construction). The
  standalone trainer is untouched beyond the new default-valued
  constructor arguments. Zero load-path effect - the MT-9 gate
  re-checks the table independently at load time.
- +55 tests (`tests/test_native_ui_grid.py` 37 - the pure grid
  layer: `effective_columns` thresholds, `column_layout` incl. the
  leftover distribution + the exact-fit cases + the width-fill
  invariant, `row_units` (split at indent 0, coverage, the orphan
  refusal), `flow_units` determinism (shortest-column-first,
  ties, the section-unit integrity), `build_grid` byte-stability
  vs `build_rows` / every-row-exactly-once / section integrity /
  deterministic flow / column geometry / x0 baking / expanded
  value / value text / search / no-match / hidden-children /
  height constants / kwarg refusals;
  `tests/test_native_master_ui_mt21.py` 14 - the app default on a
  fresh state home, the persisted restore, the immediate
  persistence, the named app-level refusals (0 / 4 / '2' / True /
  None / [2], state + document untouched), the schema-8 document
  promotion via a hand-written checksum-bound document, the
  handoff columns + callback, the window handler persistence, the
  handler refusal swallow, the columns kwarg default +
  validation, the header button present only when wired
  (standalone byte-identical), the cycle label + notify 1 -> 2 ->
  3 -> 1, the 2-column render + per-column hit test (incl. the
  column gap), the narrow-window clamp 700 -> 2 / 320 -> 1, the
  standalone always-one-column invariant; the grid tests in
  `tests/test_native_master_state.py` 4 - the schema-9 document
  round-trip, the grid_columns validation, the schema-8
  promotion, the schema-8-with-field refusal) + the baseline
  handoff assertion updates in `tests/test_native_master_ui.py`
  (4).
- Full main suite 4,665 OK / 30 expected skips (4,610 from the
  0.35 content + 55 new MT-21 tests); catalog remeasure
  `blocked-catalog-036-grid` (3-chunk deep-equal audit over the
  151 reference tables, 2026-11-09): 151/151 loaded, 0 load
  errors, 117,809 total / 116,756 supported / 60,161 staged /
  103,607 actionable / 12,974 headings / 1,053 blocked - **zero
  delta** vs `blocked-catalog-035-notes` (per-table
  count/reason/sha changes: 0); feature matrix unchanged (42/42,
  7,475/7,475 over `w4b4-case30-20261020081722Z`); AP-11 0/6,143.
  VERSION bumped to 0.36 with the changelog entry in the same
  change. The 0.36 build `native-20261109T114726Z-15c3d9ab` was
  cut from `main` @ `d071884` (2026-11-09): in-build suite 4,665
  OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.36-source.zip` sha256
  `79464f02cd71492763656ca0ff3283a240c3579b9f52df3bcc18857dabb3d1be`
  (14,490,858 bytes), portable ZIP
  `CT2Trainer-0.36-windows-portable.zip` sha256
  `089fc92b0c5758ba758fdc88bb92e11d8e3b3e36c28d04231f27b3eeaecceac0`
  (49,751,886 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `07ebef319b55d686c4f76cdb6f07440a2b4934fc8943f9f72b402d62c4c49fe8`,
  17,006,463 bytes, ships next to the converter).

### 0.35 content: Master Trainer per-table notes / tags (MT-27) (2026-11-09, root-direct on `main`)

0.35 bundles the per-table notes / tags of the Master Trainer
(the adopted 0.35 candidate from the online evaluation recorded in
`master_trainer/ROADMAP.md`, the "0.35 per-table notes / tags"
section - the trainer / table manager library-organization
patterns: game-trainer-manager (Karasukaigan) organizing + local
real-time fuzzy search + Pin to Top (already MT-13/18) + CSV data
storage, Fling-Trainer-Manager (OscarZhang-735) local catalog with
search across main + archive catalogs, FLiNG per-trainer metadata
(option counts, game version, last updated - already covered by
the MT-24 Entries / Blocked columns and the Size / Modified /
Last-used columns), WeMod library organization patterns).
Adopted: MT-27 - the per-table notes / tags. Remaining candidates
(evaluated, not yet adopted): the MT-21 multi-column trainer grid,
the game launch integration (needs install-path data).
- **MT-27 per-table notes / tags:** the waiting view gains the
  **Note column** (last, width 160) - the persisted per-table
  organization metadata: the note text truncated to one line (an
  ellipsis marks a cut, `NOTE_COLUMN_MAX` = 60 characters) plus
  the tags in brackets (`note [tag-a, tag-b]`); note-only and
  tag-only entries both render; empty while no note exists. The
  row context menu offers **"Edit note..."** between "Load this
  table" and the pin toggle - a small Toplevel with the note
  (multi-line text, bounded at `NOTE_MAX_LEN` = 500 characters)
  and a comma-separated tag entry (bounded at `TAGS_LIMIT` = 8
  tags x `TAG_MAX_LEN` = 40 characters, stripped,
  casefold-deduped first-spelling-wins); a named refusal at save
  time (note over the limit, a tag too long, too many tags) is
  shown in the dialog's own label - the dialog stays open, the
  persisted document is untouched; a table without a content sha
  (unreadable / never scanned) is refused in the status line, no
  dialog opens; single window, lift on second open, closed on
  trainer entry with the rest of the waiting view. The pure
  layer is `table_notes.py` (`parse_tags`, `note_entry`, the
  document bytes / load / save, `evict_oldest`, `NotesStore`,
  `note_column_text`, `details_note_lines`, the named
  `NotesRefusal` with `.reasons`). The persisted
  `table-notes.json` document (schema 1, under the state home)
  is keyed by the **table content sha256** (the same identity as
  the MT-24 analysis document), so a note survives a rename
  within a root and follows a content-identical file to another
  root; one entry per noted table (`{"note", "tags",
  "updated_at"}`); strict key-set / field validation of the
  master-state discipline (an unknown field is a named refusal,
  never a silent drop); checksummed canonical-JSON envelope;
  `NOTES_ENTRIES_LIMIT` = 1024 entries, `evict_oldest` by
  `updated_at` (ties by sha256 - deterministic); a refused
  document is treated as absent (documented, never a silent
  reset). No master-state schema bump (the MT-24 sidecar
  precedent - the notes live in their own checksum-bound
  document). The waiting-view filter also matches the note text
  and every tag (the pure `filter_tables` gains the optional
  `note_lookup`, keyed by the table content sha; a table matches
  when ANY of them matches; `note_lookup=None` is the exact
  pre-0.35 behavior); the MT-22 table-details window gains the
  note / tag rows after the entry-analysis block (`none` while
  the table carries no organization metadata). No index
  mutation, no table-file access, zero load-path effect - the
  MT-9 gate re-checks the table independently at load time.
- +67 tests (`tests/test_native_master_notes.py`: the pure
  layer - `parse_tags` rules, the `note_entry` builder, the
  schema-1 document discipline (unknown fields, checksum,
  schema, key, timestamp, entry-limit), `evict_oldest`
  determinism, `NotesStore` (set / clear / eviction /
  refused-document-as-absent), the column / details text
  helpers, the filter extension - plus the Tk wiring: the Note
  column (11 row values), the menu order (`Table details` /
  `Load this table` / `Edit note...` / `Pin to top`), the
  editor (prefill, save persistence + re-render, cancel, the
  over-limit note / over-long tag refusal inside the dialog, the
  no-content-sha and the missing-entry refusal in the status
  line, the second-open lift), the details-window note / tag
  rows); the baseline test updates (row values 10 -> 11, the
  details row counts, the column list).
- Full main suite 4,610 OK / 30 expected skips (4,543 from the
  0.34 content + 67 new MT-27 tests); catalog remeasure
  `blocked-catalog-035-notes` (3-chunk deep-equal audit over
  the 151 reference tables, 2026-11-09): 151/151 loaded, 0 load
  errors, 117,809 total / 116,756 supported / 60,161 staged /
  103,607 actionable / 12,974 headings / 1,053 blocked - **zero
  delta** vs `blocked-catalog-034-mt26` (per-table
  count/reason/sha changes: 0); feature matrix unchanged (42/42,
  7,475/7,475 over `w4b4-case30-20261020081722Z`); AP-11 0/6,143.
  VERSION bumped to 0.35 with the changelog entry in the same
  change. The 0.35 build `native-20261109T054146Z-c5f18494` was
  cut from `main` @ `65d8fbe` (2026-11-09): in-build suite 4,610
  OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.35-source.zip` sha256
  `575ee8ad6f0864bd8ff39f3ae547bb629d5c128938cff792e9c4fb7362fbcdac`
  (14,474,384 bytes), portable ZIP
  `CT2Trainer-0.35-windows-portable.zip` sha256
  `488d7453ca0433f843c1e46a2241142347aa2ee41390ed334d6068ed30e42d34`
  (49,737,899 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `0c53908c267746cabd74e1ef091daa35d31eb94c4d0accc6401085d7e8c59ccc`,
  16,999,124 bytes, ships next to the converter).

### 0.34 content: Master Trainer multi-root table index (MT-26) (2026-11-09, root-direct on `main`)

0.34 bundles the multi-root table index of the Master Trainer
(the adopted 0.34 candidate from the online evaluation recorded in
`master_trainer/ROADMAP.md`, the "0.34 multi-root table index"
section - the Cheat Engine Table Manager (2026) feature set, whose
core capability is the multi-folder table index, the
trainer-manager import / organize / search / pin patterns
(game-trainer-manager (Karasukaigan), Cheat Happens Trainer
Manager), the WeMod "save your selections for next time"
pattern). Adopted: MT-26 - the multi-root table index.
Deliberately deferred (documented, the 0.35 candidate): per-table
notes / tags (organize metadata); unchanged candidates: the
MT-21 multi-column trainer grid, the game launch integration
(needs install-path data).
- **MT-26 multi-root table index:** the Master Trainer indexes
  several table folders at once. Every root keeps the same
  incremental reconcile contract (the `(size, mtime_ns)` + sha256
  short-circuit per root; the MT-25 auto-rescan now covers every
  indexed folder), and the merged surface distinguishes tables by
  the **absolute table key** (index root + relative path, native
  separators; `table_key()`) - the relative path remains the
  documented single-root identity, and key lookups resolve
  casefolded with the documented relative-path fallback
  (`TableIndex.get_by_key` / `RootIndexSet.get_by_key`). The folder
  list persists in `master-settings.json` schema 7 -> 8
  (`table_folders`, primary first, capped at `TABLE_FOLDERS_LIMIT`
  = 8; strict non-empty unique casefolded strings; schema-7
  documents promote on load - the list is filled from the single
  stored last folder and the relative table references (last
  table, recents, pins) are re-anchored to absolute table keys
  under it, so pins / recents survive the upgrade; a schema-7
  document carrying the field is refused as an unknown field; a
  schema-8 document with a set last folder but an empty list
  self-heals to the single folder). The tables index document
  carries one checksum-bound root block per indexed folder (schema
  1 -> 2; `save_index_set` / `load_index_set`; schema-1
  single-root documents promote on load). The folder lifecycle is
  `MasterApp.add_folder` / `remove_folder` / `move_folder_front`
  (named `ValueError`s; `set_folder` keeps its replace-all
  contract), managed by the "Folders..." header button - the
  folder manager window (the indexed folders in user order, the
  primary marked with a star; "Add folder..." / "Set primary" /
  "Remove" / "Close"; every action re-scans the indexed roots,
  saves the index, restarts the auto-rescan clock and refreshes
  the view; a failed change lands in the status line, fail-closed).
  The waiting view gains the **Folder column** (the entry's index
  root), and the row key becomes the absolute key in a multi-root
  session - picker, details, pins, recents and the MT-24 analysis
  queue are all key-based. `run_master` multi-root folder
  resolution: an explicit folder argument wins as the primary root
  with the stored folders indexed behind it (casefold-deduped,
  each printed as an "Also indexing stored folder:" line); a
  parameterless start keeps the stored folder list as-is (a
  missing stored folder stays visible as a scan problem, fixed
  through the folder manager); only a genuinely first start / no
  stored folders shows the directory picker (a cancelled first
  start exits 0); every stored folder gone shows the picker (the
  pick is prepended as the new primary, a cancel keeps the missing
  list); an explicit missing folder is the documented exit-2
  refusal. Zero load-path effect - the MT-9 gate re-checks the
  table file under its index root independently at load time. Zero
  catalog effect (no table-parsing change).
- +44 tests (7 in `tests/test_native_master_state.py`: the
  schema-8 `table_folders` round-trip, the schema-7 document
  promotion (folder list from the stored last folder + the
  re-anchored relative table references), the
  schema-7-carries-the-field unknown-field refusal, the schema-8
  self-heal, and the cap / unique / non-empty named refusals; 37
  in `tests/test_native_master_ui_mt26.py` new: the `RootIndexSet`
  pure surface (roots / add / remove / move-front, the
  first-root-wins merged lookups, the key resolution with the
  relative-path fallback, the read-only merged entries, the
  `table_key` form), the multi-root `MasterApp` (the folder
  lifecycle + named refusals, the persisted folder list, the
  schema-2 index-set round trip, the per-root reconcile
  independence, the missing-root scan problem), the key-based load
  paths (`request_load` / `choose` across roots, the cross-root
  same-relative-path disambiguation), the folder manager window
  (primary marker, the add / set-primary / remove wiring, the
  auto-rescan clock restart), the Folder column + the row key, the
  table-load picker labels, the `run_master` multi-root folder
  resolution, the multi-root auto-rescan).
- Full main suite 4,543 OK / 30 expected skips (4,499 from the
  0.33 content + 44 new MT-26 tests); catalog remeasure
  `blocked-catalog-034-mt26` (3-chunk deep-equal audit over
  the 151 reference tables, 2026-11-09): 151/151 loaded, 0 load
  errors, 117,809 total / 116,756 supported / 60,161 staged /
  103,607 actionable / 12,974 headings / 1,053 blocked - **zero
  delta** vs `blocked-catalog-033-auto-rescan` (per-table
  count/reason/sha changes: 0); feature matrix unchanged (42/42,
  7,475/7,475 over `w4b4-case30-20261020081722Z`); AP-11 0/6,143.
  VERSION bumped to 0.34 with the changelog entry in the same
  change. The 0.34 build `native-20261109T024143Z-a5457911` was
  cut from `main` @ `dc00343` (2026-11-09): in-build suite 4,543
  OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.34-source.zip` sha256
  `0d0a0849a90171f64eaf5b55ec06ec1d9117d02d5330895dcb4279e26f73b0f5`
  (14,455,170 bytes), portable ZIP
  `CT2Trainer-0.34-windows-portable.zip` sha256
  `ade1ecc520ddbeaf6886e1b195fc6e2886a5f9cbeaa64b15f9ac5679420f5054`
  (49,719,386 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `606ea2287eb9f787308d862c18209076ee42e4f7a4ae88fcb93bf8f22edcb6f6`,
  16,983,514 bytes, ships next to the converter).

### 0.33 content: Master Trainer table folder auto-rescan (MT-25) (2026-11-08, root-direct on `main`)

0.33 bundles the table folder auto-rescan of the Master Trainer
waiting view (the adopted 0.33 candidate from the online evaluation
recorded in `master_trainer/ROADMAP.md`, the "0.33 table folder
auto-rescan" section - WeMod automatic game detection (the front
end keeps the found-game / content pairing current),
game-trainer-manager (Karasukaigan) directory watching +
auto-import of matching files, Cheat Happens Trainer Manager
library-freshness lineage). Adopted: MT-25 - the table folder
auto-rescan. Deliberately deferred (documented, the 0.34
candidate, decided at the next release): per-table notes / tags
(organize metadata) vs. the multi-root index (several table folders
in one Master window); unchanged candidates: the MT-21
multi-column trainer grid, the game launch integration (needs
install-path data).
- **MT-25 table folder auto-rescan:** the waiting view re-runs the
  existing incremental scan (the same `(size, mtime_ns)` + sha256
  short-circuit contract as the manual Rescan, one stat pass per
  interval) on a bounded background interval
  (`AUTO_RESCAN_INTERVAL_SECONDS` = 30 s) so added / changed /
  removed tables show up in the index and the view without a manual
  F5. No OS file-watcher API - polling only, cross-platform. The
  persisted on/off flag lives in the master state
  (`master-settings.json` schema 6 -> 7, `auto_rescan`, strict
  bool, documented default on; schema-6 documents promote on load,
  a schema-6 document carrying the field is refused as an unknown
  field) and is toggled by the status-bar "Auto-rescan: on/off"
  button (next to the attach-mode toggle; re-persists on every
  change; a non-bool change raises the named `ValueError` and lands
  in the status line without a state change). The scan pauses on
  trainer entry (the poll tick early-returns, exactly like the MT-24
  analysis worker) and while a picker is open; the interval clock
  restarts on a manual rescan, a folder change, and the
  waiting-view rebuild (trainer round-trip); the tick runs through
  `rescan()`, so added / changed tables are also re-queued for the
  MT-24 background analysis, and the tick carries no status-line
  flash (the waiting line keeps its cadence). Zero load-path effect
  - the MT-9 gate re-checks the table independently at load time.
  Zero catalog effect (no table-parsing change).
- +16 tests (4 in `tests/test_native_master_state.py`: the schema-7
  `auto_rescan` round-trip, the schema-6 document promotion, the
  schema-6-carries-the-field unknown-field refusal, the non-bool
  refusal; 12 in `tests/test_native_master_ui_mt25.py` new: the
  status-bar toggle (present + on/off text, flips the flag and
  persists it, a failed change lands in the status line without a
  state change), the interval clock (a poll after one interval
  re-runs the incremental reconcile so a newly added table shows
  up, without the "Rescanning…" flash; a disabled flag skips it;
  trainer mode skips it; a manual rescan restarts the clock so no
  immediate second pass)).
- Full main suite 4,499 OK / 30 expected skips (4,483 from the
  0.32 content + 16 new MT-25 tests); catalog remeasure
  `blocked-catalog-033-auto-rescan` (3-chunk deep-equal audit over
  the 151 reference tables, 2026-11-08): 151/151 loaded, 0 load
  errors, 117,809 total / 116,756 supported / 60,161 staged /
  103,607 actionable / 12,974 headings / 1,053 blocked - **zero
  delta** vs `blocked-catalog-032-analysis` (per-table
  count/reason/sha changes: 0); feature matrix unchanged (42/42,
  7,475/7,475 over `w4b4-case30-20261020081722Z`); AP-11 0/6,143.
  VERSION bumped to 0.33 with the changelog entry in the same
  change. The 0.33 build `native-20261108T200230Z-b0167049` was
  cut from `main` @ `6e71739` (2026-11-08): in-build suite 4,499
  OK / 30 expected skips, `ce_inputs: []`, `runtime_unverified`
  deliberately kept per gate; source ZIP
  `CT2Trainer-0.33-source.zip` sha256
  `4528d1d0f2ee269fb2ee7ec470d9e9711b3c284bffe6cf582f7dafa7431756f2`
  (14,433,388 bytes), portable ZIP
  `CT2Trainer-0.33-windows-portable.zip` sha256
  `5e0244791b6f31a2e2219d5c33541c978ca4c0d399c8e7a234cb0c16e8ccb3d7`
  (49,703,149 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `59961d511d3964b075c968a3c577117ffa235970d65976f66d7e34e0eae010a9`,
  16,968,879 bytes, ships next to the converter).

### 0.32 content: Master Trainer per-table entry count + blocked count (background plan analysis) (MT-24) (2026-11-06, root-direct on `main`)

0.32 bundles the per-table entry count + blocked count of the Master
Trainer waiting view (the adopted 0.32 candidate from the online
evaluation recorded in `master_trainer/ROADMAP.md`, the "0.32
per-table entry count + blocked count (background plan analysis)"
section - FLiNG per-trainer "N Options" / option-count metadata,
game-trainer-manager (Karasukaigan) organize/search workflows, Cheat
Happens Trainer Manager v2 inspect-before-load lineage). Adopted:
MT-24 - the entry-count / blocked-count columns deliberately
deferred in 0.26/0.27/0.29/0.30/0.31 ("they need background
plan-analysis infrastructure"); this release ships that
infrastructure. Deliberately deferred (documented, unchanged
candidate): the MT-21 multi-column trainer grid.
- **MT-24 per-table entry count + blocked count (background plan
  analysis):** the waiting-view tree gains two columns between
  Detail and Size - Entries (the actionable record count of the plan
  compile: the supported script / value records, i.e. the real cheat
  options) and Blocked (the blocked record count of the same
  analysis). The analysis runs in the background: one daemon thread
  (`master_trainer/analysis_worker.py`, queue limit 64, dedupe by
  table content sha, only tables with a bound process name are
  queued) through the tested `compile_table` plan path - no Lua
  execution, no target attach, the same static proof the corpus
  audit uses. The columns show "..." while pending and "-" on a
  named compile failure, the counts once analyzed; a blocked count >
  0 appends the bounded "N blocked" note to the detail column after
  the pin marker. Results persist in `table-analysis.json` (schema
  1, under the state home, keyed by table content sha256,
  LRU-bounded to 1024 entries, top-8 blocked reasons per table,
  200-char error detail) - a content change re-analyzes, an
  unchanged table reuses the cached entry; the pure decision layer
  is `master_trainer/table_analysis.py` (`counts_from_plan` /
  `blocked_reasons_from_plan` / `ok_analysis` / `failed_analysis` /
  `AnalysisStore` with strict key-set + checksum + timestamp +
  count validation, `AnalysisRefusal`). The worker is not
  auto-started: the waiting view owns the lifecycle (start / resume
  + queue at the end of the view build, pause on trainer entry after
  the attach gate, stop + clear on close); the meta line shows the
  live `analyzing N table(s)` figure while the queue has work; the
  MT-22 table-details window gains the analysis block
  (`table_details.py` `analysis` kwarg): pending / `N entries
  (M blocked) of T records` + top blocked reasons / `failed:
  <reason>`. Display-side observation only - it never blocks,
  alters, or delays the MT-9 load gate, which re-checks the table
  independently at load time. Zero catalog effect (no table-parsing
  change).
- +69 tests (57 in `tests/test_native_master_analysis.py` new: the
  pure counts / reasons builders, the ok / failed analysis
  builders, the store's strict validation (unknown fields, wrong
  sha, bad counts, checksum mismatch), LRU eviction by
  `analyzed_at` with sha tie-break, the refusal codes, and the
  `active_workers()` registry lifecycle (registered on
  `start()`, unregistered when the thread exits); 12 in
  `tests/test_native_master_ui_mt24.py` new: the column wiring +
  pending / failed / pinned / group-row shaping, the queue
  discipline (unbound tables never queued, rescan re-queues on
  content change only), the details-window analysis rows, the
  trainer-entry pause, the close stop + reference clear, the
  window-created default worker with the real compile path).
- Cross-module test-isolation fix (root-caused 2026-11-07 while
  chasing the full-suite failures): the master-UI window tests
  start the MT-24 background worker at waiting-view build but
  never stopped it - every window test leaked a live worker thread
  running real `compile_table` work. The leaked threads saturated
  the process (a 4-module reproduction run took 2,594 s with 10
  failures, all named wall-clock budget violations in modules 0.32
  does not touch - `ScanMiss: Module inventory exceeds its
  count/time bound`, `Lua cumulative broker deadline exceeded`,
  `Shared restoration deadline exceeded` - while every failing
  module passes in isolation). The worker now registers in the
  module-level live-worker set on `start()` (unregistered when its
  thread exits; `active_workers()`), and the shared Tk test
  teardown (`tests/native_tk_teardown.py::force_root_release`)
  stops every live worker before releasing the root - idempotent
  and bounded (the daemon thread can never block process exit), a
  no-op for non-master UI tests. Verified: the same reproduction
  plus mt13/mt16 now runs 158 tests in 43 s, all green
  (`ct2_verify_combo_032_fixed.log`).
- Full main suite 4,483 OK / 30 expected skips (4,414 from the
  0.31 content + 69 new MT-24 tests); catalog remeasure
  `blocked-catalog-032-analysis` (3-chunk deep-equal audit over the
  151 reference tables, 2026-11-06): 151/151 loaded, 0 load errors,
  117,809 total / 116,756 supported / 60,161 staged / 103,607
  actionable / 12,974 headings / 1,053 blocked - **zero delta** vs
  `blocked-catalog-031-status` (per-table count/reason/sha
  changes: 0); feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped to
  0.32 with the changelog entry in the same change. The 0.32 build
  `native-20261108T100731Z-a1d311e5` was cut from `main` @
  `bfcc3a3` (2026-11-08): in-build suite 4,483 OK / 30 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept
  per gate; source ZIP `CT2Trainer-0.32-source.zip` sha256
  `f6cae57590d083e37308bc4a03b1046b8186617bdb0f98c88c9bc324404493d9`
  (14,426,224 bytes), portable ZIP
  `CT2Trainer-0.32-windows-portable.zip` sha256
  `3a7980ba04f60f7cb93edce3cf5c723ba609ff55a00b1f866079101d3b7bc986`
  (49,699,633 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `6dc34408c8e5ecec1c2215c45da27ea22cc5c5ce5a9629267778b172d44d3485`,
  16,966,114 bytes, ships next to the converter). The first build
  attempt `native-20261108T090044Z-5b70a3af` (preserved) failed the
  in-build suite in `test_native_master_ui_mt23` with
  PermissionError [WinError 32] on a fixture unlink while the
  MT-24 analysis worker still held the table file open; the
  test-only worker-guard commit `bfcc3a3` stops the worker via the
  shared `_stop_analysis` guard before fixture mutations in the
  affected mt23 window tests, and the re-run full main suite on the
  final tree is green (4,483 OK / 30 expected skips).

### 0.31 content: Master Trainer per-table live status + color coding + status filter (MT-23) (2026-11-05, root-direct on `main`)

0.31 bundles the per-table live status of the Master Trainer waiting
view (the adopted 0.31 candidate from the online evaluation recorded
in `master_trainer/ROADMAP.md`, the "0.31 per-table live status +
color coding + status filter" section - FLiNG per-trainer "Game
Version" / "Last Updated" / option-count metadata, Game Cheats
Manager (dyang886) smart launcher, game-trainer-manager
(Karasukaigan) organize/search workflows, CheatDeck (SheffeyG) Steam
Deck launch options - the documented MT-7 route). Adopted: MT-23.
Deliberately deferred (documented, unchanged candidates): the MT-21
multi-column trainer grid and the entry-count / blocked-count
columns (they need background plan-analysis infrastructure).
- **MT-23 per-table live status + color coding + status filter:**
  the waiting-view Status column shows the table's state right now,
  not only the cached state of the last scan - one bounded `stat`
  per visible row per render against the index entry: `ok` /
  `running` (a bound process is up, the table loadable) /
  `changed` (the file drifted since the last scan) / `missing`
  (the file is gone) / `unreadable` (the last scan could not
  read/parse it, the named detail surfaces); cheapest fact first,
  live facts outrank the cached scan state - the same order the MT-9
  gate proves at load time. Rows are color coded (the default colors
  for ok / running, amber #e5c07b for changed, red #ff7b72 for
  missing / unreadable - the two tree tags configured in the
  waiting view), and the persisted "Status: all / ok / attention"
  header cycle (between the view button and the filter entry)
  filters the list to the loadable rows or to the rows the gate
  would refuse right now. `master-settings.json` schema 5 -> 6:
  `view_status` (one of `VIEW_STATUS_FILTERS`, mirrored by
  `table_status.VIEW_STATUS_FILTERS`); schema-5 documents promote
  with `view_status=""`, a schema-5 document carrying the field is
  refused as an unknown field (the MT-11/15/16/18 discipline).
  `MasterApp.set_view_settings` gains the 4th parameter
  `status_filter` (validated + re-persisted; every existing change
  point passes the current mode through, so sort/view/filter
  changes never reset the status filter); `_visible_tables()`
  applies the status filter between the query filter and the pin
  float; the meta line gains the active `status filter: X` part and
  the live `attention: N` count (how many indexed tables the MT-9
  gate would refuse right now - shown only when N > 0). The pure
  decision layer is `master_trainer/table_status.py`
  (`row_file_status` / `row_status` / `row_tag` /
  `filter_rows_by_status`, `ATTENTION_STATUSES`,
  `VIEW_STATUS_FILTERS` - no OS access, no index mutation); the
  in-app `ui_flow_text()` and the reviewable `master_trainer/UI.md`
  document the new header control, the live Status column and the
  persistence row.
- +28 tests (4 schema-6 state in `tests/test_native_master_state.py`
  + 24 in `tests/test_native_master_ui_mt23.py` new: the pure layer
  - the live file state per fingerprint, the running-loses-to-
  attention contract, the tag per code, the filter reshaping per
  mode + the named refusal, the constant mirror against the state
  schema; the Tk wiring - the cycle / persist / restore, the other
  UI changes keeping the mode, the live changed / missing flags +
  tags, the ok / attention row shaping, the meta line).
- Full main suite 4,414 OK / 30 expected skips (4,386 from the
  0.30 content + 28 new MT-23 tests); catalog remeasure
  `blocked-catalog-031-status` (3-chunk deep-equal audit over the
  151 reference tables, 2026-11-05): 151/151 loaded, 0 load errors,
  117,809 total / 116,756 supported / 60,161 staged / 103,607
  actionable / 12,974 headings / 1,053 blocked - **zero delta** vs
  `blocked-catalog-030-details` (per-table count/reason/sha
  changes: 0); feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped to
  0.31 with the changelog entry in the same change. The 0.31 build
  `native-20261105T080853Z-2e7f50a5` was cut from `main` @
  `2def12f` (2026-11-05): in-build suite 4,414 OK / 30 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept
  per gate; source ZIP `CT2Trainer-0.31-source.zip` sha256
  `3bab9648208f6ed4cbafa919991cab19c7921597ac2075c5c8b964e17258c0f9`
  (14,398,817 bytes), portable ZIP
  `CT2Trainer-0.31-windows-portable.zip` sha256
  `df5581ec5e8b0c0b99abdf35b914f08ec138b4470234b48c615304419a970839`
  (49,679,202 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `811c0f85c143b632dd182646282ddb32c3293513a665eb62c8055f74f9c89dcb`,
  16,948,380 bytes, ships next to the converter).

### 0.30 content: Master Trainer table details + live load-gate preview (MT-22) (2026-11-04, root-direct on `main`)

0.30 bundles the table-details inspection of the Master Trainer
waiting view (the adopted 0.30 candidate from the online evaluation
recorded in `master_trainer/ROADMAP.md`, the "0.30 table details +
load-gate preview" section - FLiNG per-trainer version / "Last
Updated" metadata, game-trainer-manager organize/search workflows,
Game Cheats Manager .ct handling FAQ, Cheat Happens Trainer Manager
v2 portable + last-used pinning). Adopted: MT-22. Deliberately
deferred (documented, unchanged candidates): the MT-21 multi-column
trainer grid, the entry-count / blocked-count columns and the
per-table status / color-coding.
- **MT-22 table details + live load-gate preview:** right-clicking a
  waiting-view row offers "Table details" first - a read-only
  Toplevel (title "Table details - <rel>", transient to the root,
  non-resizable, Close button) with the indexed facts for the
  table: path, folder, size, modified, bound processes, index
  status (ok / unreadable: <reason>), pin state, last used (the
  persisted UTC timestamp or "never"), running PIDs (deduped,
  sorted, "not running" when none), content sha256 (last scan -
  first 12 hex + "...") - plus the on-demand `gate_table_for_load`
  re-check: the same pass MT-9 runs at load time, so a refusal
  shows the stable named code + displayable detail (a stale /
  changed / unreadable table is explained at inspection time, not
  only at load time); a passing gate proves the file matches the
  last scan. One window (a second open lifts + focuses the open
  window instead of duplicating); closed on trainer entry with the
  rest of the waiting view; no index entry leaves a named status
  line instead of a window. The row builder is pure in
  `master_trainer/table_details.py` (`format_size` / `format_mtime`
  / `gate_line` - "not checked" / "OK (loadable - the file matches
  the last scan)" / "<code>: <detail>", named fallbacks;
  `table_detail_lines` - the 11 ordered (label, value) rows); the
  only I/O is the bounded gate re-check under the load limit. The
  in-app `ui_flow_text()` and the reviewable
  `master_trainer/UI.md` document the new row-menu entry (keyboard
  map + table-tree section).
- +16 tests (`tests/test_native_master_ui_mt22.py` new: the pure
  builder - all facts in order, the unreadable entry + named
  fallbacks, the no-bound-processes label, the deduped/sorted PIDs,
  the size / mtime / gate-line formatters with boundaries; the Tk
  wiring - the menu order through a recording `tk.Menu` subclass,
  the details command opening the window for the row, the indexed
  facts incl. the live "OK (loadable...)" gate line, lift on second
  open, trainer-entry close, the named refusal display, the
  last-used timestamp).
- Full main suite 4,386 OK / 30 expected skips (4,370 from the
  0.29 content + 16 new MT-22 tests); catalog remeasure
  `blocked-catalog-030-details` (chunked 64x3 audit over the
  151 reference tables, 2026-11-04): 151/151 loaded, 0 load errors,
  117,809 total / 116,756 supported / 60,161 staged / 103,607
  actionable / 12,974 headings / 1,053 blocked - **zero delta** vs
  `blocked-catalog-029-trainer-focus` (per-table count/reason/sha
  changes: 0); feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped to
  0.30 with the changelog entry in the same change. The 0.30
  build `native-20261104T131114Z-11522f68` was cut from `main` @
  `2fbca94` (2026-11-04): in-build suite 4,386 OK / 30 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept
  per gate; source ZIP `CT2Trainer-0.30-source.zip` sha256
  `091b379c132e277c19f519705dcccc4c0817e8e7e614e5baf2f14bbe3fe414a3`
  (14,387,690 bytes), portable ZIP
  `CT2Trainer-0.30-windows-portable.zip` sha256
  `f4476bb08e3e65e6db9cd35bfe7a72408a555b8525bd6a10f8b794f943083d54`
  (49,669,933 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `9d0a525a78dfbfffb906261ad42e435c5414cb6cb0189dd78c73910063f67643`,
  16,940,058 bytes, ships next to the converter).

### 0.29 content: Master Trainer UI/UX revamp (MT-19/20) (2026-11-04, root-direct on `main`)

0.29 bundles the UI/UX revamp of the Master Trainer (the user field
request of 2026-11-04: when a process is identified and the trainer
attaches, the waiting table list must shrink/collapse so the
trainer items get maximum space; the UI should be generally more
accessible; and the UI flow should be documented so it can be
reviewed and improved). The request was evaluated against the local
shared-root trainer handoff (the root cause: the waiting-view
widgets are packed directly on the shared root and are never
destroyed on trainer entry, so the table list keeps sharing the
window with the trainer rows) plus the standing trainer-manager UI
evaluations (Trinity "hotkeys, profiles" - saved per-game
configurations, corroborated by the standing user requirement "merkt
sich das einmal eingestellte", already covered by
MT-6/11/15/16/18; Cheat Happens AURORA "easily accessible for the
games you are currently playing" - discoverability; the keyboard-
shortcut databases - a documented shortcut map is a recognized
app-UX baseline; the WCAG / platform accessibility guidance -
descriptive labels, keyboard operability, no reliance on a single
input path; see the Master Trainer ROADMAP "0.29 trainer-focus +
discoverability" section). Adopted: MT-19, MT-20. Deliberately
deferred (documented candidate MT-21, separate cycle): the multi-
column trainer grid - the single-column canvas grid is the
validated touch-first design (`ui_rows.py` pure row model +
`ui_layout.py` + the 1-D hit-testing, exhaustively tested and
shared with the standalone trainer); a column layout rewrites the
pure row model, the pagination and the 2-D hit-testing and changes
the standalone trainer as well.
- **MT-19 trainer-focus mode:** the whole waiting view now lives in
  one container frame (`MasterWindow._waiting_frame`,
  `fill=both expand=True` on the shared root) - the header
  (title, filter, sort/view cycles, repo link, Load table / Change
  folder / Rescan / UI flow / Close), the folder/meta/running
  lines, the table-tree frame and the status bar are all its
  children. `_enter_trainer()` destroys the container immediately
  after the engine is up (before the `TrainerWindow` is built) and
  drops every waiting-view widget reference, so the trainer row
  grid owns the full window instead of sharing it with the table
  list, and the poll loop / handlers never touch a destroyed
  widget (the poll tick already early-returns in trainer mode). The
  trainer-constructor failure path rebuilds the waiting view before
  `_fail_trainer_start()` so the waiting loop and its loop guard
  stay consistent; `_back_to_master()` is unchanged (destroy-all +
  rebuild). The open UI-flow Toplevel is closed with the teardown.
- **MT-20 discoverability:** the module function `ui_flow_text()`
  (headless-testable) is the plain-language UI-flow document - the
  same content as the reviewable `master_trainer/UI.md` in the
  package (ships in the source ZIP through the existing `.md`
  allowlist in `tools/native_build.py`); the new "UI flow" header
  button opens it in a read-only Toplevel (single window: a second
  click lifts + focuses the open window instead of duplicating; the
  window is transient to the root and closed on trainer entry). F5
  re-scans the folder from anywhere in the waiting view (root
  binding, guarded no-op in trainer mode exactly like the existing
  "/" binding). The table tree takes the initial focus on build
  (`focus_set` at the end of `_build_waiting_view`), so arrow keys
  and Enter work immediately without a first click. The "Retry
  load" re-arm moves out of the root-level button below the status
  strip into the status bar next to the attach toggle and the
  Recent button.
- +13 tests (`tests/test_native_master_ui_mt19.py` new: container
  parenting, the collapse through the patched handoff, the
  constructor-failure rebuild, the back-to-master fresh frame, one
  real-`TrainerWindow` case, the flow-document content, the
  read-only Toplevel + lift-on-second-click, the trainer-entry
  close, the F5 contract in both modes, the initial-focus spy, the
  retry-bar placement).
- Full main suite 4,370 OK / 30 expected skips (4,357 from the
  0.28 content + 13 new MT-19/20 tests); catalog remeasure
  `blocked-catalog-029-trainer-focus` (chunked 64x3 audit over the
  151 reference tables, 2026-11-04): 151/151 loaded, 0 load errors,
  117,809 total / 116,756 supported / 60,161 staged / 103,607
  actionable / 12,974 headings / 1,053 blocked - **zero delta** vs
  `blocked-catalog-028-pin` (per-table count/reason/sha changes:
  0); feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped to
  0.29 with the changelog entry in the same change. The 0.29
  build `native-20261104T094808Z-50af0517` was cut from `main` @
  `de3e4ff` (2026-11-04): in-build suite 4,370 OK / 30 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept
  per gate; source ZIP `CT2Trainer-0.29-source.zip` sha256
  `2f5ce6e446f8d9885cd653580b5e194a2a0fc524eba7b5f684fe1f1a0e1da3d4`
  (14,378,934 bytes), portable ZIP
  `CT2Trainer-0.29-windows-portable.zip` sha256
  `98c63c368bc2cccd68335e9db94a3b897abbbb815730c97912e3068805fad226`
  (49,667,528 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `88e6ee99aa4c46973945e462ca956977e9942a1e8b30630aa2570107540f2de8`,
  16,937,063 bytes, ships next to the converter).

### 0.28 content: Master Trainer pinned/favorite tables (MT-18) (2026-11-03, root-direct on `main`)

0.28 bundles the pinned/favorite tables feature for the Master
Trainer (the adopted 0.28 candidate from the 0.27 follow-up online
evaluation recorded in `master_trainer/ROADMAP.md` - VGC Shelf
("sort, pin, archive"): pinning as a first-class feature; with
~151 indexed tables the ones the user touches daily deserve a
permanent place at the top). Deliberately deferred (documented):
entry-count / blocked-count columns (the catalog numbers belong to
the local tooling, not the waiting view) and per-table status /
color-coding (the indexed Status column plus the running-PID
markers already carry the state; a status taxonomy would be a
feature in its own right).
- **MT-18 pinned / favorite tables:**
  `master-settings.json` schema 4 -> 5: `pinned_tables` (relative
  table paths, most recent pin first, capped at
  `PINNED_TABLES_LIMIT` = 25, each a non-empty string within the
  `_MAX_TABLE_PATH` bound). Schema-4 documents promote on load
  with `pinned_tables=[]`; a schema-4 document carrying the field
  is refused as an unknown field (foreign schema, never silently
  promoted - the same discipline as MT-11/15/16). The pure
  `table_filter.pin_tables` reshaping of the already-sorted-and-
  filtered row set (never adds or drops tables): pinned rows first
  in pin order (casefolded comparison, a duplicated pin path never
  duplicates the row), the remainder keeps the input order, pin
  paths not in the row set (filtered out or gone) ignored. UI: the
  row context menu gains "Pin to top" / "Unpin"
  (`_toggle_table_pin` -> `MasterApp.set_table_pinned`, named
  `ValueError`s for cap / already pinned / not pinned, immediate
  persist through `persist_state`); `MasterApp.is_table_pinned`
  (casefolded) feeds both the menu label and the marker; a pinned
  table floats to the top of the list view and to the top of its
  process group in the grouped view (the pin set is applied after
  filter + sort, before the MT-17 grouping); the pin marker lives
  in the detail column ("pinned" / "pinned - PID ..."), the first
  column stays the bare relative path (the row identity
  `_table_selected_rel`, the double-click and the load paths key
  off); a named refusal lands in the status line without a state
  change or a crash. +15 tests
  (`tests/test_native_master_state.py` +4,
  `tests/test_native_master_table_filter.py` +4,
  `tests/test_native_master_ui_mt18.py` new +7).
- Full main suite 4,357 OK / 30 expected skips (4,342 from the
  0.27 content + 15 new MT-18 tests); catalog remeasure
  `blocked-catalog-028-pin` (chunked 64x3 audit over the 151
  reference tables, 2026-11-03): 151/151 loaded, 0 load errors,
  117,809 total / 116,756 supported / 60,161 staged / 103,607
  actionable / 12,974 headings / 1,053 blocked - **zero delta** vs
  `blocked-catalog-027-view` (per-table count/reason/sha changes:
  0); feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped to
  0.28 with the changelog entry in the same change. The 0.28
  build `native-20261103T161621Z-ea8fde2f` was cut from `main` @
  `d7f4cf0` (2026-11-03): in-build suite 4,357 OK / 30 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept
  per gate; source ZIP `CT2Trainer-0.28-source.zip` sha256
  `13f4b2222a83f9e4588d388b4120beaf8018a091a05364029ae2a950c0dabb1a`
  (14,363,765 bytes), portable ZIP
  `CT2Trainer-0.28-windows-portable.zip` sha256
  `d656835a69ece75ff6adaa5ce766385327fb9ec08d89837ad772425dafe91ce3`
  (49,658,473 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `c12dcea5bb8a609dae4df36f44827ab5269c9e1015cb723067ed98dc100bf99b`,
  16,929,732 bytes, ships next to the converter).

### 0.27 content: Master Trainer waiting-view settings persistence (MT-16) + process-grouped waiting view (MT-17) (2026-11-03, root-direct on `main`)

0.27 bundles the waiting-view settings package for the Master
Trainer (follow-up online evaluation recorded in
`master_trainer/ROADMAP.md`, "0.27 waiting-view settings +
process groups" - playR ("ratings, lists, statuses, filters,
sorting and statistics"), Universal Game Launcher ("powerful
filters and bookmarks"), GamesList Manager ("sortable columns,
color-coded status, search"), Game Cheats Manager; the standing
user requirement that the waiting view is configurable and
remembers what was set once; both items deliberately deferred in
0.26 are adopted). Deliberately deferred (documented):
entry-count / blocked-count columns (the catalog numbers belong
to the local tooling, not the waiting view) and per-table status
/ color-coding (the indexed Status column plus the running-PID
markers already carry the state; a status taxonomy would be a
feature in its own right).
- **MT-16 persisted waiting-view settings:**
  `master-settings.json` schema 3 -> 4: `view_filter` (the raw
  filter entry text, at most `VIEW_FILTER_MAX` = 200 characters,
  "" = no filter), `view_sort` (one of the table_filter sort
  modes, mirroring `table_filter.SORT_MODES`) and `view_mode`
  ("list" flat rows / "process" grouped by bound process name,
  mirroring `table_filter.VIEW_MODES`). Schema-1/2/3 documents
  promote on load with the documented defaults ("" / "name" /
  "list"); a schema-3 document carrying a view_* field is
  refused as an unknown field (foreign schema, never silently
  promoted - the same discipline as MT-11/MT-15). The
  format-level constants live in `master_state` (the
  attach-mode pattern); a test pins the mirror against the pure
  layer. `MasterApp.set_view_settings(filter_query, sort_mode,
  view_mode)` validates with named `ValueError`s (unknown sort /
  view mode, non-string or over-long filter) and re-persists
  immediately; the window restores all three from the persisted
  document at construction; every UI change point re-persists
  (filter `<KeyRelease>`, sort cycle, view cycle, Esc clear).
  +4 state tests (`tests/test_native_master_state.py`) + 5 UI
  tests (`tests/test_native_master_ui_mt16.py`).
- **MT-17 process-grouped waiting view:** the pure
  `table_filter.group_tables_by_process` reshaping of the
  already-sorted-and-filtered row set (never adds or drops
  tables): one parent row per casefolded bound process name (a
  table bound to several names appears once under EACH of them),
  the tables without a bound name under `UNBOUND_PROCESS_LABEL`
  ("(no process binding)") last, bound groups casefolded-sorted,
  within-group order = the caller's sort order. The "View:
  list/process" cycle button sits between the sort button and the
  filter entry (persisted through MT-16); the tree
  (`show="headings"`) renders the group label + "N table(s)"
  count into values[0] of the parent row (the text item is
  invisible with headings); the children through
  `_insert_table_row`. Group rows are display-only -
  `_is_table_row` (parent exists, or top-level in the flat
  view) gates the double-click, the Enter selection
  (`_table_selected_rel`) and the row context menu, so a group
  row never loads; the children load through the ordinary MT-10
  path. +8 pure tests
  (`tests/test_native_master_table_filter.py`) + 5 UI tests
  (`tests/test_native_master_ui_mt16.py`).
- Full main suite 4,342 OK / 30 expected skips (4,320 from the
  0.26 content + 22 new MT-16/17 tests); catalog remeasure
  `blocked-catalog-027-view` (chunked 64x3 audit over the 151
  reference tables, 2026-11-03): 151/151 loaded, 0 load errors,
  117,809 total / 116,756 supported / 60,161 staged / 103,607
  actionable / 12,974 headings / 1,053 blocked - zero delta vs
  `blocked-catalog-026-master-ui` (per-table count/reason/sha
  changes: 0); feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped
  to 0.27 with the changelog entry in the same change. The 0.27
  build `native-20261103T145543Z-b29b3688` was cut from `main` @
  `8aa0815` (2026-11-03): in-build suite 4,342 OK / 30 expected
  skips, `ce_inputs: []`, `runtime_unverified` deliberately kept
  per gate; source ZIP `CT2Trainer-0.27-source.zip` sha256
  `264b42d6c42dac1bb434c1d0591e82ac0bec69e61e1a1c75047c6aa58126f40e`
  (14,357,294 bytes), portable ZIP
  `CT2Trainer-0.27-windows-portable.zip` sha256
  `bfcf2abc885122dfa8653fcfd0046323e7112f59c0850958688e36e014ebc135`
  (49,654,613 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `9762c8bdc2298c16bd82779f206d9a885a449261a6428187c3bd2155fc5bf1bc`,
  16,929,639 bytes, ships next to the converter).

### 0.26 content: Master Trainer waiting-view usability MT-13/14/15 + live-target takeover field fix (2026-11-03, root-direct on `main`)

0.26 bundles the waiting-view usability package for the Master
Trainer (user request 2026-11-02/03; feature evaluation recorded
in `master_trainer/ROADMAP.md`, "0.26 waiting-view usability")
with the live-target takeover field fix that already shipped on
`main` (commit `3ffa8fa`; field case 2026-11-03, Indiana Jones
0.22 log: the hotkey-bridge AV left `state.lock` while the game
kept running, so the strict all-dead recovery proof could never
pass and only a manual state-folder delete worked). Adopted:
MT-13/14/15. Deliberately deferred (documented): group-by-process
tree, persisted filter/sort, entry-count / blocked-count columns.
- **MT-13 search / filter / sort:** new pure decision layer
  `table_filter.py` (no OS / index / state access):
  `filter_tables` (empty/whitespace query = the identity, input
  order preserved; otherwise a casefolded substring over the
  table's relative path AND any bound process name - a table
  matches when ANY bound name matches) and `sort_tables` (modes
  name / process / status; the casefolded relative path is the
  universal tie-breaker; in process mode unbound tables sort last;
  unknown mode raises `ValueError` - named refusal). The waiting
  view renders `filter_tables(sort_tables(index.tables(), mode),
  query)`; row identity stays the relative path; the load picker
  and the auto-load path keep the full index. Filter and sort are
  session-only: they survive the trainer round-trip but are never
  persisted. Header filter entry (live re-render; meta line shows
  `filtered: N/M`) + "Sort: name/process/status" cycle button.
  +17 pure tests (`test_native_master_table_filter.py`) + 4 UI
  tests in `test_native_master_ui_mt13.py`.
- **MT-14 keyboard flow:** double-click, Return and KP_Enter load
  the selected row through the MT-10 explicit-load path (named
  refusals included, no new load logic); arrow keys are built into
  the Treeview; "/" focuses the filter from anywhere in the
  waiting view (a no-op in trainer mode); Esc on the filter clears
  it and returns focus to the table list. +3 tests in
  `test_native_master_ui_mt13.py`.
- **MT-15 recent tables + Size / Modified / Last-used columns:**
  `master-settings.json` schema 2 -> 3: `recent_tables`, most
  recent first, capped at `RECENT_TABLES_LIMIT` (10), each item
  `{"path", "at"}` with the persisted UTC timestamp
  `YYYY-MM-DDTHH:MM:SSZ` (strict format, length-bound); schema-2
  and schema-1 documents promote on load with `recent_tables=()`,
  and a schema-2 document carrying the field is refused as an
  unknown field (foreign schema, never silently promoted).
  `MasterApp.remember_recent_table` (prepend / dedup / cap /
  re-persist) is called at all three successful load points (the
  explicit `_start_load` path, the process-picker choice origin,
  the table-picker choice). The meta line shows `recent: a, b, c
  (N more)` (first 3); the status frame gains the "Recent:
  <path>" one-click load button (MT-10 path, width 28); the tree
  gains the indexed Size (compact B/KB/MB), Modified (local
  `YYYY-MM-DD HH:MM`) and Last-used (the stored UTC timestamp)
  columns; the window grows to 1160x600 / minsize 900x420. +13
  tests (`tests/test_native_master_recent.py`) + 5 UI tests in
  `tests/test_native_master_ui_mt13.py`.
- **Live-target takeover field fix** (code on `main` at `3ffa8fa`;
  documented here as 0.26 content): when a stale `state.lock` (or
  stale fence / artifacts) blocks the startup and the owner
  session is proven dead in both observations while ONLY
  target-side identities (session target, shared-lock target,
  journal targets) remain unproven and no other assessment reasons
  exist, all three startup probes yield the user-confirmed live-
  target takeover handle instead of the actionable refusal: the
  recovery archives the stale state byte-for-byte, releases the
  lock, and the new session attaches to the still-running game;
  saved wishes are re-applied (code-patch entries adopt via the
  idempotent current==actual path; AOB entries whose scan pattern
  no longer matches because the game already carries the previous
  session's patch surface as named scan errors with the bounded
  0.22 re-arm). Unprovable or live owners, foreign artifacts or
  any extra reason keep the strict refusal. `recovery.py`
  (`is_target_role` + `RecoveryAssessment.live_target_eligible`
  computed in `assess_recovery`), `recovery_operation.py`
  (`allow_live_target` gate on entry / fresh-reassessment / final
  probe - trainer-side identities must stay proven dead),
  `engine.py` (both handles carry `live_target_takeover`),
  `ui.py` / `master_ui.py` (dedicated "Recover and attach to the
  running game?" prompt). +19 tests (18 new in
  `tests/test_native_live_target_takeover.py` + 1 new foreign-
  artifact actionable-refusal test; 3 behavior tests updated).
- Regression fixes from the 0.26 change: `_meta_text()` had lost
  its `state: <home>` line (re-inserted after the `filtered:`
  block, before the MT-7 attach-gate block);
  `test_empty_state_roundtrip` now expects the schema-3
  `recent_tables: []` payload;
  `test_run_master_reuses_stored_folder_without_picker` persists
  through the current-schema state (by design,
  `master_state_to_bytes` refuses non-current schemas);
  `test_rescan_rerenders_after_content_change` asserts the 7-value
  row (Size / Modified / Last-used). Full main suite 4,320 OK /
  30 expected skips (2026-11-03); catalog remeasure
  `blocked-catalog-026-master-ui` (chunked 64x3 audit over the 151
  reference tables, 2026-11-03): 151/151 loaded, 0 load errors,
  117,809 total / 116,756 supported / 60,161 staged / 103,607
  actionable / 12,974 headings / 1,053 blocked - **zero delta** vs
  `blocked-catalog-026-live-target` (per-table count/reason/sha
  changes: 0); feature matrix unchanged (42/42, 7,475/7,475 over
  `w4b4-case30-20261020081722Z`); AP-11 0/6,143. VERSION bumped to
  0.26 with the changelog entry in the same change. The 0.26 build
  `native-20261103T112811Z-59a6b3d5` was cut from `main` @ `c114ec2`
  (2026-11-03): in-build suite 4,320 OK / 30 expected skips,
  `ce_inputs: []`, `runtime_unverified` deliberately kept per gate;
  source ZIP `CT2Trainer-0.26-source.zip` sha256
  `3d62f80cdfb95d8439d4a2f2150002976795faad313fa75d47aeb4fb92bb49bd`
  (14,348,462 bytes), portable ZIP
  `CT2Trainer-0.26-windows-portable.zip` sha256
  `49be1d286999ed175737edb073c5ab83533c40cccc7e636685a256a0b07004b3`
  (49,653,968 bytes; the frozen `CT2Trainer-Master.exe` sha256
  `895f937ed5c228c09b97edba28aa9dc4ad228abd58585f73080f40ab265bc031`,
  16,925,677 bytes, ships next to the converter).

### 0.23 Master Trainer roadmap complete + 0.23 release (2026-11-01, branch `native-0.23-master-roadmap` @ `b2d0344` + load-gate branch `native-0.23-load-gate` @ `98a9226`, main @ `6e3ec98`, build `native-20261101T145310Z-a160bae4`)

The remaining roadmap items MT-6/MT-7/MT-8 landed (two lane
subagents: `lane-mt8-frozen-entry` merge `deed3c5`,
`lane-mt67-sidecar-deck` merge `cee58b7`; root integration
`b2d0344`) together with the waiting-view observability work and the
ask-on-first-start table-folder parameter. No new trainer
functionality: the Master stays a wrapper around the tested engine.

- **MT-8 (frozen Master entry point, `tools/native_master.py` +
  `tools/native_build.py` build() area + `tests/test_native_master_frozen.py`
  +8):** the frozen `CT2Trainer-Master.exe` (PyInstaller onefile,
  `--windowed`, icon `src/ct2trainer/assets/Master_Trainer.ico`);
  argparse CLI mirroring the `master` subcommand exactly (optional
  positional `folder`, `--state-dir`, `--debug-log`, `--poll-ms`,
  `prog="CT2Trainer-Master"`); lazy `master_ui` import inside
  `main()` after argument parsing so `--help` (SystemExit 0) and the
  named exit-2 refusals (`folder not found` incl. file-as-folder,
  `--poll-ms must be a positive integer`) never touch tkinter or
  create any window (pinned by a `sys.modules` assertion).
  `build()` freezes the master after the converter through the same
  `freeze()` machinery (EXCLUDED set, hidden imports, NASM
  embedding) with **no `CT2BASE1` marker** (that marker is exclusive
  to the converter's template stub; the master consumes no
  templates); `inventory(master)` runs the CE-content scan, the
  master is the third entry of `payload-inventory.json` (template,
  converter, master), joins the `build.json` outputs and the
  portable ZIP next to `CT2Trainer-Converter.exe`, and gets a
  short "Also in this ZIP" README paragraph. `source_files()`
  admits `tools/native_master.py` via the existing `native_*.py`
  glob (pinned by test); `scripts/Build-Native.ps1` needs no change
  - its single `build --output` call emits the new EXE and ZIP
  entry. **The Master Trainer is now part of every build.**
- **MT-6 (per-table settings sidecar,
  `src/ct2trainer/native/master_trainer/settings_sidecar.py` +
  `tests/test_native_master_settings_sidecar.py` +17):**
  `MasterSettingsStore` keyed by the table **content sha256**
  (never by path - table identity survives folder moves; MT-5
  discipline: sidecars under the state home only), layout
  `<state home>/settings/<table_sha256>.ct2trainer.json` (the name
  ends with `.ct2trainer.json` so the existing `SettingsModel.save`
  contract accepts it unchanged; the path is built only from the
  validated 64-char lowercase hex sha + fixed relative layout, so
  path traversal is impossible - pinned by test). `load_for(table_sha256,
  known_record_ids, *, switch_ids=None, process_name=None)` is
  total: success `(document, [])`, absent file `(None, [])`
  (normal), `SettingsRejection` `(None, reasons)` displayable
  verbatim (caller shows, never silently defaults - the
  `settings_model` contract), structural `SettingsError`
  `(None, [named reason])`. `save_for(document, table_sha256)`
  derives `known_record_ids` as the union of the document's own id
  sets and refuses an all-empty draft with the named
  `nothing to persist` (no default file written); store-boundary
  refusals raise named `MasterSettingsRefusal`. On-disk bytes equal
  `document_to_json(document)` exactly (byte-stable, pinned by
  test). The tested `SettingsModel` is reused unchanged. UI wiring
  (root): `MasterApp.settings_store` property; restore on load in
  `_enter_trainer` (plan record ids as the known-id set,
  `process_name` from the plan; a refused stored document is shown
  via a named warning and the session continues without it), save on
  close in `_persist_sidecar` from both `_back_to_master` and
  `close()` (best effort; the named "nothing to persist" refusal
  never breaks the session lifecycle). The on/off wish persistence
  itself stays on the engine state store (MT-4, unchanged).
- **MT-7 (SteamOS / CheatDeck target route,
  `src/ct2trainer/native/master_trainer/steamdeck_route.py` +
  `tests/test_native_master_deck_route.py` +13):** the
  *documented-route surface* only - deliberately NOT a Linux attach
  backend. `AttachRoute` frozen dataclass
  (`platform` / `attach_available` / `route_name` / `detail`);
  `detect_platform()` (sys.platform: `win32` -> windows, `linux*` ->
  linux, else other); `attach_gate(platform=None)` - windows ->
  available through the unchanged `native-windows-engine` path,
  linux/other -> unavailable, `steamdeck-proton-wrapped` with the
  single shared `STEAMDECK_ROUTE_TEXT` (Proton-wrapped standalone
  CT2Trainer Windows trainer EXE, CheatDeck-compatible; the
  Linux/SteamOS Master runs detection + table index + waiting UI
  only; the owned Linux attach backend remains a later work item;
  fail-closed, no silent fallback); `require_engine_attach` raises
  the named `DeckAttachUnavailableError(ValueError)` carrying that
  text; `route_text` gives the displayable status-line hint. Pure
  stdlib, imports cleanly on Linux, platform parameterized so the
  linux/other paths are testable without mocking; a source
  inspection test pins the absence of any Windows-only API surface.
  UI wiring (root): the gate runs at the top of `_enter_trainer`
  before any engine work (a refusal shows the named error, fails
  the load through the orchestrator's `fail_load` path so the loop
  guard remembers it); the waiting view shows the route hint
  permanently in the metadata line on non-Windows. The real Deck
  protocol run with exact build hashes
  (`tests/deck/compatibility-matrix.md`) stays root/user field
  work.
- **Waiting-view observability (root, `orchestrator.py` +
  `master_ui.py`):** `TickOutcome.running` carries the live
  bound-process list (stable name/PID order) from every tick path
  (no-match, choosing-stable, deferred, all-unreadable, auto-load
  request, snapshot failure default); the waiting view gains a
  compact metadata line (table counts, bound process names, last
  scan time, the state home location) and a live "Running now" line
  (`Game.exe (PID 7)` per bound name, "(none of the bound
  processes)" when idle); table rows for a running process are
  marked `running` with their PIDs; the tree re-renders only when
  the visible (name, PID) set changes. +6 orchestrator tests
  (TickRunningFeedbackTests), +5 UI tests.
- **Ask on first start for the table folder** (CT source directory
  parameter; root, new `master_state.py` + `master_ui.py`
  `run_master` + `tests/test_native_master_state.py` +15 + 3 UI
  tests): the last-used table folder persists as
  `master-settings.json` in the state home (schema 1, canonical
  JSON payload with sha256 checksum envelope, 1 MiB size bound,
  foreign-schema/unknown-field/tampered-checksum/out-of-bounds
  refusals named `MasterStateRefusal`; tolerant load returns None
  for absent or refused documents - a fresh first start, never a
  silent reset). Folder resolution: an explicit `folder` argument
  (CLI `master` subcommand or frozen EXE) always wins and becomes
  the new persisted folder; without one, the stored folder is
  reused when it still exists; only a genuinely first start (or a
  stale stored folder) shows the directory picker. `MasterApp`
  gains `state_path()` / `persist_folder()` (persisted on start,
  on rescan-triggered folder changes via `set_folder`).
- **Package docs:** `ROADMAP.md` MT-6/7/8 rows done with exit
  evidence + recorded open design decisions (ask-on-first-start,
  MT-7 scope); `CONCEPT.md` status / waiting-mode / CLI / sidecar /
  platform-strategy / icon sections updated; `__init__.py` exports
  the new `master_state` / `settings_sidecar` / `steamdeck_route`
  surface.

- **MT-9 (load-time table compatibility & size gate, branch
  `native-0.23-load-gate`, merge `98a9226`):** `table_gate.py`
  `gate_table_for_load` re-proves one table file against its index
  entry at the moment the load is requested (auto-load or picker):
  missing file / not a regular file / stat-or-read failure / empty /
  over the 32 MiB load limit (33,554,432 bytes - the bound the table
  parser and the plan compiler enforce) / changed since the last
  scan (named stale refusal: Rescan refreshes the index and re-arms;
  also keeps the MT-6 sidecar keying - the table content sha256 -
  consistent with what the trainer loads) / not loadable by the
  tested `read_table` parser (malformed XML, DTD/entity input,
  unparseable legacy binary - the `LegacyCTError` named error passes
  through displayable) / changed during analysis. Cheapest-first
  ordering (no parser call for a stat-level refusal); every refusal
  a stable named code + displayable detail. The default plan
  compiler (master_ui.py) raises the named `TableLoadGateRefusal`,
  so a table load failure is graceful even when the target process
  was found: no crash, named error dialog + status line, the
  orchestrator's fail-closed loop guard records the exact (name,
  PID) pair (no hot-retry), Rescan / Retry load re-arm, and the
  orchestrator tick no longer re-issues the picker for a failed pair
  (named suppression until an explicit retry). `__init__.py` exports
  the gate surface; ROADMAP.md MT-9 row + CONCEPT.md waiting-mode
  gate bullet. Tests: new `tests/test_native_master_table_gate.py`
  +16 (pass with exact size+sha, sub-folder, ok-result shape, every
  named refusal code, no-parser-call proofs, change-during-analysis,
  refusal exception contract, stable codes),
  `tests/test_native_master_orchestrator.py` +2 (gate refusal via
  auto-load and via picker through the same loop guard, suppression
  + retry re-arm), `tests/test_native_master_ui.py` +4 (default
  compiler refuses drifted + missing tables with named codes,
  unchanged table passes through to `compile_table`, full
  `_start_load` refusal visible in dialog + waiting status line +
  guard armed + Rescan re-arms the request). Focused master suite
  235 OK / 4 expected skips; full main suite 4,155 OK / 30 expected
  skips at `98a9226` (canonical path, 2026-11-01).
- **Same-day field fixes merged after the MT-9 merge:** placeholder
  headings no longer create plan-level symbol dependencies
  (`28c9b57`, +10 tests in
  `tests/test_native_placeholder_heading_symbols.py` - the
  validate-plan symbol walk and the engine dependency walk now skip
  supported heading records (WP-32/WP-33 non-actionable
  placeholders); engine toggle of a placeholder heading performs the
  WP-53 own-state flip without a "Missing symbol provider" failure;
  control test proves the walk still refuses a selected supported
  record with an unresolvable symbol) and the Sinking City 2
  hotkey-bridge field fix from the 0.22.1 lane (branch
  `native-0.22.1-hotkey-bridge`, merge `4e9b95b`, +11 tests in
  `tests/test_native_sc2_hotkey_bridge.py`: T1 named missing-export
  guard - RegisterHotKeyW/UnregisterHotKeyW absence raises
  HotkeyRegistrationError instead of a raw AttributeError; T2
  engine containment - bridge faults become deduped per-entry
  hotkey warnings + one hotkey-bridge-failed debug event per
  distinct message, no engine block / poll-crashed / toggle
  downgrade / close refusal; T3 close protocol - message-only
  window on the loop thread, checked PostMessageW quit, same-thread
  DestroyWindow, class unregistered, deterministic close, no
  teardown AV; T7 persistence ordering - state-save precedes
  toggle-ok, failed enables persist nothing).

**Suite / catalog:** focused master suite 235 OK / 4 expected
skips; full main suite **4,176 run, OK (skipped=30)** on
`6e3ec98` (4,133 roadmap content + 22 MT-9 + 10 placeholder-heading
+ 11 SC2 hotkey-bridge; the 3 path-dependent
baseline-reproducibility tests fail in any non-canonical worktree
and pass at the canonical path - verified at the canonical path).
Catalog remeasures `blocked-catalog-023-master-roadmap` (on main @
`b2d0344`), `blocked-catalog-023-load-gate` (on main @ `98a9226`)
and `blocked-catalog-023-field-fixes` (on main @ `4e9b95b`, all
2026-11-01): each 151/151 loaded, 0 compile errors, 117,809 total /
116,756 supported (60,161 staged) / 1,053 blocked - **zero delta**
vs `blocked-catalog-022-rearm` (per-table count and reason changes:
0; no plan-builder code touched by this cycle).

**Build (2026-11-01, canonical path, `scripts/Build-Native.ps1`):**
run `native-20261101T145310Z-a160bae4` cut from `main` @
`6e3ec98`: in-build suite 4,176 OK / 30 expected skips
(`source_inputs_unchanged: true`), `ce_inputs: []`,
`runtime_unverified` deliberately kept per gate; source ZIP
`CT2Trainer-0.23-source.zip` sha256
`3360cab031cb1334dda71bb02a511170a9a70d1f583b5a8721624f46e24da464`
(14,291,040 bytes - carries the `master_trainer` subpackage incl.
`table_gate.py`, the MT-9 test file, the placeholder-heading + SC2
hotkey-bridge field-fix test files and the final 0.23 changelog
entry), portable ZIP
`CT2Trainer-0.23-windows-portable.zip` sha256
`eec023ba09e8fcb80608736896f0477f4a783034046e6ad67514e96ed0a2905b`
(49,609,916 bytes - the frozen `CT2Trainer-Master.exe` (sha256
`e5822f688c653242a9f64bd92e4ba92529d485b89c11607cf20d32e728ca3c20`,
16,895,048 bytes) ships next to the converter); all three on-disk
EXEs (Template / Converter / Master) byte-identical to the
`build.json` outputs; the payload inventory carries the master
entry with the `Master_Trainer` icon assets. First recorded build
to emit `CT2Trainer-Master.exe` into the run folder and the
portable ZIP. (Two earlier same-day cuts were deleted before
recording: `native-20261101T101907Z-fc808a12` - cut before the
MT-9 merge, run folder misplaced by the launcher cwd resolution -
and `native-20261101T134313Z-b637e493` - invalidated by the
fail-closed source-change check because the changelog finalization
landed mid-build; its in-build suite had run 4,155/30 at the
time.)

### 0.22 field cycle: FO4 re-arm + SC2 hotkey-bridge findings (2026-11-01)

**Field inputs (local-only evidence, never committed):**

- **Fallout 4** (trainer 0.20, Steam Deck / Proton, 2026-10-31
  13:37-13:45 UTC, target pid 696): auto-attach OK; 8 auto-on wishes
  queued pre-attach; 6 of 8 wish restores `ScanMiss`ed while the game
  was still loading (43 OK; 1052 AOB first match OK then second
  ScanMiss; 7/12/30/976/1095/1096 ScanMiss); 15+ manual taps all
  ScanMiss; value-read failures on identifiers 943/944/924/931/927/
  937/126/880 (`Invalid, overflowing, or oversized memory range` -
  unresolved pointer chains, expected; 0.19 `value-read-failed`
  observability covers it); `target-exited` 13:45:27; restarts hit
  `StaleStateRecoverable` / `StaleArtifactsRecoverable` with the
  recovery prompt working.
- **The Sinking City 2** (trainer 0.19, 3 sessions): S1 Windows
  2026-10-30 21:19 (trainer PID 26412, target 13300); S2 Windows
  2026-10-31 12:31 (first restart PID 3684 refused by the state-lock
  process proof, second start PID 12600 recovered 12:31:47, target
  2776, all 6 wishes restored, attached 12:32:03); S3 Steam Deck /
  Proton 2026-10-31 15:25 (PID 416, target 336). Hotkey registration
  worked on the Deck (Wine has the export); the `RegisterHotKeyW`
  AttributeError is Windows-specific; the close-timeout + AV
  reproduces on both platforms.

**Re-arm package (0.22, this cycle):** branch
`native-0.21-fo4-rearm`, commit `5704fd2`, merged `main` @ `a12a0b6`
(5 files, +1,005/-62; lane report reviewed, clean-room taint-scan
clean - only two benign "Fallout 4 under Proton" field-case
annotations):

- Bounded automatic re-arm of `ScanMiss` enable failures:
  `REARM_INTERVAL_SECONDS = 30` / `REARM_MAX_ATTEMPTS = 10` module
  constants (`engine.py:60-61`). Arming points: manual toggle
  (`engine.py:5547`) and restore loop (`engine.py:2645`) with
  `fresh_attempt=False` (the first enable of a session consumes no
  budget); executor (`engine.py:2787`) and `try_again`
  (`engine.py:2898`) consume one attempt each. `_run_rearm`
  (`engine.py:2744`) runs in the attached poll after
  `_hotkey_sync()`: skips blocked/busy/unattached, pops arms whose
  entry became applied, skips exhausted/not-due, re-runs the full
  enable path (`_dependencies(persist=False)` +
  `_enable(persist=True)`). Success pops the arm, clears
  `enable_failures`/`entry_errors`, persists the confirmed wish,
  `rearm-succeeded`; ScanMiss consumes an attempt and pushes the
  cadence; other failures pop the arm and log
  `rearm-attempt(result=<exception class name>)`, with
  PatchConflict/StateError blocking the engine.
- Budget reset + `reattach-done {pid}` on every confirmed (re-)attach
  (`engine.py:2542-2559`): all armed entries
  `attempts=0, due=now, exhausted=False`; non-wish armed entries
  retry immediately on the next tick; wish entries are restored by
  the restore loop first, whose failure pushes `due=now+30` (no
  same-tick double attempt).
- `self.rearm` / `self.enable_failures` deliberately survive
  `_detach_current_target()` (`engine.py:2671`, extracted verbatim
  from the target-exited poll branch) - the fresh budget lands with
  the next confirmed attach, so a restarted game process re-arms
  everything.
- Toggle OFF while armed disarms silently; exhaustion stops automatic
  retries; only manual "Try again" resets the budget after
  exhaustion; value-read failures and all non-ScanMiss named
  refusals are never armed (plain-failed contract unchanged).
- Manual "Try again": `try_again` (`engine.py:2862`) refuses via
  `_guard` (not attached) or "already enabled"; resets the arm
  before the attempt; success pops the arm (`rearm-succeeded` only
  if armed); ScanMiss re-arms with a fresh attempt;
  `NativeRuntimeError` re-raised for the UI status line. UI:
  `RowSnapshot.enable_failed`/`.rearm` (validated in
  `__post_init__`, included in the render signature), pure
  `rearm_sublabel` / `try_again_available` helpers in `ui_rows.py`,
  "Try again" as a 3-tuple context-menu item with disabled state
  routed through `self.action(...)`; sublabel precedence: re-arming
  > enable failed.
- Top-level "Re-attach" header button after "Status / help"
  (`ui.py:196`, `on_reattach`): `reattach` (`engine.py:2923`) refuses
  named while closed/blocked/busy; attached -> `reattach-detached` +
  detach; unattached -> waits, and the normal attach cycle proceeds.
  `_log_reattach_failure` (`engine.py:2730`) dedupes
  `reattach-failed {reason}` per request across the five unattached
  attach-failure points (`engine.py:2479/2486/2495/2503/2518`).
- JSONL events: `rearm-scheduled`, `rearm-attempt {identifier,
  attempt, max, result}`, `rearm-succeeded`, `rearm-exhausted
  {attempts}`; `reattach-requested`, `reattach-done {pid}`,
  `reattach-failed {reason}`, `reattach-detached`. No tracebacks on
  repeats.
- `tests/test_native_rearm.py` (+17: 10 engine scenarios, 7 UI/pure
  incl. RowSnapshot validation, sublabel/try_again_available pins,
  context-menu 3-tuple, header button). Lane evidence: focused 17
  OK; regression batches 246 + 172 OK across 21 modules.

**Suite / catalog:** full canonical suite on `main` @ `a12a0b6`
(2026-11-01): **4,061 run, OK (skipped=30)** (4,044 from the 0.21
build + 17 re-arm; the 3 path-dependent baseline-reproducibility
tests pass at the canonical path). Catalog remeasure
`blocked-catalog-022-rearm` (2026-11-01): 151/151 loaded, 0 compile
errors, 117,809 total / 116,756 supported (60,161 staged) / 1,053
blocked - **zero delta** vs `blocked-catalog-020-rt5-be`.

**Build (2026-11-01, canonical path, `scripts/Build-Native.ps1`):** run
`native-20261101T075049Z-f32c112d` from `main` @ `2b24a1c` - in-build
suite **4,061 OK / 30 expected skips, 0 failures** (fully green,
incl. the 3 path-dependent baseline-reproducibility tests),
`ce_inputs: []`, `runtime_unverified` deliberately kept per gate;
`CT2Trainer-0.22-source.zip` sha256
`c5db1b92c8851d4937e2544a77bd0787c5d48c941ebcfef8741cf4ae104ac7cf`
(14,243,974 bytes) - carries the re-arm tests
(`tests/test_native_rearm.py`) and the 0.22 changelog entry - and
`CT2Trainer-0.22-windows-portable.zip` sha256
`f89cd0225b5d439bf18106728c3a89e906e56957fd28b9b7b2b5e16f5c3c221a`
(33,023,506 bytes).

**SC2 hotkey-bridge findings (P0, next field-fix cycle - NOT fixed in
0.22; hotkey-bridge code unchanged):**

1. **T1 - unguarded missing-export path.** `hotkey_bridge.py:343-351`
   sets the `_hotkey_api_available = False` guard when
   `RegisterHotKeyW` is absent from user32, but `register_hotkey`
   (:403-405) and `unregister_hotkey` (:407-409) call
   `user32.RegisterHotKeyW(...)` / `user32.UnregisterHotKeyW(...)`
   unconditionally -> raw `AttributeError` where the module
   docstring promises a named, non-blocking
   `HotkeyRegistrationError` (S1 21:19:43.657 `toggle-failed` on
   entry 198/F2; S2 12:32:06.433 `poll-crashed`).
2. **T2 - hotkey failure hard-blocks the engine.** The
   AttributeError escapes `_hotkey_sync` through toggle and poll;
   S1 entry 198 shows `toggle-ok` **and** `toggle-failed` (the
   programmatic enable had succeeded); S2's `poll-crashed` ->
   `engine-blocked` then refuses every toggle (13:15:17-26, five
   refusals) and `close()` (15:11:21, `engine.py:5974`). Product
   rule: a hotkey-registry failure is a named per-entry warning
   (`engine.hotkey_warnings`), not an engine fault.
3. **T3 - deterministic close-timeout + AV (3x: Windows x2 + Deck
   x1).** Root cause in code: `connect()` creates the message-only
   window on the main thread (`hotkey_bridge.py:381`); the loop
   thread (:390-396) pumps `GetMessageW` with `hwnd=None` - its own
   queue, which never receives the window messages; `WM_BRIDGE_QUIT`
   posted to the window (:415) is only deliverable when the creating
   thread pumps - i.e. the main thread - but `destroy()` (:414-423)
   blocks the main thread in `loop_thread.join(timeout=5.0)` while
   waiting for a flag only the loop thread sets -> guaranteed 5 s
   timeout ("hotkey bridge message loop did not stop within 5s") ->
   `DestroyWindow` never reached -> the daemon loop thread AVs in
   `GetMessageW` during process teardown (faulthandler dumps;
   `PostMessageW` return unchecked). Fix options: (a) create the
   window on the loop thread so the quit protocol works as designed,
   or (b) drop the loop thread - the window lives on the main thread,
   `destroy()` calls `DestroyWindow` on its own thread, hotkey
   dispatch already rides the Tk event loop. Both keep the WP-53
   contract (WM_HOTKEY -> queue -> `_hotkey_sync` drain).
4. **T4 - transient-read PatchConflict (Win32 299).** S1 22:19:19
   (~1 h after attach): `_check_patches` -> `hooks.check_entries` ->
   `ReadProcessMemory failed (Win32 error 299)` -> `PatchConflict`
   `engine-blocked`. A transient read failure (target mid-decommit /
   AV / exit) must surface as a named retryable state, not a receipt
   change; verify the periodic check cadence and which read calls
   are involved.
5. **T5 - state-lock first-restart refusal.** S2 12:31:27 (PID
   3684): `StateError` - "Recovery hashes, file identities, or
   directory inventory changed during process proof; Exact process
   13300/... is not proven dead in both observations (absent); Exact
   process 26412/... (absent)". Both processes were absent, yet the
   proof failed; the second start (PID 12600, 12:31:45) got
   `StaleStateRecoverable` and recovered cleanly. Open: why the
   first observation set is not "proven dead", what changed in the
   inventory during the proof (self-inflicted by the startup
   attempt?), and whether "absent" should count as dead.
6. **T7 - wish persisted before toggle-failed.** S1 entry 198: the
   `state-save` persisting wish [198] precedes the `toggle-failed`
   event. Violates "only confirmed ON-switches are persisted";
   linked to the T2 fix (a hotkey failure must not follow a
   successful programmatic enable).
7. **T8 - value-read errors during game load (documented).** FO4: 8
   identifiers while the engine was still loading; expected with
   unresolved pointer chains; covered by 0.19's
   `value-read-failed` observability; no code change.
8. **T9 - no WM_HOTKEY dispatch observed.** Neither log contains a
   successful hotkey dispatch (F2 not pressed in the observed
   windows; S1/S2 registrations failed on Windows). Next field
   test: press a bound hotkey and expect the `hotkey-*` events.

**Open work after this cycle:** SC2 hotkey-bridge fix lane
(T1-T3, then T4/T5/T7) pending user go-ahead; user field test of the
0.22 re-arm (FO4: wish restore during load); then RT-6
(verification) and RT-7 (final acceptance) per
`plans/reference-table-100-roadmap.md`; closing docs (a) CE 7.5 vs
CT2Trainer comparison refresh and (b) next-work roadmap; cleanup of
merged lane branches/worktrees (`native-0.21-fo4-rearm` +
`lane-fo4-rearm`, plus the older `lane-rt5-b`, `lane-ce-analysis`,
`jolly-canyon`, `curious-pixel`).

## 3. Deterministic measurement chain

All committed `gap_inventory/` artifacts are reproducible byte-identically
from the committed corpus with a fixed run id. Stage 2 and stage 3 refuse
to write into the directory that contains their input artifacts, so each
writes to a scratch directory and the result is copied into
`gap_inventory/`; stage 3 consumes the committed
`gap_inventory/feature-coverage.json` so its provenance matches the
committed manifest:

```
python tools/corpus_denominator/__main__.py --corpus TableReferences --output gap_inventory --run-id repo-reproducible
python tools/corpus_denominator/feature_matrix.py --gap-report gap_inventory/gap-report.json --inventory gap_inventory/inventory.json --output <scratch2> --run-id repo-reproducible
copy <scratch2>/feature-coverage.json gap_inventory/feature-coverage.json
python tools/corpus_denominator/ap11_campaign.py manifest --gap-report gap_inventory/gap-report.json --inventory gap_inventory/inventory.json --feature-coverage gap_inventory/feature-coverage.json --corpus-root TableReferences --output <scratch3> --run-id repo-reproducible
copy <scratch3>/ap11-campaign.json gap_inventory/ap11-campaign.json
```

The committed artifacts are the reference; gate:3
(`tests/test_native_repro_chain.py`) re-runs the full chain and compares.
Corpus: 30 synthetic case tables (`TableReferences/case-01.ct` …
`case-14.ct`, `case-15.ct`, `case-16.ct`, `case-17.ct`, `case-18.ct`,
`case-19.ct`, `case-20.ct`, `case-21.ct`, `case-22.ct`, `case-23.ct`,
`case-24.ct`, `case-26.ct`, `case-27.ct`, `case-28.ct`, `case-29.ct`,
`case-30.ct`, `case-31.ct`; case-to-origin mapping in
`TableReferences/README.md`), 143 distinct SHA-256 hashes collapsed
to 30 pinned cases, 6143 expected actions (run
`w4b4-case30-20261020081722Z`).

## 4. Prioritized open work

The active outcome is [100% original reference-table support](../plans/reference-table-100-roadmap.md).
The old 85% closure estimate and 0.11 release step were superseded by the
0.16 Wave-4 release and the new target. RT-1 through RT-5 are complete
(RT-5 complete 2026-10-31), the 0.44-0.51 compatibility + ratification
lanes closed the census, and the MT roadmap (MT-1..MT-34) plus the
field cycles landed through release 0.52.5 (2026-11-27). The current
catalog baseline is `blocked-catalog-0523-great-circle` /
`blocked-catalog-luacall-binding`: 117,809 total / 117,616 supported /
12,974 headings / 104,467 actionable / 193 blocked, all 151 paths load,
zero load errors - static evidence only. Priorities (refreshed
2026-12-08):

1. **Great Circle crash confirmation (field-gated, most immediate):**
   the 0.52.5 scan-abort fix + widened scan forensics await field data
   - the WER dumps for the 2026-11-24 crash sessions (00:23:53 on
   0.52.1, 11:33:37 on 0.52.2), the 0.31-vs-0.52.5 A/B run (same
   table, same wish set, multiple sessions) and the cross-table
   Resonance check. Latest field data point: the 2026-11-29 0.52.2
   session was a clean start without the game running (no crash
   data); no WER dumps have appeared in Resilio as of 2026-12-08.
   See the 0.52.5 Great Circle case section above.
2. **Code signing / Smart App Control (user-gated):** the durable SAC
   fix is a user-supplied trusted-CA PFX through the
   `CT2TRAINER_SIGN_PFX` environment contract (the mechanism is
   proven end-to-end with a self-signed test certificate, 2026-11-21;
   self-signed does not clear SAC). The signed release cut activates
   once the certificate is in hand.
3. **Catalog residuals (by design, no open code work):** the 193
   blocked rows are the documented design / gate residuals of the 0.51
   residual census; the 17 class-d rows become supported when the user
   imports the documented `<UserdefinedSymbols>` (the progressive
   remedy names the next missing part each time), every other
   residual is gate-refused by design with a named reason.
4. **RT-6 and AP-11:** verify original-table behavior against pinned
   game builds and run the 6,143-action synthetic campaign. The
   campaign has **0 confirmed effects**; its runbook is
   [`native-ap11-campaign.md`](native-ap11-campaign.md). The owned
   Windows function gates (eleven, source + frozen runtimes) are
   verified; the remaining RT-6 work is the pinned-game observation
   per table.
5. **Platform acceptance:** complete Windows clean-machine and real
   Steam Deck/Proton/touch protocols. Record build ID, ZIP hashes,
   setup, observations and failures before changing
   `runtime_unverified`.
6. **RT-7 release:** build offline with `scripts/Build-Native.ps1`,
   audit source/frozen parity and CE-free payload, then publish a
   release only after the documented gates pass.

## 5. Maintenance protocol

- Every integration: full suite green, matrix/artifact regeneration with
  one fresh run id where applicable, plan + ledger updated in the same
  change, push per the workflow policy in `AGENTS.md`.
- Gate flips happen only with real, tested evidence; gate action weights
  remain 0 (completeness/proof features, not record actions).
- No blind cleanup of `build/runs/`, `.tools/`, `dependencies/`,
  `gap_inventory/` or fixtures.
- Reports under `build/runs/` are historical for their pinned bytes only;
  if inputs changed, re-run the checks instead of re-reading old logs.
- Subagent lanes run under `documentation/subagent-lane-rules.md`;
  before launching lanes, check model-server load with
  `tools/agent_load.py`.
- Distributed releases never contain dev ledgers, plans, or corpus
  scratch: the build allowlist in `tools/native_build.py`
  (`source_files()` / `RELEASE_DOC_FILES`) is the single source of truth
  and is verified by the in-build CE-content scan.
