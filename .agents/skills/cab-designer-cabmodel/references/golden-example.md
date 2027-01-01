<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: Cabmodel (reliability-law fitting)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals. Preserve upstream UI labels verbatim (including `[sic]` spellings where applicable). Values are the technical note's published worked case.

## Input Prompt

"Fit our actuator accelerated-life test: 20 units at 70 °C and 105 °C, 12 failures and 8 suspensions at 1,500 h, use condition 25 °C. Give me B10 at use conditions with its confidence interval, and say whether Weibull 3P + Arrhenius beats the alternatives."

## Routing Decision

- **Selected skill:** `cab-designer-cabmodel`
- **Why this tool fits:** Censored failure times under two stresses must be converted to equivalent time and fitted by maximum likelihood, with Fisher intervals and AIC/BIC model choice.
- **Rejected adjacent skills:**
  - `cab-designer-optimisation`: it searches design parameters of a spreadsheet criterion; it does not fit censored lifetime laws or acceleration physics.
  - `cab-designer-new-failcab`: consumes published failure rates; it cannot estimate them from this test.

## Preconditions & Assumptions

- **System boundary:** Actuator population and the two test temperatures only; field returns excluded from this fit.
- **Data / parameter status:** 12 exact failures, 8 right-censored at 1,500 h (declared censoring syntax before fitting); Arrhenius chosen as the acceleration law, activation energy fitted jointly.
- **Manual / version anchor:** Cabmodel manual §§1–2 and annex; English technical note NT-CAB-MOD-2026-010 §5 case 1; presentation slide 15 for the same case.

## Expected Output Artefact

Fitted-model summary line (`Fit` via AlgoG maximum likelihood), validated against the Kaplan-Meier steps.

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| Model | `Weibull 3P + Arrhenius` | Selected over 2P/lognormal candidates by AIC/BIC |
| `E_a` | `0.68 eV` | Jointly fitted with the law parameters |
| `β` / `η` / `γ` | `1.82` / `4,250 h` / `145 h` | `γ` is the guaranteed-survival threshold at use conditions |
| `B10` at 25 °C | from `R(t) = 0.90` | With Fisher two-sided interval `[CI Lower ; CI Upper]` |
| Validation | Kaplan-Meier overlay (`Plot Charts`) | Fitted `R(t_eq)` against empirical steps |

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
