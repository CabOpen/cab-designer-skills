<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Estimating rare quantiles and probabilities well (Runbook 15/17/26/52, Runbook 27)

Full links in the [uncertainty guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/quantifying-uncertainty-and-health-monitoring.md).

- **Runbook 15 variance reduction**, stratified and importance sampling to
  tighten Monte Carlo confidence intervals, estimate rare events, shorten
  runs. Benchmarks: resistance/stress mechanics (mR=16, σR=3, mC=8, σC=2)
  vs analytic; 3-computer voting reliability at 4500 h (computer MTTF =
  1000 h); 1-out-of-2 active redundancy availability (MTTF 1000 h,
  MTTR 500 h), with stated limitations. The simulation skill's documented
  mechanism is plain inverse-CDF draws over named laws; variance-reduction
  is an operator estimator technique, no built-in switch is documented
  (TODO / Unverified in source).
- **Runbook 17 quantile estimation**, Wilks' distribution-free method and
  bootstrap for mastering uncertainty on a calculation code's output
  quantile (state sample-size logic beside the quantile).
- **Runbook 26 extreme values**, tail modelling with few observations; estimate
  exceedance probabilities beyond the sampled range (state the tail model).
- **Runbook 52 particles in an encoder**, Monte Carlo applied to an estimation
  of risk on a miscellaneous system (generic pattern example).
- **Runbook 27 decision under uncertainty**, constraints inside random
  environments; couples to the coupling skill's statistic-optimisation.
- **Runbook 2 calculation vs Monte Carlo**, same assemblies (identical elements,
  λ = 1E-3 in the extracted header) evaluated both ways at 1000 h: the
  cross-check discipline belongs in every study report.
- Composed workflow: [stress-testing guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/stress-testing-a-system.md)
  (accelerated tests, worst-case sweeps, rare events, sensitivity tests).
