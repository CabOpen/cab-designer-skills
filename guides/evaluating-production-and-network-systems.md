<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Evaluating production and networked systems: and comparing the methods

## Problem and when to use it

Capacity, availability and service quality of a *system*, a production
line, a flexible workshop, an oil installation, an energy/telecom/transport
network, a water-supply system, where the answer depends on method
(analytic calculation vs Monte Carlo vs Markov vs Petri simulation) as
much as on data. This guide routes by system shape and teaches the
comparison discipline the runbooks insist on. Start from the
[guide index](index.md) and the [reliability guide](assessing-system-reliability.md).

## Step 1: Same problem, several methods (Runbook 1/Runbook 2/Runbook 48)

1. Runbook 1 treats one problem (a water-supply system: reservoir, high-level
   sensors, …) by *comparing* dependability evaluation methods on the same system;
   Runbook 2 compares analytic calculation against Monte Carlo results for
   the same assemblies (reliability at 1000 h); Runbook 48 shows one
   architecture treated by several modelling tools as detail requires.
2. Practical rule: compute the cheap analytic bound first (Runbook 69's
   conservative operational-availability formulas), then simulate
   (Monte Carlo/Petricab) the cases the bound cannot settle, and *report
   the gap* between methods as part of the answer. Agreement within
   tolerance validates both; disagreement localises the modelling error
   (usually independence or repair assumptions).

## Step 2: Production capacity and flexible workshops (Runbook 4/Runbook 6)

1. Runbook 4 evaluates and optimises the capacity of a production means on
   the IMDR/ESRA MINIPLANT test case; Runbook 6 studies a flexible workshop.
   Model stations, buffers and breakdowns as a stochastic Petri net
   (Petricab: places = station states/buffers, transitions = cycle and
   failure/repair laws, guards for blocking) or Markov chains for small
   memoryless systems (Supercab).
2. Outputs: throughput/capacity, mean markings (the bottleneck queue),
   utilisation from mean firings, downtime costs, `Resultats_MC` in
   Petricab. Optimise capacities/buffers only via the documented Cab
   Designer optimisation around the model (or accept manual iteration):
   Petricab evaluates, it does not search.
3. Runbook 32 (automatic generation of recursive simulation models) documents
   generating the simulation model from an architecture description, use
   its discipline (generate, don't hand-build repeatedly) when variants
   multiply.

## Step 3: Field-scale production availability (Runbook 34)

Runbook 34 exploits an oil installation (ARGENO V.2 test case by Fractal
Système and Total): production availability of a field installation with
many producing units. The transferable shape: units fail/repair, crews and
spares are shared, production is the integral of unit states. Model as
Route 3 in the reliability guide (Petricab) or externally via GRIF
coupling (Runbook 84; manual §5.3 pattern with `Result_value`). This is the
closest documented analogue for utility-scale assets (incl. the wind-farm
guide's availability step).

## Step 4: Networked services (Runbook 11)

Runbook 11 evaluates operational reliability of networked systems (energy,
telecommunication, transport): service offered to users, not component
health, is the metric. Steps: define service states (user supplied or not)
over network elements; quantify with Cabtree (service-loss event
combinations) or Supercab architectures (subsystem availabilities composed
by `=EvaluerSystemeGlobal(...)`); report service availability with the
element assumptions listed. Runbook 3 (mechatronic risk analysis + reliability
evaluation: computer commanding a motor from a position sensor) is the
small-scale template combining New Failcab-style risk analysis with
quantification.

Exit condition: capacity/availability figures each labelled with method,
assumptions (independence, repair-as-new, mean vs point availability) and
the analytic-vs-simulation gap where both exist.

## Pitfalls and abstention

- Comparing methods on *different* input data proves nothing (Runbook 1/Runbook 2 use
  the same system/parameters deliberately).
- Runbook 34's ARGENO internals and Runbook 4's MINIPLANT parameters are case data in
  the PDFs/embedded files, cite them from there, not from this summary.
- Mean availability over a horizon (Petricab) vs availability at `t`
  (Markov) vs static probability (fault tree): never substitute silently.

## Runbooks and examples for reference

- Runbook 1, Comparer des méthodes d'évaluation de SdF (alimentation en eau) [Comparing dependability assessment methods (water supply)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%201.pdf
- Runbook 2, Calcul vs simulation de Monte-Carlo [Calculation versus Monte Carlo simulation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%202_0.pdf
- Runbook 3, Analyse de risques et fiabilité d'un système mécatronique [Risk analysis and reliability of a mechatronic system]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%203.pdf
- Runbook 4, Évaluation et optimisation de la capacité d'un moyen de production (MINIPLANT) [Evaluating and optimising the capacity of a production means (MINIPLANT)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%204.pdf
- Runbook 6, Étude d'un atelier flexible [Study of a flexible workshop]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%206_0.pdf
- Runbook 11, Fiabilité opérationnelle de systèmes en réseaux [Operational reliability of networked systems]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2011.pdf
- Runbook 32, Génération automatique de modèles de simulation récursive [Automatic generation of recursive simulation models]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2032.pdf
- Runbook 34, Exploitation d'une installation pétrolière (ARGENO V.2) [Operating an oil installation (ARGENO V.2)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2034.pdf
- Runbook 48, Évaluation d'une architecture (plusieurs outils) [Evaluating an architecture (several tools)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2048.pdf
- Runbook 84, Couplage de [Cab Designer](https://cabinnovation.com/node/391) avec GRIF [Coupling Cab Designer with GRIF]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2084.pdf

## Concept references

Background reading (Wikipedia): [Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering), [Petri net](https://en.wikipedia.org/wiki/Petri_net), [Markov chain](https://en.wikipedia.org/wiki/Markov_chain), [Systems engineering](https://en.wikipedia.org/wiki/Systems_engineering).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
