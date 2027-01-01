<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: External interface (XFOIL/AVL wing, MDO Interface Kit)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals and the MDO Interface Kit workbooks. Preserve upstream UI labels verbatim. Paths below are the kit's Windows examples, renamed to a simple kit folder.

## Input Prompt

"Optimise my drone wing with XFOIL polars at root and tip feeding AVL: choose 2 profiles from the 12-profile catalogue and the twist distribution to minimise total drag `CDtot` at `CL ≥ CLrequired` with `Cma ≤ −0.05`. The solvers live in `C:\CabDesigner_Kit\`."

## Routing Decision

- **Selected skill:** `cab-designer-external-interface`
- **Why this tool fits:** The physics is not in Excel: polars and 3D coefficients come from external executables, so the design loop must drive them through the sequential `Write`/`Read`/`LaunchScript` columns.
- **Rejected adjacent skills:**
  - `cab-designer-optimisation` alone: it searches variables but cannot run XFOIL/AVL; it is the outer loop, this skill is the coupling mechanism.
  - `cab-designer-simulation`: no uncertainty is requested here; Monte Carlo would only multiply solver cost.

## Preconditions & Assumptions

- **System boundary:** Wing geometry variables in Excel, XFOIL root/tip polars, AVL 3D evaluation. Structure, mass budget beyond AVL's mass file, and propulsion excluded.
- **Data / parameter status:** 12 candidate profiles on sheet `Profils` (kit workbook `Aile d'avion AVL XFOIL.xlsx`); discrete profile indices typed `Integer`, never `Real` (NT-CAB-EXT-2026-006 §7).
- **Manual / version anchor:** User Manual EN §5.3–§5.4; technical note NT-CAB-EXT-2026-006 §§2, 4, 7; Interface Kit README (setup and decimal-locale rules).

## Expected Output Artefact

Action-column cycle on sheet `Model`: `Calculation All` → `Delete` (`polaire.txt`) → `Write` root profile → `Write` tip profile → `LaunchScript` (`cmd.exe /c commands.bat`) → `Read` polar → … second station … → AVL `LOAD`/`MASS` runs → `Calculation All` scoring the penalised `Objective`.

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| `External_Application` | `1` | Defined name activating the gateway |
| Profile indices | root/tip integers in `DATA` | Discrete catalogue choice, §7 rule 1 |
| `CL` constraint | `CL ≥ CLrequired` | Violated softly by pre-written defaults on solver failure (CD = 999.0) |
| `Cma` constraint | `Cma ≤ −0.05` | Pitching moment from the AVL read-back |
| `Objective` | `-CDtot + Penalty` | Sign per max/min sense; exit code checked by `LaunchWait`/`LaunchScript` |

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
