# CT2Trainer Master Trainer — UI flow (reviewable)

Status: 0.45 (2026-11-13, MT-34 hotkey switch; the Master Trainer UI
has not changed in the later releases up to 0.52.5). This document is
the reviewable copy of the
in-app "UI flow" dialog (the `ui_flow_text()` function in
`master_ui.py`; keep both aligned when the flow changes). It describes
the complete user flow of the Master Trainer so it can be reviewed and
improved: every control, every mode transition, every keyboard shortcut
and every failure state. The waiting-mode logic itself lives in the
pure orchestrator; this document covers the user-facing wiring.
The 2026-12-11 source review fixed a multi-root live-status display
collision in the working tree; the next planned UX packages are MT-35 to
MT-37 in [ROADMAP.md](ROADMAP.md). No new UI release has been cut.

## The two modes, one window

The Master Trainer is one long-lived window. Two modes share one Tk
root:

- **Waiting mode** — the folder index: what tables exist, which bound
  processes run right now, and what the orchestrator will do about it.
- **Trainer mode** — the exact standalone-trainer row grid, running on
  the same root.

**Trainer-focus mode (0.29, MT-19):** entering the trainer collapses
the whole waiting view. The waiting view is a single container frame;
it is destroyed on trainer entry, so the table list and its chrome no
longer compete for window space with the trainer rows — the trainer
grid owns the full window. Going back rebuilds the waiting view from
scratch (filter, sort, view mode, status filter, pins and recents all
survive — they are window/app state, not widget state).

## 1) Waiting mode

### Header (responsive rows)

MT-35 (source implementation, pending release) puts the title and Close
in the first row, the filter and Status/View/Sort cycles in the second,
and Load table/Folders/Rescan in the third. At wide, ordinary DPI sizes,
the project link, UI flow, State folder and Debug log remain in a fourth
row. At a width below 1080 px or Tk scaling at least 1.6, those secondary
actions move to **More… (Alt+M)**; the recent-table action also moves
there. The direct buttons remain available when the window widens again.

| Control | Action |
| --- | --- |
| Title | `CT2Trainer <version> — Master Trainer` (label only) |
| Filter entry | Live casefolded substring filter over table name AND any bound process name AND — with 0.35, MT-27 — the persisted note text and tags (a table matches when ANY of them matches); the meta line shows `filtered: N/M` while a query is active; persisted (schema 4) |
| `Status: all/ok/attention` | Cycles the live status filter (0.31, MT-23): all rows / only the loadable rows / only the rows the MT-9 gate would refuse right now (changed / missing / unreadable); persisted (schema 6) |
| `View: list/process` | Cycles the display mode: flat list vs. grouped by bound process name; persisted (schema 4) |
| `Sort: name/process/status` | Cycles the sort mode; persisted (schema 4) |
| Project link | Opens the repository page |
| `Load table` | Explicit load: a picker over the full index (works even while the bound process is not running yet — the engine then waits for it) |
| `Folders…` | The folder manager (0.34, MT-26): the indexed table folders in user order (the primary marked with a star); `Add folder…` / `Set primary` / `Remove` / `Close`; every action re-scans the indexed roots, saves the index, restarts the auto-rescan clock and refreshes the view; a failed change lands in the status line (fail-closed) |
| `Rescan` | Re-scans the indexed folders now (same as **F5**) |
| `UI flow` | Opens this flow document as a read-only in-app dialog (0.29, MT-20); a second click lifts the open window instead of duplicating it |
| `State folder…` | Opens the persisted state home in the file manager (0.39, MT-30): the master-state document, the table index, the per-table sidecars, and the `forced-recovery/` archives from the 0.38 `--force` start; a missing folder or an unavailable opener is the named refusal in the status line, never a dialog |
| `Debug log…` | Opens the trainer debug log at its exact default path (0.39, MT-30); a missing log (debug logging disabled, or no session wrote it yet) or an unavailable opener is the named refusal in the status line |
| `Close` | Closes the app (an active trainer session is closed cleanly first) |
| `More… (Alt+M)` | Keyboard-accessible secondary actions at narrow width or high DPI: UI flow, State folder, Debug log, project page, and Recent table when one exists. |

### The lines

- **Folder line** — the primary folder; with several indexed folders
  (0.34, MT-26) the total folder count; a scan problem (e.g. a
  missing stored folder) is named inline.
- **Meta line** — table counts across the indexed folders, last scan
  time, state home location, the last loaded table, the attach mode,
  the recent list (`recent: a, b, c (N more)`), the active status
  filter (`status filter: X`, 0.31, MT-23) and the live attention
  count (`attention: N` — how many indexed tables the MT-9 gate would
  refuse right now; shown only when N > 0) and the live
  `analyzing N table(s)` figure (0.32, MT-24 — shown only while the
  background plan analysis has work), and — on non-Windows — the
  permanent MT-7 route hint (attach unavailable; the documented
  Proton-wrapped trainer route).
- **Running now** — which bound processes are visible in the latest
  snapshot, with PIDs. The line keeps its cheap name + PID form
  (0.40, MT-31: the identification enrichment runs only for the
  bounded picker / details candidate sets, never per snapshot tick).

### The table tree

One row per indexed table (in `process` view: one parent row per
casefolded bound process name, unbound tables last — group rows are
display-only):

| Column | Content |
| --- | --- |
| Table | The relative path (the row label; in a multi-root session the absolute table key — index root + relative path — is the row identity every load path keys off, 0.34, MT-26) |
| Folder | The indexed folder the table came from (0.34, MT-26) |
| Process name(s) | The bound process names, or `(none found)` |
| Status | Live right now (0.31, MT-23): `ok` / `running` (a bound process is up) / `changed` (the file drifted since the last scan — amber row) / `missing` (the file is gone — red row) / `unreadable` (red row); one bounded stat per visible row per render |
| Detail | The running PID(s), the `pinned` marker (0.28, MT-18), the bounded `N blocked` note when the background analysis found blocked records (0.32, MT-24 — appended after the pin marker), or the attention / unreadable reason |
| Entries | Actionable record count (supported script / value records — the real cheat options) from the background plan analysis (0.32, MT-24): `…` while pending, `–` on a named compile failure, the number once analyzed |
| Blocked | Blocked record count from the same analysis (0.32, MT-24): `…` pending, `–` failed, the number once analyzed |
| Size | Indexed file size (compact B/KB/MB) |
| Modified | Local `YYYY-MM-DD HH:MM` |
| Last used | The persisted UTC timestamp from the recent list |
| Note | The persisted per-table organization metadata (0.35, MT-27): the note text truncated to one line (an ellipsis marks a cut) plus the tags in brackets (`note [tag-a, tag-b]`); empty while no note exists |

The tree takes the **initial focus** on build (0.29, MT-20), so arrow
keys and Enter work immediately without a first click.
MT-35 keeps the eleven columns at readable widths and adds a horizontal
scrollbar. With the table focused, **Alt+Left / Alt+Right** moves it one
screen horizontally; the ordinary arrow keys still navigate rows.

**Row context menu (right-click):** `Table details` (0.30, MT-22)
leads the menu — a read-only Toplevel with the indexed facts for the
row (table path, folder, size, modified, bound processes, index
status, pin state, last used, the running candidates — since 0.40 /
MT-31 each running bound candidate with its identification facts,
the full image path, the start time and the bitness, only the facts
the bounded enrichment proved; the bare name + PID row while a fact
was refused — and the content sha) plus the
**on-demand load-gate re-check** — the same `gate_table_for_load`
pass MT-9 runs at load time, named refusal code + displayable
detail — so a table can be inspected and its current loadability
checked before loading it. It also shows the background plan-analysis
result for the table (0.32, MT-24): `pending` while the analysis is
still queued/running, `N entries (M blocked) of T records` + the top
blocked reasons (up to 8, `reason × count`) once analyzed, or
`failed: <reason>` for a named compile refusal — and the per-table
note / tag rows (0.35, MT-27; `none` while the table carries no
organization metadata). Then `Load this
table` (the explicit load path), `Edit note…` (0.35, MT-27 — the
per-table note / tag editor: a small Toplevel with the note (multi-line,
bounded at 500 characters) and a comma-separated tag entry (bounded at
8 tags × 40 characters); the note and tags persist against the
table's *content sha256*, so they survive a rename or a move between
indexed roots while the content is unchanged; a named refusal at save
time is shown in the dialog's own label — the dialog stays open, the
persisted document stays untouched; a table without a content sha is
refused in the status line), and the `Pin to top` / `Unpin`
toggle (0.28, MT-18).
Group rows (process view) are display-only: no context menu.

### Status bar

The live status line wraps above the controls so a long refusal stays
readable. The controls occupy two rows: `Attach: auto/ask` (the persisted attach
mode) · **`Auto-rescan: on/off`** (the persisted auto-rescan toggle,
0.33; 0.34: it covers every indexed folder — while on, the tick
re-runs the incremental scan of every indexed folder every 30 s so
added / changed / removed tables show up without a manual F5; paused
while a trainer is attached; a manual rescan, a folder add / remove /
set-primary, or the waiting-view rebuild restarts the 30 s clock) · **`Tray: on/off`** (the persisted minimize-to-tray toggle, 0.43 MT-32 — while on, minimizing the window keeps the Master in the Windows notification tray instead of the taskbar; clicking the tray icon brings the window back to the front; the close button still exits with the save-on-close contract; while on, the attach / detach / attention events of a trainer session post a tray balloon (deduped per distinct event + text); off by default, opt-in; a refused start — non-Windows platform, missing icon, a failed Win32 call — stays in the status line with the flag unchanged) · **`Retry load`** (the re-arm; moved
into the status bar in 0.29 — it used to be a separate button below
the status strip, easy to miss) · `Recent: <path>` (one-click
re-load of the most recent table, only when a recent table exists).

### What the poll tick does (visible behavior)

Every second the pure orchestrator decides:

- no bound process running → stays waiting, the line says so;
- exactly one table binds the running process → **auto-loads** that
  table without prompting (the documented default);
- several tables bind the running process → a picker offers all of
  them; "Not now" defers the decision for that exact (name, PID) pair
  until the process exits, and **Retry load** re-arms it;
- a load failure is named in the status line + an error dialog; the
  failed (name, PID) pair is remembered so the loop does not
  hot-retry; Rescan / Retry load re-arm;
- while **Auto-rescan** is on (0.33, the persisted status-bar
  toggle; 0.34: it covers every indexed folder), the tick
  additionally re-runs the incremental scan of every indexed folder
  every 30 s — one stat pass per folder with the manual Rescan's
  `(size, mtime_ns)` + sha256 short-circuit — so added / changed /
  removed tables show up in the list without a manual F5; the pass
  has no status-line flash, it pauses while a trainer is attached,
  and a manual rescan (F5), a folder add / remove / set-primary, or
  the waiting-view rebuild restarts the 30 s clock.

## 2) Loading a table

All load paths run through the same explicit/auto pipeline (named
refusals included — never a crash):

1. **Auto-load** — the poll tick (unique match).
2. **`Load table` header button** — the picker over the full index
   (0.34, MT-26: the list rows are the table keys — the absolute path
   in a multi-root session, the relative path in a single-root one).
3. **Row** — right-click "Load this table", Enter, or double-click.
4. **`Recent: <path>`** — the one-click re-load.

### Auto-load policy (persisted, MT-29, 0.39)

- **automatic** (default) — the documented MT-3 behavior: a unique
  match auto-loads, a multi-table match opens the picker.
- **manual only** — the table never auto-loads (no request, no
  picker); the waiting line shows the stable named detail instead
  ("auto-load suppressed … load one explicitly"). Set per table from
  the row context menu ("Auto-load: manual only" / "Auto-load:
  automatic"), persisted in `table-autoload.json` keyed by the table
  content sha256 (the same identity as the notes / attach / analysis
  sidecars — a policy survives a rename and follows a content-
  identical file to another root). A table without a content sha
  cannot carry a policy (the menu item is disabled with the named
  reason). Every explicit load path above (1.–4.) keeps working
  unchanged for a manual-only table.

### Attach decision (persisted, MT-11)

- **auto** (default) — no picker ever; several instances attach to the
  smallest PID.
- **ask** — the process picker is shown for every attach, even for a
  single running candidate; the chosen PID pins the session (it
  self-clears once that PID exits, then the ordinary name-based attach
  applies).
- **Remembered process (0.37, MT-28)** — an explicit process choice is
  remembered per table (`table-attach.json`, keyed by the table
  content sha256): while the remembered PID is still a live
  candidate matching the table's process name, it outranks the
  smallest-PID rule in auto mode; in ask mode the picker still opens
  with the remembered row preselected (one-click attach = the
  remembered target).  A stale or foreign PID falls back to the
  ordinary decision; the Table-details window shows the
  “Remembered process” row.
- **Candidate identification (0.40, MT-31)** — the picker rows (and
  the table-details “Running now” row) show, per candidate, the full
  image path, the start time (“started YYYY-MM-DD HH:MM”) and the
  bitness (“64-bit” / “32-bit”) — only the facts the bounded
  per-candidate enrichment proved (Windows: `PROCESS_QUERY_INFORMATION`
  query only; Linux/SteamOS: the `/proc` `exe` link + `starttime` +
  `btime`; the bitness is not provable from `/proc` and stays hidden
  there).  A refused / unproved fact never renders: the row keeps
  the byte-stable “Name (PID n)” form, and the enrichment never
  changes the decision fields (the chosen PID pins the session
  exactly as before).

### Startup recovery (named, fail-closed)

- **Stale state lock** / **unfinished receipts** — a previous session
  left state behind and its trainer process is verified terminated:
  the trainer offers to recover (archive the old state
  byte-for-byte). Decline → the load fails, the state is preserved.
  Accept → archive and start. If the game it trained is still running,
  the prompt names that (recovery attaches to the live game; already
  applied patches stay, saved toggles re-apply, stale scans show a
  scan error).
- **Live session conflict** — another trainer still owns this table's
  state: the load is refused; close the other trainer first.
- **Non-convergence** — four recovery attempts without a clean start:
  the state folder is preserved for manual recovery.
- **`--force` (0.38)** — the frozen Master EXE (and the standalone
  trainer EXE, the source CLI `run`/`master` commands) accepts a
  `--force` flag for the documented SteamOS dead end: stale state and
  unfinished receipts are recovered **without the confirmation
  prompt**, and a leftover recovery fence / any other unclassifiable
  held state triggers the bounded forced reclaim instead of the plain
  error dialog. The one boundary that stays: a **proven-alive** trainer
  session is still refused with its named reason (the status line shows
  `--force refusal: …` and the load fails once, as every other startup
  failure). The reclaim quarantines the blocking artifacts into a
  timestamped `forced-recovery/<timestamp>-<trainer id>/` archive next
  to the state folder (with a full evidence document) and always
  preserves the saved `state.json`, so the saved toggles survive. On
  Steam: set it in the game's launch options
  (Properties → Launch Options: `--force`) so the trainer starts
  without any dialog.

### Platform gate (MT-7)

On Windows the attach runs through the unchanged native engine path.
On any other platform the gate is fail-closed: the load is refused
with the documented SteamOS/CheatDeck route (the Proton-wrapped
standalone CT2Trainer Windows trainer EXE). The waiting view carries
the route hint permanently.

## 3) Trainer mode

The exact standalone-trainer row grid, now owning the full window
(the waiting list is hidden — MT-19). Row kinds:

- **switch rows** — tap toggles (the whole row is the tap target);
- **value rows** — tap the value area to expand the inline editor;
- **group section headers** — chevron + "n/N on" counter; a group
  toggle pill only where a `parent_activation` exists;
- **info rows** — dim rows for blocked / unselected records.

Header: the standalone trainer header - `Re-attach` (the bounded
re-arm, 0.22) and `Hotkeys: on/off` (0.45, MT-34 - the per-session
hotkey switch, in every trainer: "off" releases every published
hotkey binding for the session (model + OS mirror), so no hotkey
acts until it is switched back on; "on" re-publishes the
table-declared hotkeys of the live records, i.e. the table's
defaults; session-scoped, never persisted, the label mirrors the
state) - plus, in Master mode only, `Columns: N` (0.36, MT-21 -
cycles the trainer row grid
1 -> 2 -> 3 -> 1; the requested count persists; a narrow window
renders fewer columns than requested, and a section with its
children never splits across columns), `Detach` (release the live
target; in `ask` mode the process picker offers the re-attach
target) and `⬅ Master` (the return below).

While the **Tray** feature is on (0.43, MT-32), the trainer session
reports its transitions to the notification tray: a confirmed
attach ("Trainer attached: <table> is attached to <process>."), a
target exit or detach ("Target detached: …"), and a failed trainer
start ("Trainer needs attention: <named detail>"). One balloon per
distinct event + text (deduped); a post failure never matters.

## 4) Back to Master / Detach

- **`⬅ Master`** — closes the engine cleanly and rebuilds the waiting
  view; the same process keeps watching the indexed folders. The
  per-table settings sidecar is saved on the way out. An unclean close keeps the
  state journals and shows the cleanup warning.
- **`Detach`** — keeps the trainer window open, releases the live
  target (session state, journals and wishes untouched), and re-
  attaches to a user-chosen process (ask mode) or resumes the
  ordinary wait (auto mode).

## 5) What is remembered (persisted, under the state home)

| Item | Where |
| --- | --- |
| Table folders (the indexed folder list, primary first, capped at 8; ask on first start; 0.34, MT-26) | `master-settings.json` (schema 8+) |
| Trainer grid column count (1 / 2 / 3, default 1; the header "Columns: N" cycle; 0.36, MT-21) | `master-settings.json` (schema 9) |
| Minimize-to-tray flag (on/off, default off — opt-in; 0.43, MT-32) | `master-settings.json` (schema 10) |
| Window geometry (x / y / w / h, null = the documented 1160x600 default; restored clamped into the screen bounds, saved debounced on resize and on close; 0.43, MT-33) | `master-settings.json` (schema 10) |
| Attach mode (auto/ask) | `master-settings.json` (schema 2+) |
| Last explicit table | `master-settings.json` (schema 2+) |
| Recent tables (≤ 10, UTC) | `master-settings.json` (schema 3+) |
| Waiting-view settings (filter / sort / view) | `master-settings.json` (schema 4+) |
| Pinned tables (≤ 25) | `master-settings.json` (schema 5+) |
| Status filter (all / ok / attention) | `master-settings.json` (schema 6+, 0.31 MT-23) |
| Per-table settings sidecar | `settings/<table-sha256>.ct2trainer.json` (keyed by content hash, never the path) |
| Per-table plan analysis (0.32, MT-24) | `table-analysis.json` (schema 1; keyed by table content sha256, LRU-bounded to 1024 entries — a content change re-analyzes, an unchanged table reuses the cached counts) |
| Per-table notes / tags (0.35, MT-27) | `table-notes.json` (schema 1; keyed by table content sha256, LRU-bounded to 1024 entries — a note follows the content identity across renames and roots) |
| Per-table process binding (0.37, MT-28) | `table-attach.json` (schema 1; keyed by table content sha256, LRU-bounded to 1024 entries — the explicit process choice is remembered per table: live binding outranks the smallest-PID rule in auto mode, ask preselects the remembered row, stale / foreign PIDs fall back to the ordinary decision) |
| Per-table auto-load policy (0.39, MT-29) | `table-autoload.json` (schema 1; keyed by table content sha256, LRU-bounded to 1024 entries — only the non-default `manual-only` policy persists, absence = the documented `auto` default: a manual-only table never auto-loads, the explicit load paths keep working) |
| Enabled toggles (per table) | the engine state store; only confirmed ON toggles persist |
| Table index (0.34: one checksum-bound root block per indexed folder) | `tables-index.json` (schema 2, checksum-bound) |

A failed enable attempt stays visibly inactive and is never repeated
as a saved wish on the next attach.

## 6) Keyboard map

| Key | Waiting mode | Trainer mode |
| --- | --- | --- |
| `/` | Focus the filter entry (from anywhere) | — (the trainer UI owns the keys) |
| `Esc` | (in the filter) clear the query, focus returns to the list | — |
| `F5` | Re-scan the indexed folders (0.29; 0.34: every indexed folder) | — |
| `Alt+M` | Open More for secondary actions (MT-35) | — |
| `Alt+Left` / `Alt+Right` | Scroll the table horizontally by one page (MT-35) | — |
| `↑/↓/←/→`, `PgUp/PgDn` | Navigate the table list (initial focus on build, 0.29) | Grid navigation (trainer UI) |
| `Enter` / `KP_Enter` | Load the selected row (explicit path, named refusals included) | — |
| Double-click | Load the clicked row | Value-row expansion (trainer UI) |
| Right-click | Row context menu: `Table details` (0.30), `Load this table`, `Edit note…` (0.35), `Pin to top` / `Unpin` | Row context menu (trainer UI) |

## 7) Failure states

Every refusal is **named** and lands in the status line (plus a dialog
where the context needs it) — never a crash.

- **Load refused** (MT-10): `not-in-index` / `table-unreadable` /
  `no-process-binding` / `process-snapshot-failed`.
- **Load-time gate** (MT-9): missing file, not a regular file, read
  failure, empty, over the 32 MiB limit, changed since the last scan
  (stale index), not loadable by the tested parser, changed during
  analysis — each a stable named code + displayable detail.
- **Attach refused** (MT-11/MT-7): no candidate process, a snapshot
  failure, or the non-Windows platform gate (the documented route).
- **Startup recovery** (see §2): declined prompt, live conflict, or
  non-convergence — the state is preserved for manual recovery.
- **Trainer view failure** (0.29): if the engine is up but the trainer
  view cannot be built, the engine is closed again, the waiting view
  is restored, and the load fails with the named error — the waiting
  loop and its loop guard stay consistent.
- **Analysis failure** (0.32, MT-24): a table whose plan compile raises
  is recorded as a named, persisted failure (`failed: <ExcType>:
  <message>`, bounded to 200 chars) — the row's Entries / Blocked
  columns show the failed marker and the table is excluded from the
  queue until its content changes. This is a display-side observation
  only: it never blocks, alters, or delays the MT-9 load gate, which
  re-checks the table independently at load time.
- **Tray refused** (0.43, MT-32): a named refusal in the status line,
  the flag stays unchanged and the feature stays off — never a dialog
  and never a crash: `tray-platform-unavailable` (non-Windows),
  `tray-icon-missing` (the master icon could not be loaded),
  `tray-setup-failed` (a Win32 call failed, incl. a user32 build
  without the Shell_NotifyIconW export). The tray is a convenience,
  not a dependency: the load path and the close-always-exits contract
  are unaffected.
- **Window geometry refused** (0.43, MT-33): a stored geometry that
  fails validation (malformed shape, non-strict integer, negative
  size, out of the documented +/- 16384 bounds) is refused with the
  named `window-geometry-invalid` reason, the window keeps the
  documented 1160x600 default, and the reason is surfaced in the
  status line at start.
