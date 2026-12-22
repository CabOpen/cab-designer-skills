<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Optimising maintenance and spare stocks: keep the service, cut the cost

## Problem and when to use it

A repairable system must stay in service for years. The design questions
are economic: how often to maintain preventively, how many spare parts to
stock (shared across a fleet?), how many repair teams, and when to replace
non-repairable items outright. This cluster of runbooks and examples treats
exactly those questions; the tools are New Supercab (Markov maintenance
policies), Petricab (repairer pools, spares logistics loops) and Cab
Designer optimisation (periods and stock levels as decision variables).
Start from the [guide index](index.md); choose the evaluation formalism
with [Assessing system reliability](assessing-system-reliability.md).

## Step 1: Model the maintenance policy (Supercab)

1. States = equipment condition/outcome of maintenance actions. Runbook 22
   frames the modelling choice: after corrective maintenance an item may be
   "as good as new", restored to an intermediate state, etc.; Runbook 25
   extends it to preventive + corrective maintenance of wearing equipment.
2. In New Supercab, encode failure/repair/visit rates in `MAT` (direct
   mode) or as redundancy-with-repair structures (`=Redondance(...)`,
   `=RedondanceComplete(m, N, S, LOn, [LOff], [Mu], [Trec], [TAT], [T], [Repairer])`
   where `S` is spares stock and `TAT` the replenishment delay, the
   documented UDF for exactly this stock-and-repair loop).
3. Read availability at `T`, asymptotic availability, MTTF/MTBF/MUT/MDT;
   Runbook 69 shows the conservative analytic-formula shortcut for a rough
   operational-availability figure before any of this machinery.

## Step 2: Optimise periods and stocks (optimisation / coupling)

1. Make the policy parameters decision variables in `DATA`: preventive
   maintenance period (Real/Integer), spare stock levels (Integer),
   repairer count (Integer, cf. the production-system pattern with
   supplier choices and repairer numbers), replacement age for
   non-repairables.
2. Criterion in `RESULT`: minimise maintenance + stockout + spareholding
   cost, constrained by operational availability ≥ target (inequality
   between cells). Run the hybrid optimiser (penalty or barrier per the
   optimisation skill). Runbook 7 (preventive maintenance optimisation),
   Runbook 9 (electrical-system maintenance, optimisation from the Journal
   list) and Runbook 55 (operational availability & maintenance optimisation)
   are this pattern.
3. Runbook 72 (Maintien en Condition Opérationnelle, MCO) frames the output as
   a *plan*: optimisation to schedule maintenance actions while improving
   product availability, carry the optimised periods into a dated action
   plan, with owners, not just numbers.

## Step 3: Fleet spares and shared stocks (Petricab / Runbook 13 / Runbook 5)

1. Independent per-unit stocks waste money when failures are rare: Runbook 13
   (spare-stock optimisation over a fleet of constant-failure-rate
   components) and Runbook 5 (repairable system with possibly shared spares)
   compare provisioning strategies.
2. In Petricab, model the logistics loop explicitly: failed units →
   repair (shared repairer pool place) → returned-to-stock place, with
   `T_Retour_TAT`-style exponential replenishment and the standby-with-stock
   generator pattern (Annexe B.2: `Nom_Stock`, `Nom_EnTAT`, deterministic
   exchange). Global variables count failures, repairs and costs.
3. Read `Resultats_MC`: mean availability `E[A]` (whole horizon, not point
   availability), expected costs, mean markings (queue lengths at the
   repair resource = your bottleneck).

## Step 4: Replace or overhaul? (non-repairables)

Runbook 37 treats non-repairable items: mortality laws fitted from field data
(Cabmodel skill), then the optimal replacement instant balancing failure
risk against replacement cost. Feed the fitted law's parameters into the
Step-2 optimisation as the replacement-age variable's basis.

Exit condition: a maintenance plan stating periods, stock levels, repairer
numbers and replacement ages, each with its availability/cost basis and
the formalism (Markov rates vs Petro mean availability) that produced it.

## Pitfalls and abstention

- "As good as new" after repair is a modelling *choice* (Runbook 22), not a
  default: state the post-maintenance state assumption in every study.
- Optimising periods on mean cost alone can accept availability dips the
  service cannot tolerate: keep availability as an explicit constraint.
- Exact Runbook objective functions/parameters for Runbook 7/9/13/22/25 internals are
  in the PDFs and their embedded Excel files (shop version), link them
  below; do not reconstruct values from titles.

## Runbooks and examples for reference

- Runbook 5, Système réparable avec rechanges éventuellement partagées [Repairable system with possibly shared spares]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%205.pdf
- Runbook 7, Optimisation de la maintenance préventive [Optimising preventive maintenance]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%207_0.pdf
- Runbook 9, Optimisation de la maintenance d'un système électrique [Optimising maintenance of an electrical system]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%209_0.pdf
- Runbook 13, Optimisation d'un stock de rechange [Optimising a spare-parts stock]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2013.pdf
- Runbook 22, Modélisation et optimisation de la maintenance d'un matériel réparable [Modelling and optimising maintenance of repairable equipment]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2022.pdf
- Runbook 25, Maintenance préventive et corrective d'un matériel soumis à usure [Preventive and corrective maintenance of equipment subject to wear]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2025.pdf
- Runbook 37, Remplacement de matériels non réparables [Replacement of non-repairable items]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2037.pdf
- Runbook 55, Disponibilité opérationnelle et optimisation de la maintenance [Operational availability and maintenance optimisation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2055.pdf
- Runbook 69, Disponibilité opérationnelle par formules analytiques [Operational availability by analytic formulas]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2069_0.pdf
- Runbook 72, Maintien en Condition Opérationnelle (MCO) [Maintaining operational condition (MCO)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2072.pdf

## Concept references

Background reading (Wikipedia): [Predictive maintenance](https://en.wikipedia.org/wiki/Predictive_maintenance), [Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering), [Markov chain](https://en.wikipedia.org/wiki/Markov_chain).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
