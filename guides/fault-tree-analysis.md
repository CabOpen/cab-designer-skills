<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Fault Tree Analysis: from a feared event down to basic failures

## Problem and when to use it

One feared outcome, loss of braking, loss of service, top event, and you
need its probability, the minimal failure combinations that cause it, and
which basic events dominate. That deductive, top-down quantification is
**Fault Tree Analysis (FTA)**, standardised as CEI 61025 / ARP4761 in the
New Cabtree manual. Concept background:
[Fault tree analysis](https://en.wikipedia.org/wiki/Fault_tree_analysis),
[Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering)
(Wikipedia). Tool: `cab-designer-new-cabtree`; start from the
[guide index](index.md) and the
[reliability guide](assessing-system-reliability.md) for tool selection.

## The model in one page (Manual §§1–2)

The Top Event is a Boolean function of basic events and hierarchical
subsystems. Cabtree's gate vocabulary:

| Gate | Symbol | Meaning |
| --- | --- | --- |
| ET (AND) | `*` | all inputs needed (active redundancy) |
| OU (OR) | `+` | any input suffices (single point of failure) |
| OU Exclusif (XOR) | `^` | exactly one |
| NON (NOT) | `~` | inhibitor / invalidation condition |
| VOTE k/n | `k(a,b,c...)` | k-out-of-n, auto-decomposed into canonical combinations |
| Subsystem | `G1, G2, …` | modular blocks, recursive substitution to 30 levels |

Each basic event carries a reliability distribution (`Constant`,
`Exponential`, `Exp_Repairable`, `Exp_Periodic`, `Weibull`, `Normal`,
`Lognormal`, `Triangular`; parameters 1–4) giving its unavailability
`Q(t)`. Workbook sheets: `FaultTree_Input` (expressions, laws, command
bar), `FaultTree_CutSets` (probability, minimal cut sets, Pareto ranking),
`FaultTree_Diagram` (vector rendering).

**Repeated events are the trap FTA exists to handle.** The same component
appearing in several branches makes independent propagation overestimate
risk; Cabtree instead applies Shannon pivotal decomposition with dynamic
memoisation of reduced sub-expressions (Manual §1.1). If you hand-combine
such a tree in a spreadsheet, that overestimate is what you'll produce,
cf. Runbook 2's calculation-vs-simulation comparison.

## Workflow

1. **Open and configure.** `CABTREE.xlsm`, choose language (Français/
   English/Español), tick `Example` for the aeronautical school case or
   start blank (§3 step 1).
2. **Write the logic.** Top Event title + global expression (manual's
   example form `(G1+G2)*~d`); each subsystem defined below it
   (`G1 = a*b*c`, vote `G2 = G1+2(c,d,e)`). Iterate until the syntax check
   cell says `OK` (undeclared variable, unbalanced parenthesis, circular
   reference are the documented error classes).
3. **Parametrise basic events** (label, `Distribution`, parameters 1–4),
   then `Calculer` for unit unavailabilities `Q(t)` propagated through
   the tree.
4. **Cut sets.** `COUPES` runs MOCUS: minimal combinations triggering the
   Top Event, absorption-simplified, ordered by criticality, with
   sub-threshold sets discarded at the adjustable truncation cut-off
   (the manual's default value is an equation object in extraction,
   TODO / Unverified in source: read it in the workbook). The exact Top
   Event probability is the exact probabilistic union of retained cuts.
5. **Importance.** Birnbaum factor (pure structural sensitivity,
   independent of the event's own probability) and Fussell-Vesely factor
   (relative contribution to global unavailability), with the combined
   Pareto histogram/cumulative curve, this is your redesign priority list.
6. **Draw and report.** `DESSINER` renders the IEC 61025 vector tree
   (AND blue, OR yellow, XOR salmon, NOT light red, vote orange; basic
   events green, short/full designations selectable); `RAPPORT` compiles
   the Word/PDF justification dossier (assumptions, Top Event summary,
   unit probabilities, full cut-set/importance tables, Pareto + tree).

Exit condition: exact `P(Top)` named, retained cut sets listed with the
truncation threshold stated, and the dominant events identified by name.

## Worked pattern (manual annex: emergency braking)

Loss of emergency deceleration on landing: main hydraulic line in series
with an emergency line carrying 2-out-of-3 vote logic; basic events are a
hydraulic pump (`Exponential`), regulation servovalve (`Weibull`),
pressure sensor (`Exp_Repairable`), spoiler deployment (`Exp_Periodic`)
and control bus (`Constant`). The manual reports the exact global
probability, order-3 and order-4 minimal cut sets, and the pressure sensor
as Pareto-critical (present in all cut sets). The annex's equation and
numeric values are table/equation objects in extraction,
TODO / Unverified in source: read them from the manual annex, do not
reconstruct them.

## Cross-checks the runbooks insist on

- **Runbook 1/Runbook 2:** compare FTA quantification against analytic calculation and
  Monte Carlo simulation of the *same* system (identical elements,
  reliability at 1000 h in Runbook 2), method agreement within tolerance
  validates both; disagreement localises assumption errors.
- **Runbook 48:** one architecture treated by several modelling tools as detail
  requires, FTA for static combinations, Markov/Petri when repair and
  standby dynamics enter (see the reliability guide's selection table).
- **FMECA counterpart:** FTA reasons top-down from the feared event;
  FMECA/FMECA reasons bottom-up from component modes (Runbook 42), the two
  meet in the middle: FMECA enumerates modes FMEA-style, FTA combines
  them into the feared event. See [FMECA / FMEA analysis](fmeca-fmea-analysis.md).

## Pitfalls and abstention

- Repeated (shared) events quantified by naive independence: overestimated
  risk, insist on the Shannon/memoised solve (§1.1).
- Truncation cut-off silently discarding low-probability sets biases
  `P(Top)` downward: state the threshold with every probability.
- FTA is static: repair, standby switching and sequencing over time need
  Supercab/Petricab, not a bigger tree.
- Exact gate formulae, distribution parameter conventions and the cut-off
  default are equation objects in extraction: TODO / Unverified in source.

## Runbooks and examples for reference

- Runbook 1, Comparer des méthodes d'évaluation de SdF (alimentation en eau) [Comparing dependability assessment methods (water supply)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%201.pdf
- Runbook 2, Calcul vs simulation de Monte-Carlo [Calculation versus Monte Carlo simulation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%202_0.pdf
- Runbook 16, Stratégie de déploiement d'une constellation de satellites [Deployment strategy for a satellite constellation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2016.pdf
- Runbook 42, AMDEC et analyses dysfonctionnelles [FMECA and dysfunctional analyses]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2042.pdf
- Runbook 48, Évaluation d'une architecture (plusieurs outils) [Evaluating an architecture (several tools)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2048.pdf

## Concept references

Background reading (Wikipedia): [Fault tree analysis](https://en.wikipedia.org/wiki/Fault_tree_analysis), [Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering), [Sensitivity analysis](https://en.wikipedia.org/wiki/Sensitivity_analysis).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
