<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# CAB Designer Suite: use cases and how-tos

These task guides explain, for a concrete design case, **which [CAB Designer](https://cabinnovation.com/node/391)
tool to use and what to do**, step by step. They sit above the skills: a
guide picks and sequences the tools; the linked `scope: tool` skill in
`.agents/skills/` is the executable reference for each tool's menus, tables and
defined names, and grounding rules live in `AGENTS.md`.

Every behaviour below is grounded in the manuals and downloads page listed
in `the CAB Innovation product and downloads pages`. Where a case is composed from separately documented
patterns, the guide says so; where the sources give only a slide-level claim,
the guide says that too instead of inventing detail.

## Choose a guide by your design case

| Your case | Start here | Tools used |
| --- | --- | --- |
| Design an aircraft/drone: shape a profile, search dimensions for range or performance | [Designing a drone](designing-a-drone.md) | Optimisation, Monte Carlo simulation, coupling, external interface (Xfoil pattern) |
| Simulate a satellite constellation: deployment, replenishment, availability over a mission | [Simulating a constellation](simulating-a-constellation.md) | External interface to GRIF/MOCA-RP (`Result_value`), or Petricab multi-plane generator |
| Plan a project/test campaign: choose test sequences, or plan stocks and execution under uncertainty | [Planning a project and its tests](planning-a-project.md) | Simulation, optimisation–simulation coupling, Petricab production-line pattern |
| Assess a system's reliability/safety: failure combinations, repairable architectures, dynamic logistics | [Assessing system reliability](assessing-system-reliability.md) | New Cabtree, New Supercab, Petricab, New Failcab, selection guide |
| Plan a solar plant: concentrator shape, poor-year yield, defect impact on output | [Planning a solar plant](planning-a-solar-plant.md) | Optimisation (Runbook N°18 pattern), simulation/coupling, reliability (Runbook N°66 pattern) |
| Plan a wind farm: turbine count/layout, poor-year yield, maintenance availability | [Planning a wind farm](planning-a-wind-farm.md) | Optimisation, simulation/coupling, external solver pattern, Supercab/Petricab availability |
| Plan next year's market garden: crop areas under random yields/prices, land and water constraints | [Planning a market garden](planning-a-market-garden.md) | Simulation + optimisation coupling (manual §4 stock-plan pattern applied to crops) |
| Optimise maintenance, spares and replacement over a system's life | [Optimising maintenance and spares](optimising-maintenance-and-spares.md) | New Supercab policies, Petricab logistics, optimisation (Runbook 5/7/9/13/22/25/37/55/69/72) |
| Fit reliability laws to test/field data; design accelerated tests | [Fitting reliability and test data](fitting-reliability-and-test-data.md) | Cabmodel MLE/acceleration/Fisher; FIDES Runbook 33, Weibull Runbook 20, test design Runbook 64/71/82 |
| Optimise shapes, trajectories and experiment plans (DOE) | [Designing shapes and experiments](designing-shapes-and-experiments.md) | Cab Designer optimisation (Runbook 73 drone, Runbook 81 wing, Runbook 61/62 DOE) |
| Evaluate production capacity and networked services; compare analytic vs simulation | [Evaluating production and network systems](evaluating-production-and-network-systems.md) | Petricab/Supercab/Cabtree method selection (Runbook 1/2/4/6/11/34/48) |
| Estimate rare quantiles honestly; health monitoring and predictive maintenance | [Quantifying uncertainty and health monitoring](quantifying-uncertainty-and-health-monitoring.md) | Simulation estimators (Runbook 15/17/26), Bayesian (Runbook 14/50/67), degradation monitoring (Runbook 28/31/46) |
| Stress-test a system: accelerated ageing, worst cases, rare extremes, sensitivity tests | [Stress-testing a system](stress-testing-a-system.md) | Cabmodel ALT (Runbook 21/53/64/71/82), worst-case sweeps (Runbook 10), rare events (Runbook 15/17/26), sensitivity testing (Runbook 60) |
| Optimise across domains: chain discipline solvers (aero, propulsion, availability, cost) under one optimiser | [Optimising across domains (MDO)](optimising-across-domains.md) | External interface sequential chaining (NT-CAB-EXT-2026-006: Qprop, XFOIL+AVL, GRIF, Hector) |
| Design the experiment plan itself: mixture/D-optimal designs, sensitivity sequences | [Designing experiment plans (DOE)](designing-experiment-plans.md) | DOE skill (Runbook 61/62/65/60/64: Fisher-determinant criterion, response surfaces) |
| FMECA/FMEA worksheet: component failure modes, effects, criticality/IPR, actions | [FMECA / FMEA analysis](fmeca-fmea-analysis.md) | New Failcab (CEI 812 / MIL-STD-1629A / Automobile formats, Fault database enrichment; Runbook 42/Runbook 3) |
| Degradation and wear: trajectory processes, residual life, battery-like ageing | [Modelling degradation and wear](modelling-degradation-and-wear.md) | Cabmodel degradation branch (Gamma/Wiener/IG/VG, threshold→reliability/MRE; Runbook 44/45/51/53, Bertholon Runbook 24) |
| Fault Tree Analysis: Top Event probability, minimal cut sets, importance factors | [Fault Tree Analysis](fault-tree-analysis.md) | New Cabtree (CEI 61025 gates, MOCUS cut sets, Birnbaum/Fussell-Vesely; Runbook 1/2/48 cross-checks) |
| Markov processes: repairable-system state models, availability over time | [Markov processes](markov-processes.md) | New Supercab (direct/Boolean/Architecture routes; Runbook 30 state grouping, Runbook 68 switching discipline, Runbook 40 EN 61508) |
| Dependability study overall: identify modes, choose method, cross-check, act | [Dependability engineering](dependability-engineering.md) | Umbrella router skill (FMECA → FTA/Markov/Petri/simulation/fitting; Runbook 1/2/48 cross-method discipline) |
| Stochastic Petri nets: timed discrete-event dynamics, queues, resources, spares logistics | [Stochastic Petri nets](stochastic-petri-nets.md) | Petricab (marking/incidence, guards & priorities, business generators; Runbook 4/6/32/34/84) |
| Monte Carlo simulation: output distributions, quantiles, rare-event estimation | [Monte Carlo simulation](monte-carlo-simulation.md) | Cab Designer simulation (RANDOM/SIMULATION_RESULTS; Runbook 15 variance reduction, Runbook 17 Wilks, Runbook 26 extremes, Runbook 85 coupling cost) |

For the full machine-readable routing table (including when *not* to use a
tool), see `TOOL-ROUTING.md` in the repository. For fitting reliability
laws from test data before any of the above, see the `cab-designer-cabmodel`
skill.

## Concept references

Background reading (Wikipedia): [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method), [Genetic algorithm](https://en.wikipedia.org/wiki/Genetic_algorithm), [`Multidisciplinary design optimization`](https://en.wikipedia.org/wiki/Multidisciplinary_design_optimization).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
