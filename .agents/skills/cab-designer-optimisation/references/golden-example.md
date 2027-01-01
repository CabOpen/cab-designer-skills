<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: Optimisation (deterministic criterion)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals. Preserve upstream UI labels verbatim (including `[sic]` spellings where applicable). Values are illustrative.

## Input Prompt

"Size a solar-concentrator spiral: maximise annual yield over the four spiral coefficients (all in bounds), subject to receiver temperature ≤ 240 °C and aperture ≤ 3.2 m. The model is deterministic, in cells. Find the best coefficients and report whether the constraints are satisfied."

## Routing Decision

- **Selected skill:** `cab-designer-optimisation`
- **Why this tool fits:** A deterministic spreadsheet criterion over bounded real variables with inequality constraints is exactly the hybrid genetic/simplex search over `DATA`/`RESULT`.
- **Rejected adjacent skills:**
  - `cab-designer-optimisation-simulation-coupling`: no random inputs; coupling would only slow the search.
  - `cab-designer-external-interface`: the calculation already lives in the workbook; no external solver to drive.

## Preconditions & Assumptions

- **System boundary:** Concentrator geometry and thermal model in the workbook. Weather variability is a later simulation question, excluded here.
- **Data / parameter status:** Four `Real` variables with `Min`/`Max` in `DATA`; yield and the two constraints as named `RESULT` cells feeding `Objective` with penalty handling.
- **Manual / version anchor:** User Manual EN §2; runbook pattern Runbook 18 (solar concentrator).

## Expected Output Artefact

Retained optimum after a recorded run (`Reset` first run, warm start only as a recorded decision):

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| Variable `x1..x4` (`DATA`) | retained end values | `Real` between `Min`/`Max` |
| `Objective` | maximised yield (named cell) | Sense (Max) stated; penalty factor as run |
| Constraint 1 | receiver temperature ≤ 240 °C: satisfied | Checked on the returned values, not assumed |
| Constraint 2 | aperture ≤ 3.2 m: satisfied | Idem |

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
