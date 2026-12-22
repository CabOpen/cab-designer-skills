<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Gates, distributions and results (New Cabtree Manual FR §§1–5, annex)

## Workbook sheets (§2)

| Sheet | Role |
| --- | --- |
| `FaultTree_Input` | entry interface: Top Event expression, subsystem equations, basic-event laws, main command bar |
| `FaultTree_CutSets` | analytics dashboard: global probability, exhaustive ordered minimal cut sets, Pareto importance ranking |
| `FaultTree_Diagram` | vector rendering of the full tree (Top Event and decomposed subsystems) |

## Gates (§1.2, symbols as documented)

| Gate | Symbol | Note |
| --- | --- | --- |
| AND (ET) | `*` | active redundancy |
| OR (OU) | `+` | single point of failure |
| XOR (OU Exclusif) | `^` |, |
| NOT (NON) | `~` | inhibitor / invalidation condition |
| VOTE k/n | `k(a,b,c...)` | majority vote, auto-decomposed into canonical combinations |
| Subsystem | `G1, G2, …` | recursive substitution to 30 depth levels |

Exact probability formulae per gate are equation objects in the manual
extraction, TODO / Unverified in source; do not transcribe from extracted
text.

## Basic-event distributions (§4)

Drop-down `Distribution` with parameters 1–4 and analytic unavailability
`Q(t)`: `Constant`, `Exponential`, `Exp_Repairable`, `Exp_Periodic`,
`Weibull`, `Normal` (parameter 3 unused), `Lognormal` (parameter 4 unused),
`Triangular` (per its distribution law). Parameter meanings per law are
table/equation objects, confirm in the workbook before prescribing values.

## Solver and outputs (§§1.1, 1.3, 5)

- AST Boolean compiler: dynamic grammar validation, parenthesis control,
  automatic recursion-loop detection.
- Repetition handling: Shannon pivotal decomposition,
  `P = q_i·P(·|i failed) + (1−q_i)·P(·|i nominal)`, with dynamic memoisation
  of reduced sub-expressions.
- MOCUS optimised with cut-off: MCS extraction, Boolean absorption
  simplification, discard below adjustable truncation threshold.
- Importance: Birnbaum structural factor and Fussell-Vesely factor, joint
  Pareto diagram; `DESSINER` vector tree; `RAPPORT` Word/PDF justification
  dossier in one click.

## Worked annex (aeronautical emergency braking, condensed)

Loss of emergency deceleration on landing; basic events `a` hydraulic pump
(`Exponential`), `b` regulation servovalve (`Weibull`), `c` circuit pressure
sensor (`Exp_Repairable`), `d` emergency spoiler deployment (`Exp_Periodic`),
`e` electrical control bus (`Constant`); emergency line uses 2-out-of-3 vote
logic. Manual reports exact global Top Event probability, order‑3 and
order‑4 minimal cut sets, and pressure sensor `c` as the Pareto-critical
component present in all cut sets. Numeric values are equation/table objects
in the source extraction, TODO / Unverified in source: read them from the
manual annex tables, do not reconstruct them.
