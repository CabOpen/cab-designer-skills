<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: Petricab (stochastic Petri net)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals. Preserve upstream UI labels verbatim (including `[sic]` spellings where applicable). Values are illustrative.

## Input Prompt

"Simulate our satellite constellation operations: 6 orbital planes, satellites fail with a Weibull wear law, replacements are launched in batches of 4 (180 M€ per launch) only when the on-orbit stock drops below 5, and one launch pad serialises the launches. Mean availability over 10 years and cumulative launch cost, please."

## Routing Decision

- **Selected skill:** `cab-designer-petricab`
- **Why this tool fits:** Non-exponential (Weibull/CUMULD) wear, a guarded batch-reorder rule and a single shared launch resource are token dynamics with predicates, not constant-rate states.
- **Rejected adjacent skills:**
  - `cab-designer-new-supercab`: Markov chains assume exponential/memoryless transitions and cannot express the stock-threshold guard or batch launches.
  - `cab-designer-new-cabtree`: static Boolean quantification; no mission-time evolution, queues or costs.

## Preconditions & Assumptions

- **System boundary:** On-orbit fleet, stock place, launch queue and shared pad. Ground segment and collision risk excluded.
- **Data / parameter status:** Wear law per satellite from Cabmodel fit (to confirm); launch delay, batch size and cost as stated parameters; horizon `10 years`, replication count to fix before running.
- **Manual / version anchor:** Petricab manual §§1–5; English technical note NT-CAB-RDP-2026-009 §2.

## Expected Output Artefact

`Resultats_MC` headline lines after `Générer & Simuler` (Generate & Simulate):

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| `E[A]` (mean availability) | `0.92` (illustrative) | **Mean over the horizon**, not point availability at a date (§5.1) |
| Confidence interval | `[0.91 ; 0.93]` at the chosen level | From the replication set, basis stated |
| `Cout_Total` (global variable) | cumulative launch cost counter | Incremented by the transition action on each batch launch |
| Bottleneck diagnosis | mean markings / mean firings per transition | Shared pad shows as the saturated transition |

Syntax anchors: guard `M(Stock_Orbite) < 5` on `Lois_Transitions` (`Garde / Prédicat`, Guard / Predicate), wear law `WEIBULL` or `CUMULD`, pad transition `Priorité` (Priority) for conflicts.

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
