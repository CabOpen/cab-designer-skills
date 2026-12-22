<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Runbooks and examples behind the dynamic simulations (Runbook 4/6/32/34, Runbook 84 pattern)

Links in the [production-systems guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/evaluating-production-and-network-systems.md).

- **Runbook 4 MINIPLANT production-capacity evaluation/optimisation**, IMDR/ESRA
  test case for production-system capacity: stations, buffers, breakdowns
  as the capacity question (evaluate with Petricab `Resultats_MC`:
  throughput proxies via firings, queues via mean markings).
- **Runbook 6 flexible workshop**, workshop-scale discrete-event study; same
  formalism as the production-line generator (Annexe B.3).
- **Runbook 34 ARGENO V.2 oil installation**, production availability of a field
  installation (Total/Fractal Système test case): many producing units,
  shared resources, the Petricab/GRIF shape for field assets.
- **Runbook 32 automatic recursive simulation-model generation**, generating
  simulation models from architecture descriptions rather than hand-building
  each variant; use its discipline when duplicating plans/subsystems
  (`Dupliquer K Plans` is the in-tool instance).
- **Runbook 84 [Cab Designer](https://cabinnovation.com/node/391)–GRIF coupling**, the external-application pattern
  (manual §5.3 / `Result_value`) at optimisation scale; Petricab is the
  native alternative when GRIF is unavailable.
