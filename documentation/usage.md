# CT2Trainer usage guide

Status: 2026-12-23 (0.52.5).

This guide describes the product behavior of CT2Trainer, the independent
CT converter and Windows trainer, for private own use. The feature matrix covers 42/42 in-scope features over 30 pinned synthetic tables (6,143 expected actions); this does not establish support for the full real reference corpus, where 193 of 117,809 plan entries remain blocked in the local-only static catalog (baseline `blocked-catalog-post-0525` (2026-12-11); all 151/151 table paths load, every remaining row covered by a documented gate or a 0.44-0.51 ratification lane). AP-11 has 0 confirmed real-game actions, and runtime acceptance remains `runtime_unverified: true`. It is self-contained: no development ledgers are referenced.

## 1. Required inputs

CT2Trainer requires exactly two inputs:

1. a **`.CT` table file** (a Cheat Engine table in its XML format), and
2. the **exact game process EXE name** (basename) the trainer must attach
   to.

You produce a trainer either with the portable converter
(`CT2Trainer-Converter.exe` from the portable ZIP — no Python or CE
installation is needed; open the CT, enter the exact target EXE basename,
select the records and build a trainer EXE) or with the source CLI:

```bat
python -m ct2trainer.native inspect <table>.CT
python -m ct2trainer.native prepare <table>.CT --process <target>.exe --output build\fixture
python -m ct2trainer.native build <table>.CT --process <target>.exe --output build\out --architecture x64
```

`prepare` only produces a JSON plan; a plan or its hash grants no target
write permission. The trainer re-proves the target identity (PID/creation
time, remote PE, architecture, ownership, current bytes/regions) before
any mutation.

## 2. Saved toggles (state contract)

- **Saved enabled toggles are automatically re-enabled after a successful
  re-attach** (target restart or trainer restart, on a freshly verified
  target identity).
- **Only confirmed ON-switches are persisted.** A switch is saved only
  after its enable was independently confirmed.
- **A failed enable attempt stays visibly inactive** and is **not repeated
  as a saved wish** on the next attach. Irreversible one-time calls never
  receive a faked OFF/save/reapply contract.

## 3. Table loading semantics

- Original-table Lua and Auto Assembler code **may execute when a table is
  loaded** by the trainer runtime (owned Lua records, returned-AA
  activation, table bootstrap code).
- The **local inspector does not execute it**: `inspect` is a static,
  read-only analysis of the table structure.

## 4. Stale-session recovery (source CLI)

If a previous session left a stale state lock, the source CLI offers
explicit recovery (assessment performs no mutation; recovery archives and
releases held stale file objects only after proving the owner and all
recorded target identities dead):

```powershell
python -m ct2trainer.native assess-recovery plan.json --state-dir <state> --process-lock-dir <shared>
python -m ct2trainer.native recover plan.json --state-dir <state> --process-lock-dir <shared> --archive-dir <fresh-evidence>
```

A new trainer must still attach to a freshly verified target before
applying saved switches.

## 5. Debug logging (optional)

The converter offers an optional **debug logging** option (checkbox in the
converter GUI, `--debug-log` flag in the source CLI). When enabled, the
generated trainer writes an append-only log file with one JSON line per
runtime event:

- **Location:** next to the trainer EXE, named
  `<TrainerName>.ct2debug.log` (source runtime:
  `ct2trainer-debug.log` in the working directory).
- **Contents:** plan identity at startup (trainer ID, process, state
  directory, saved wishes), every attach attempt and refusal (process not
  found, architecture mismatch, state conflicts, call broker), confirmed
  attaches (PID, EXE path, pointer width), every AOB scan (symbol, module,
  pattern, module base, RVA, result), definitions, symbol registrations,
  byte assertions (with expected vs. actual bytes on failure), every patch
  write (address, original and new bytes, read-back verification), all
  toggle/value/freeze attempts, wish replay on attach, state saves, and
  clean or unclean shutdown.
- **Errors** are logged with exception type, message and full traceback.

Logging is best-effort: a failed log write never changes trainer behavior,
and without the option no log file is created at all. The option does not
change plan identity (trainer ID) or state directories, so a log-enabled
trainer stays compatible with state created by a standard trainer.

## 6. Trainer window (touch-first row grid)

The generated trainer shows a compact row grid instead of per-record cards,
designed for touch operation on a Steam Deck:

- One row per record: 64 px switch rows, 72 px value rows (the row expands
  to 120 px with its inline editor), 48 px group section headers.
- Filter chips: **Switches / On / Saved / Values / Scripts / All**, plus a
  literal search field (name, ID or full parent path, case-insensitive).
  The **Scripts** view lists every script record — blocked and unselected
  ones included (with their reason) — and hides headings and value rows.
- **Tap anywhere on a switch row to toggle it**; the row flashes and shows
  a short confirmation chip, and the toggle tone plays. Before the target
  is attached, a tap manages the saved "auto-on for next game launch" wish.
- **Tap a value row** to expand its inline editor (draft field plus
  Apply / Freeze / +/- / Reset); draft editing never touches memory until
  Apply.
- **Group sections** are expanded by default, indented children, with an
  "n/N on" counter; the chevron collapses a section, and flagged groups
  (source activation semantics) carry a group toggle that runs the parent
  cascade.
- **Info** on a record: the small "i" chip at the row's right edge.
  `Status / help` shows the full trainer state; the status line shows the
  engine status and the reason of the last failed action (failed actions
  never open a modal dialog).
- **Context menu** on a row: right-click (mouse) or a 400 ms long-press
  (touch) anywhere on the row opens a menu with **Script preview** (the
  exact Auto Assembler / embedded Lua / global-program source that will
  run, or the normalized enable/disable operation list, in a read-only
  window), **Copy script text** (clipboard), **What is happening here**
  (plain-language assessment from the table data: staged gate and its
  providers, dependencies and dependents, one-shot flag, activation set,
  source hotkeys, runtime-verification state) and **Details** (the
  standard Info dialog).
- **Paging**: 80 px finger drag, mouse wheel, PageUp/PageDown or the
  pagination buttons; Escape closes the expanded value editor. No hover
  and no right-click anywhere; every interactive target is at least 48 px.
- Amber banners report hotkey conflicts and a failed table-Lua bootstrap
  (record scripts stay inactive then).

## 7. Windows Security (Smart App Control)

If Windows Security blocks the converter, the Master Trainer or a
generated trainer under **Smart App Control**, check that file's signature
and the Windows protection result. The 0.52.5 release binaries are
unsigned. Smart App Control offers **no per-app "allow" option**; a valid
signature from a trusted provider is the supported publishing path.
Whether Smart App Control can be re-enabled after turning it off depends
on the Windows update and device state (see [Microsoft's current FAQ](https://support.microsoft.com/en-us/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions)).

**Option A - code-sign the binaries (recommended, durable).** Obtain a
code-signing certificate from a trusted public CA (an OV or EV
code-signing certificate; a **self-signed certificate does NOT clear
Smart App Control** - the certificate chain must be trusted by Windows),
export it to a PFX file, and set the environment variables before
running the converter or a source build:

```powershell
$env:CT2TRAINER_SIGN_PFX = "C:\certs\my-code-signing.pfx"
$env:CT2TRAINER_SIGN_PFX_PASSWORD = "the-pfx-password"
# optional overrides (defaults: discovery under the Windows SDK bin
# roots, timestamp server http://timestamp.digicert.com)
$env:CT2TRAINER_SIGNTOOL = "C:\Program Files (x86)\Windows Kits\10\bin\<version>\x64\signtool.exe"
$env:CT2TRAINER_SIGN_TIMESTAMP_URL = "http://timestamp.digicert.com"
```

Alternatively, provision a trusted signing certificate and private key in
the current user's Windows `My` store and set its 40-digit SHA-1
thumbprint as `CT2TRAINER_SIGN_CERT_SHA1` instead of the PFX variables.
This path keeps a PFX password out of SignTool's process arguments;
configuring both identity paths is refused. The legacy PFX path still
uses SignTool's `/p` argument.

The configured path signs the converter and Master on a source build,
and each generated trainer, with signtool (SHA-256 digest and RFC-3161
timestamp). The post-0.52.5 source path checks the PE certificate-table
structure and runs `signtool verify /pa /all /tw /v` on the final file;
a verification failure or warning refuses publication. Release 0.52.5
predates this check and was unsigned. Test actual launch with Smart App
Control on before claiming that a signed release runs on a protected
Windows device.
Trainers generated before a certificate was installed must be
**regenerated** to carry the signature. A configured signing that
fails refuses the build / the generation with a named reason (`sign-…`
refusal in the status line / build log); it never ships an unsigned
binary. Without a configured signing identity the unsigned flow is
byte-identical and no signing happens at all.

**Option B - turn off Smart App Control on your own device.** Windows Security →
*App & browser control* → *Smart App Control settings* → *Turn off
Smart App Control*. This disables that protection for other apps too;
check the device's Windows version and settings for the available
re-enable path. Disabling it is a device-wide choice, not a CT2Trainer
setting.

## 8. Final acceptance

Final acceptance is **separate on Windows and on a real Steam Deck under
Proton with touch operation**; fixture tests and a green build do not
replace either measurement. After new Windows or Deck tests, **record the
observed build (versions, hashes, test setup, and result) in the
documentation before raising the status.**

Test protocols:

- [Proton / Steam Deck protocol](../tests/deck/compatibility-matrix.md) —
  the D0/D1 run sheets, prefix/runtime identity, process effect and touch
  measurement under Proton.
- [Own Windows test target](../tests/windows/fixture_target/README.md) —
  the self-owned `FixtureTarget.exe` console process and `fixture.ct` used
  for the Windows function gates.
