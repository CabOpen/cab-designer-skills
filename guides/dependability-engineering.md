<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Dependability engineering: identify, quantify, cross-check, act

## Problem and when to use it

“Is this system dependable?” decomposes into four questions, will it do
its job (**reliability**), is it there when needed (**availability**), can
it be restored (**maintainability**), and can it hurt (**safety**), and no
single formalism answers all four. This guide is the discipline-level
workflow that sequences the CAB Designer methods; each method's execution
detail lives in its own skill and guide. Background:
[Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering),
[Failure mode and effects analysis](https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis),
[Fault tree analysis](https://en.wikipedia.org/wiki/Fault_tree_analysis)
(Wikipedia). The router skill is `cab-designer-dependability`.

## The method map

| Your question | Method (skill) | Headline output |
| --- | --- | --- |
| What can fail, how, and what happens? | FMECA/APR bottom-up (Failcab) | ranked modes, criticity/IPR, actions |
| Probability of this feared event? Dominant causes? | Fault tree (Cabtree) | `P(Top)`, cut sets, importance factors |
| Availability over time, repairable, constant rates? | Markov (Supercab) | `A(t)`, asymptotic A, MTTF/MTBF/MUT/MDT |
| Queues, shared crews, spares, timed guards? | Petri nets (Petricab) | mean availability `E[A]`, costs, bottlenecks |
| Distribution of a result under uncertain inputs? | Monte Carlo (simulation) | mean, SD, quantiles, threshold probabilities |
| Laws/rates unknown, derive them from data? | Fitting (Cabmodel) | fitted law, acceleration, Fisher intervals |
| Best design/maintenance settings? | Optimisation around the above | periods, stocks, redundancy choices |

Dedicated guides: [FMECA/FMEA](fmeca-fmea-analysis.md),
[Fault Tree Analysis](fault-tree-analysis.md),
[Markov processes](markov-processes.md),
[Stochastic Petri nets](stochastic-petri-nets.md),
[Monte Carlo simulation](monte-carlo-simulation.md),
[Fitting reliability and test data](fitting-reliability-and-test-data.md),
[Optimising maintenance and spares](optimising-maintenance-and-spares.md).

## Workflow (Runbook 42 framing → Runbook 1/2/48 discipline)

1. **Identify, iteratively.** Runbook 42: search and identify risks, rank by
   severity and/or occurrence, then treat, prevention to reduce
   probability, protection to reduce severity. Bottom-up FMECA/APR
   (Failcab, 5 guide words for the functional pass) enumerates modes;
   the deductive pass questions each function for loss, degradation or
   untimely operation, including environmental perturbations and
   sensitivities. Decomposition granularity is your choice, functional,
   temporal, process, task (Runbook 42 §1.1), but state it.
2. **Fit what is unknown.** Rates/laws from tests or field returns via
   Cabmodel before quantifying (heterogeneous conditions, censoring,
   acceleration, Runbook 33/36 patterns in the fitting guide).
3. **Quantify by shape, not habit.** Static combinations → fault tree;
   memoryless repairable dynamics → Markov; timed/resource dynamics →
   Petri; arbitrary workbook uncertainty → Monte Carlo. Standards named
   in the sources anchor formats: CEI 61025/ARP4761 (fault trees),
   CEI 60812 & MIL-STD-1629A & AIAG-VDA (FMECA variants), EN 61508
   safety architectures (Runbook 40).
4. **Name the metric.** `R(t)`/`Q(t)`; `P(Top)` at a stated truncation;
   `A(t)` vs asymptotic availability vs horizon-mean `E[A]`; MTTF/MTBF/
   MUT/MDT; PFD/PFH; Birnbaum/Fussell-Vesely; criticity/IPR scores.
   Most dependability disputes are metric confusions, not arithmetic.
5. **Cross-check (Runbook 1/Runbook 2/Runbook 48).** Same system, same data, second
   formalism: Runbook 1 compares evaluation methods on one water-supply system,
   Runbook 2 calculation vs Monte Carlo, Runbook 48 one architecture across tools.
   Start from Runbook 69's conservative analytic availability for a cheap bound.
   Report the gap.
6. **Act and record residual risk.** Importance/criticity ranking drives
   redundancy, prevention/protection actions, maintenance periods and
   spares (maintenance guide); Runbook 3's mechatronic table (feared event →
   system effect → action: redundancy here, breaker there) is the output
   format to imitate. Exit condition: a statement naming boundary, modes,
   methods, metrics, assumptions and remaining risks.

## Worked micro-pattern (Runbook 3, armed actuator chain)

A computer drives a motor from a position sensor (processor + RAM +
28 VDC converter feed). Step 1 (Failcab-style): converter loss, input
short-circuit, sensor/electronics failures as feared events with system
effects and actions (redundancy except the mechanism itself; breaker/fuse
protecting the general bus). Step 2: quantify the surviving architecture
with the method its shape dictates (fault tree for the feared loss event;
Markov/Petri once repair enters). Steps 3–5: name `P(loss)` vs availability,
cross-check by simulation, act on the dominant cut set or mode.

## Pitfalls and abstention

- Quantifying before identifying: a precise number for an incomplete mode
  list (Step 1 exists to prevent this).
- Scores quoted as probabilities (IPR, criticity colours) or `E[A]` quoted
  as `A(t)`: the two most common dependability reporting errors in these
  sources.
- Independence, repair-as-new and instantaneous-switching assumptions are
  embedded differently in each formalism, list them per method, per Runbook 68.
- Standards beyond those named above are TODO / Unverified in source here.

## Runbooks and examples for reference

- Runbook 1, Comparer des méthodes d'évaluation de SdF (alimentation en eau) [Comparing dependability assessment methods (water supply)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%201.pdf
- Runbook 2, Calcul vs simulation de Monte-Carlo [Calculation versus Monte Carlo simulation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%202_0.pdf
- Runbook 3, Analyse de risques et fiabilité d'un système mécatronique [Risk analysis and reliability of a mechatronic system]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%203.pdf
- Runbook 11, Fiabilité opérationnelle de systèmes en réseaux [Operational reliability of networked systems]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2011.pdf
- Runbook 34, Exploitation d'une installation pétrolière (ARGENO V.2) [Operating an oil installation (ARGENO V.2)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2034.pdf
- Runbook 40, Évaluation des architectures EN 61508 [Evaluating EN 61508 architectures]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2040.pdf
- Runbook 42, AMDEC et analyses dysfonctionnelles [FMECA and dysfunctional analyses]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2042.pdf
- Runbook 48, Évaluation d'une architecture (plusieurs outils) [Evaluating an architecture (several tools)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2048.pdf
- Runbook 69, Disponibilité opérationnelle par formules analytiques [Operational availability by analytic formulas]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2069_0.pdf

## Concept references

Background reading (Wikipedia): [Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering), [Failure mode and effects analysis](https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis), [Fault tree analysis](https://en.wikipedia.org/wiki/Fault_tree_analysis), [Markov chain](https://en.wikipedia.org/wiki/Markov_chain), [Petri net](https://en.wikipedia.org/wiki/Petri_net).

CAB tools pages: [CAB Designer product page](https://cabinnovation.com/node/391), [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
