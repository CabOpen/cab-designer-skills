<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: Simulation (Monte Carlo distribution)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals. Preserve upstream UI labels verbatim (including `[sic]` spellings where applicable). Values are illustrative.

## Input Prompt

"For this fixed set of project cash flows, costs and durations are uncertain. Costs follow triangular laws, durations lognormal. Give me the distribution of final cost: mean, standard deviation, the 90% quantile, and the probability of exceeding the 1.2 M€ budget. Do not optimise anything yet."

## Routing Decision

- **Selected skill:** `cab-designer-simulation`
- **Why this tool fits:** One configuration, random inputs, and the deliverable is a distribution (mean/quantile/exceedance) from `RANDOM`/`SIMULATION_RESULTS`.
- **Rejected adjacent skills:**
  - `cab-designer-optimisation`: deterministic search; it takes no random variables and returns no distribution.
  - `cab-designer-assessment-and-curves`: evaluates one parameter configuration, it does not propagate input uncertainty.

## Preconditions & Assumptions

- **System boundary:** The cash-flow model as built; prices/durations are the random inputs, scope and structure fixed.
- **Data / parameter status:** Law names and parameters per `RANDOM` row (triangular costs, lognormal durations); simulation count stated with the results. Seeds/reproducibility: TODO / Unverified in source, do not promise a reproducible run.
- **Manual / version anchor:** User Manual EN §3; runbooks on rare-event/quantile estimation (Runbooks 15, 17, 26).

## Expected Output Artefact

`SIMULATION_RESULTS` lines for the final-cost cell after the run:

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| `*_Average` | mean final cost | Named result cell created by the run |
| `*_Quantile` (90%) | `Q90` final cost | The budget-risk figure the requester asked for |
| Exceedance probability | `P(cost > 1.2 M€)` | Threshold output type, threshold stated |
| Standard deviation | `*_Standard` deviation cell | Dispersion alongside the mean |

Side effect to expect: the `Monte_Carlo_Simulation = true` defined name now exists in the file (enables coupling later).

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
