<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Method selection, metrics and cross-checks (Runbook 1/2/3/11/34/40/42/48)

## Selection by question shape

| Question | Route | Primary output |
| --- | --- | --- |
| What can fail, with what effect and priority? | FMECA/APR bottom-up (Failcab) | ranked modes, criticity/IPR, actions |
| Probability of one feared event from combinations? | Fault tree (Cabtree) | `P(Top)`, minimal cut sets, Birnbaum/Fussell-Vesely |
| Availability over time with repair/standby at constant rates? | Markov (Supercab) | `A(t)`, asymptotic A, MTTF/MTBF/MUT/MDT, PFD/PFH context (Runbook 40) |
| Timed dynamics: queues, shared repairers, spares, guards? | Petri nets (Petricab) | mean availability `E[A]`, costs, bottlenecks |
| Distribution of a workbook result under uncertain inputs? | Monte Carlo (simulation) | mean/SD/quantiles/threshold probabilities |
| Laws themselves unknown (test/field data)? | Fitting first (Cabmodel) | fitted law + Fisher intervals, then re-enter above |

Runbook 42's framing governs the split: deductive top-down (feared event → causes,
Runbook 42 §1.1 functional questioning: loss/degradation/untimely functioning,
environment perturbations and sensitivities) vs inductive bottom-up
(component failures → equipment → subsystem → system effects; the FMECA
route, §1.2 of the Runbook). Risk treatment is prevention (reduce probability)
or protection (reduce severity).

## Metrics as documented (name them, never blur them)

- `R(t)` / `Q(t) = 1 − R(t)`, reliability/unavailability at `t` (Cabtree
  basic events, Cabmodel laws).
- `P(Top Event)`, exact union of retained minimal cut sets at the stated
  truncation threshold (Cabtree §5.1).
- Availability at `t` and asymptotic availability (Supercab Markov);
  MTTF (first passage, fundamental matrix), MTBF/MUT/MDT (asymptotic
  boundary-crossing frequencies).
- **Mean** availability `E[A]` over a horizon (Petricab §5.1, explicitly
  not point availability), with confidence interval.
- PFD/PFH for safety architectures (Runbook 40: Markov evaluation confronted
  with EN 61508 part-6 formulas).
- Criticity colours (1/2/3) and automotive IPR = G×O×D, prioritisation
  scores, not probabilities (Failcab §§3.2/6).

## Cross-check patterns

- **Runbook 1**, several SdF evaluation methods on one water-supply system
  (reservoir, level sensors…): same system, same data, methods compared.
- **Runbook 2**, analytic calculation vs Monte Carlo on identical-element
  assemblies (reliability at 1000 h).
- **Runbook 48**, one architecture, several modelling tools, chosen as detail
  requires.
- **Runbook 11**, networked systems (energy, telecoms, transport): service
  offered to users as the metric, via subsystem composition
  (`=EvaluerSystemeGlobal(...)`) or fault trees.
- **Runbook 34 (ARGENO)**, field-installation production availability at scale:
  many producing units, shared resources (Petricab/GRIF shape).
- **Runbook 3**, mechatronic loop (computer + position sensor + motor): risk
  analysis table first (feared event → system effect → reduction action:
  redundancy, breaker/fuse on the shared 28 VDC bus), reliability
  evaluation second, the identification→quantification sequence in miniature.
- **Runbook 69**, conservative analytic operational-availability formulas as
  the cheap first estimate before Markov/simulation.
