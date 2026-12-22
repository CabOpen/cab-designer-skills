<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Maximum-likelihood adjustment and the Fischer matrix (Manual EN §§1.1, 2.3)

- [Cab Designer](https://cabinnovation.com/node/391) covers "the adjustment of probabilistic models using the
  maximum likelihood method (accelerated reliability or degradation models in
  particular)" (§1.1, p. 4).
- After fitting a probabilistic model by maximum likelihood, "the Fischer
  matrix can be calculated … (`{=Fisher_matrix}`)" (§2.3, p. 9), the
  function spelling `Fisher_matrix` is the manual's, the prose spelling is
  "Fischer"; preserve both where quoted.
- "The Fischer matrix makes it possible to estimate asymptotic confidence
  intervals surrounding the 5 parameters of the probabilistic model, by
  applying the WALD method" (§2.3 example, p. 10). The "5 parameters" belong
  to that worked degradation-model example (wear trajectories of one
  component type, p. 9); it is not a general parameter count.
- The presentation corroborates the capability: adjustment (maximum
  likelihood), higher likelihood than existing tools claimed via the hybrid
  method, confidence intervals from the Fischer matrix (Presentation V.2,
  slide 18). Treat comparative claims as presentation claims, not manual
  specifications.
- Workflow placement: this is an *optimisation* use (the fit maximises a
  likelihood criterion), so it uses the `DATA`/`RESULT`/`Objective` workflow
  of the parent skill with the model parameters as decision variables.
  TODO / Unverified in source: how the likelihood, data series and parameter
  bounds must be laid out in cells beyond the worked example, confirm from
  the "Examples" command workbooks (General menu, p. 9) before prescribing a
  layout.
