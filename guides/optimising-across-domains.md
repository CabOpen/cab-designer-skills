<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Optimising across domains (MDO): chaining discipline solvers from Excel

## Problem and when to use it

No single model owns your problem: aerodynamics lives in XFOIL/AVL,
propulsion in Qprop, availability in GRIF, costs and geometry in your
spreadsheet. **Multidisciplinary design optimisation (MDO)** is the
disciplined coupling of those discipline solvers under one optimiser.
CAB Innovation's technical note NT-CAB-EXT-2026-006 (4 November 2026,
“Interfaçage de [Cab Designer](https://cabinnovation.com/node/391) avec des codes de calcul externes” (Interfacing Cab Designer with external calculation codes)) documents
the mechanism and four industrial cases; this guide is its operational
summary. Tools: `cab-designer-external-interface` (the chaining), with
`cab-designer-optimisation`, `cab-designer-simulation` and
`cab-designer-optimisation-simulation-coupling` as the outer loops.
Concept background: [`Multidisciplinary design optimization`](https://en.wikipedia.org/wiki/Multidisciplinary_design_optimization)
(Wikipedia).

## The mechanism (sequential protocol)

Activation: defined name `External_Application = 1` in the workbook. The
first columns of the active sheet are action columns, executed left-to-right
at *every* candidate evaluation (and every Monte Carlo draw). The note's
canonical cycle (§2.1): `Calculation All` (propagate the `DATA` vector) →
preventive `Delete` of the previous result file → `Write` inputs/batch →
blocking `LaunchWait` → `Calculation All` → `Read` results line-by-line →
`Calculation All` (parse, constraints, penalised `Objective`).

Action primitives (§2.2 of the note, note `Delete` and the `LaunchScript`
spelling are additions beyond the V2 manual's list; treat the note as
governing for V3 couplings):

| Action | Target (line 2) | Behaviour |
| --- | --- | --- |
| `Calculation` | `All`/`Active` | full workbook recalculation (`Application.CalculateFull`) |
| `Delete` | full file path | deletes target before execution, prevents reading a previous iteration's results after a solver crash |
| `Write` | full file path | writes cell contents (lines 3+) as ASCII; stops at first empty cell |
| `Launch` | CLI command line | asynchronous launch |
| `LaunchWait` / `LaunchScript` | full command | blocking launch until process exit code returns |
| `Wait` | seconds | fixed pause |
| `Read` | full file path | copies result lines into column cells (line 3 onward) |

## The four golden rules (note §7)

1. **Type discrete choices rigorously in `DATA`** (`Integer`/`Binary`/
   `Alphanumeric`). A catalogue choice mistyped as `Real` gets fractional
   values (the note's example: profile index 11.01) and meaningless simplex
   derivatives.
2. **Delete before every launch**: a `Delete` column immediately before
   each `LaunchWait`/`LaunchScript`, so a crashed/failed solver leaves the
   result file absent rather than stale.
3. **Encapsulate decimals**: on French-locale Windows Excel writes `15,0`
   where Fortran/C++/Java solvers demand `15.0`, wrap every numeric
   written value as `=SUBSTITUTE(value,",",".")`.
4. **Fail with penalised defaults**: batch scripts pre-write aberrant
   defaults (CD = 999.0, thrust = 0.0, available time = 0.0) to the result
   file, so a solver failure yields a readable number, the constraint is
   violated flagrantly, and the 10⁹ penalty rejects the candidate without
   stopping the optimisation (no `#VALUE!` crash).

## Worked architectures (note §§3–6)

1. **Drone propeller ↔ Qprop (BEM)**, 6 `Real` variables (chord/twist at
   root/mid/tip, parabolic interpolation over 9 stations); minimise shaft
   power s.t. thrust ≥ 3.5 N, efficiency ≥ 50 %; 9 action columns
   (`Delete` → `Write` propeller/motor/batch → blocking launch → `Read` 7
   values → parse via `VALUE(SUBSTITUTE(...))`). Reported optimum:
   73.43 W at 3.503 N, η = 71.56 % (initial design was non-feasible).
2. **Wing ↔ XFOIL → AVL cascade**, 18 columns: XFOIL polars for root and
   tip profiles (catalogue of 12, discrete `Integer` indices) → Excel
   polar fits → AVL 3D (lift, induced drag, pitching moment) → minimise
   total drag s.t. static margin `Cma ≤ −0.05` and lift equilibrium.
   Mixed discrete/continuous search is the point: profile selection and
   planform geometry in one vector.
3. **Constellation ↔ GRIF/Moca-RP (stochastic)**, both flags on
   (`External_Application = 1`, `Optimisation_Simulation_Coupling = 1`);
   CSV parameters in, XML results out (1,956 lines), 10,000 life histories
   per candidate (~5 s); criterion is a *quantile* of available time
   (`NORM.INV(0.60; …) / 122,581 h`) under a budget quantile constraint,
   MDO where one discipline is itself a Monte Carlo simulation.
4. **Market garden ↔ Hector/Ouvretaferme (asynchronous)**, the exception
   that proves the pattern: no usable API and no external script
   (`External_Application = 0`); data flows Hector → Excel (PAC XML import
   of parcels, historical yields/prices/labour), optimisation/simulation/
   robust coupling run natively in Excel, and the optimised planting plan
   is re-imported into Hector by photographing the formatted block (OCR).
   See [Planning a market garden](planning-a-market-garden.md).

## Workflow

1. Partition the problem: what stays in Excel (geometry, mass/LCC balances,
   constraints, parsing) vs. what each external solver owns. Write the
   coupling order down, sequential columns are explicit, left-to-right,
   with no automatic fixed-point iteration; if disciplines must iterate to
   convergence, encode the loop as repeated column groups and say so.
2. Declare `DATA` with rigorous types (Rule 1); bounds from feasibility,
   not from the solver's defaults.
3. Build columns per discipline in dependency order, applying Rules 2–4
   (Delete → Write → LaunchWait → Read → Calculation) per solver.
4. Test one candidate manually end-to-end before optimising: force a
   solver failure and confirm the penalised-default path (Rule 4), and a
   locale check on decimals (Rule 3).
5. Optimise (or couple, for stochastic disciplines) and budget honestly:
   the note's timings are ~10 ms (Qprop), ~1.5 s (XFOIL+AVL), ~5 s
   (GRIF 10 000 histories) *per evaluation*, evaluations × that cost is
   your wall-clock.

Exit condition: retained `Init/End` vector with every discipline's outputs
(thrust/efficiency, CL/CD/Cma, availability/cost quantiles) quoted from
the same evaluation, plus the column chain that produced them.

## Pitfalls and abstention

- Sequential chaining is not a coupled solver: convergence of discipline
  iteration, parallelism and any multi-level decomposition are operator
  architecture choices, not built-ins, the journal paper presents
  multi-level (system/discipline) optimisation and compute-farm
  parallelisation as perspectives, not documented V3 features.
- Batch/token parsing (the note's `findstr`/`for /f` extraction) is
  workbook-specific craft: copy the pattern, then verify token mapping on
  a known case (Rule 4's defaults make failures visible, not correct).
- `Delete`/`LaunchScript` spellings come from the 2026 MDO note; the V2
  manual lists neither. Confirm against your installed V3 build.

## References

- Technical note NT-CAB-EXT-2026-006 (MDO external coupling):
  https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_NT-CAB-EXT-2026-006_EN.pdf
- Technical note V3 (Cab Designer suite overview): 
  https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_CAB_DESIGNER_v3_EN.pdf
- Downloads page (V3/V4 packages, tech notes, MDO Interface Kit): https://cabinnovation.com/logiciels/download.html
- Concept: [`Multidisciplinary design optimization`](https://en.wikipedia.org/wiki/Multidisciplinary_design_optimization),
  [Systems engineering](https://en.wikipedia.org/wiki/Systems_engineering) (Wikipedia)

## MDO Interface Kit (EN): ready-made examples

The [downloads page](https://cabinnovation.com/logiciels/download.html) offers the **MDO Interface Kit** (`Cab_Designer_Interface_Kit_EN.zip`): the NT-CAB-EXT-2026-006 note, a bilingual README, and the four worked Excel examples behind this guide (XFOIL/AVL wing, QPROP propeller, GRIF/Moca-RP constellation, Ouvretaferme market garden). Setup, per the kit README: extract to a simple path without spaces or special characters (e.g. `C:\CabDesigner_Kit\`); put `xfoil.exe`/`avl.exe`/`qprop.exe` beside the workbook or set `pathFolder`; unblock the file (Properties > Unblock); open with Cab Designer active and run an evaluation. Decimal locales matter twice: keep `=SUBSTITUTE(value,",",".")` before `Write`, and on dot-decimal systems replace `=VALUE(SUBSTITUTE(cell,".",","))` after `Read` with `=VALUE(cell)` or `=NUMBERVALUE(cell,".",",")`.
