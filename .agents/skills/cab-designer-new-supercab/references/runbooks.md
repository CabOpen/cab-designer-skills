<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Runbooks and examples behind the Markov steps (Runbook 30/40/68/69, cf. Runbook 22/25)

Links (fichiers/Runbook%20NN.pdf) in the
[maintenance guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/optimising-maintenance-and-spares.md) and
[reliability guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/assessing-system-reliability.md).

- **Runbook 30 Markov modelling with state grouping**, evaluating architectures
  by Markov modelling and the necessity of grouping equivalent states
  (the practical answer to 2^n state explosion in the Boolean generator):
  lump equivalent states before enlarging the matrix.
- **Runbook 68 Markov modelling approach**, two identical units in active
  redundancy, each with its own repairer (failure rate λ, repair rate μ):
  the canonical small case for `MAT`/`INIT`/`ETAT` direct treatment.
- **Runbook 40 EN 61508 architectures**, evaluating the architectures proposed
  in IEC 61508 by Markov modelling, with their characteristics and
  operating assumptions made explicit.
- **Runbook 69 operational availability by analytic formulas**, conservative
  rough evaluation of operational availability from closed formulas: run
  this before (and cross-check it against) the full Markov/Petri model.
- **Runbook 22/Runbook 25 maintenance modelling**, post-maintenance state conventions
  ("as good as new" vs degraded restoration) that must be chosen explicitly
  in the state graph; see the maintenance guide.
