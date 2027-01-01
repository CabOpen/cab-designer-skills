<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Multi-domain (MDO) chaining: NT-CAB-EXT-2026-006

Source: CAB technical note NT-CAB-EXT-2026-006 (4 Nov 2026),
https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_NT-CAB-EXT-2026-006_EN.pdf
, extend the V2 manual §5.3 action list for V3 couplings. Full worked
guide: [optimising across domains](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/optimising-across-domains.md).

## Extended primitives (§2.2)

Beyond the manual's `Write`/`Read`/`Launch`/`Wait`/`Calculation`/
`LaunchWait`, the note documents:

- `Delete`, full path of the result file; deletes it before execution so
  a crashed solver cannot leave stale results for `Read` to ingest.
- `LaunchScript`, used as a synonym/form in the worked chains (blocking
  batch launch, e.g. `cmd.exe /c run_qprop.bat`, AVL via stdin redirect).
- `Write` stops at the first empty cell; `Read` copies lines successively
  into column rows 3+; `LaunchWait` blocks Excel until the process exit
  code returns.

Canonical evaluation cycle (§2.1): `Calculation All` → `Delete` →
`Write`(s) → `LaunchWait` → `Calculation All` → `Read` →
`Calculation All` (parse + penalised `Objective`).

## Golden rules (§7)

1. Type discrete catalogue choices `Integer`/`Binary`/`Alphanumeric` in
   `DATA`, never `Real` (the note's example: profile index 11.01 fed to
   the simplex).
2. `Delete` immediately before every `LaunchWait`/`LaunchScript`.
3. Wrap every numeric written via `Write` as `=SUBSTITUTE(value,",",".")`
   (French-locale Excel vs point-decimal solvers).
4. Pre-write penalised defaults in batch scripts (CD = 999.0, T = 0.0,
   available time = 0.0) so solver failure violates constraints at the
   10^9 penalty instead of crashing the loop with `#VALUE!`.

## Documented architectures

- **Qprop propeller** (§3): 9 columns, 6 `Real` chord/twist variables,
  minimise shaft power s.t. thrust ≥ 3.5 N, η ≥ 50 %; token extraction of
  7 results; optimum 73.43 W / 3.503 N / η 71.56 %.
- **XFOIL→AVL wing** (§4): 18 columns A–R; two XFOIL polar runs (root/tip
  from a 12-profile catalogue, discrete indices), Excel polar regression,
  AVL 3D with mass file; minimise CDtot s.t. `Cma ≤ −0.05`, `CL ≥ CLrequired`.
- **GRIF constellation** (§5): both flags on; CSV in / XML out;
  10,000 histories per candidate; quantile criterion
  `NORM.INV(0.60; mean, sd) / 122581 h` under a median-cost budget cap.
## MDO Interface Kit (EN) setup

Download: [Cab_Designer_Interface_Kit_EN.zip](https://cabinnovation.com/telechargements/notes_techniques/Cab_Designer_Interface_Kit_EN.zip) from the [downloads page](https://cabinnovation.com/logiciels/download.html). Kit contents: this note (`interface_kit_readme_fr_en.txt`), the note PDF, and four ready `.xlsx` examples (wing XFOIL/AVL, GRIF/Moca-RP constellation, QPROP propeller, Ouvretaferme market garden). The README's setup steps, which the manual does not state:

1. Extract the whole archive into a simple path with no spaces or special characters (example `C:\CabDesigner_Kit\`).
2. Place the solver executables (`xfoil.exe`, `avl.exe`, `qprop.exe`, from their official sites) in the same folder as the workbook, or set the `pathFolder` cell.
3. Unblock the `.xlsm`/`.xlsx` file (Properties > Unblock), open it with Cab Designer active, then run an evaluation or optimisation.
4. Decimal locales: the examples are configured for French Excel (comma decimal). Before `Write`, `=SUBSTITUTE(value,",",".")` may stay as is. After `Read` on a dot-decimal system, replace `=VALUE(SUBSTITUTE(cell,".",","))` with `=VALUE(cell)` or `=NUMBERVALUE(cell,".",",")` to avoid `#VALUE!` errors or a 1000× scaling error.

- **Hector market garden** (§6): asynchronous exception,
  `External_Application = 0`, PAC-XML import, native Excel
  optimisation/simulation/robust coupling, OCR photo re-import into
  Hector of the formatted plan block (B10:K19).
