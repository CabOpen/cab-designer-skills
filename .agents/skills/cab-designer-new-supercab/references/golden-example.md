<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: New Supercab (Markov architecture)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals. Preserve upstream UI labels verbatim (including `[sic]` spellings where applicable). Values are illustrative of the protein-hydraulic architecture pattern in the technical note, rounded.

## Input Prompt

"Our hydraulic generation has a 1-out-of-2 active/standby arrangement: the duty pump fails at λ = 1.0E-4/h, the standby switches over in 0.05 h, a failed unit is exchanged from a stock of 1 at μ = 0.5/h, and the workshop returns it in 24 h (TAT). Give me availability at 1,000 h and MTTF, and say what changes if we drop the spare."

## Routing Decision

- **Selected skill:** `cab-designer-new-supercab`
- **Why this tool fits:** Constant failure/repair rates, standby switchover and spares logistics fit the `m/N + S` redundancy model whose state graph the Boolean generator builds.
- **Rejected adjacent skills:**
  - `cab-designer-petricab`: needed only if repairers, queues or non-exponential durations make the dynamics non-Markovian; here every rate is constant.
  - `cab-designer-new-cabtree`: a static tree cannot represent repair, switchover time or stock depletion over a mission.

## Preconditions & Assumptions

- **System boundary:** Two pumps (`m = 1`, `N = 2`), one shared stock slot `S = 1`, single repairer. Power supply and pipework excluded.
- **Data / parameter status:** `LambdaOn`, `LambdaOff/λ*`, `Treconf`, `Mu`, `S`, `TAT`, mission time `T` from maintenance records; to confirm against the fleet log before quoting availability externally.
- **Manual / version anchor:** New Supercab manual §§1–4; English technical note NT-CAB-MKV-2026-008 v1.1 §5 pattern.

## Expected Output Artefact

Architecture evaluation row for the subsystem, with and without the spare, from `EvaluerSystemeGlobal` / `RedondanceComplete`.

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| `m`, `N` | `1`, `2` | 1-out-of-2 redundancy table |
| `S`, `TAT` | `1`, `24 h` | One spare; workshop turnaround |
| `Treconf` | `0.05 h` | Switchover rate `γ = 1 / Treconf` |
| `A(T = 1000 h)` with spare | `0.999xx` | Restore from stock at `1/μ = 2 h`, not the 24 h TAT |
| `A(T)` without spare (`S`, `TAT` blank) | lower, falls back to direct repair at `μ` | Documented `S = 0, TAT = 0` case |

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
