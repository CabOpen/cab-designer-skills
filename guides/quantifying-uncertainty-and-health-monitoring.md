<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Quantifying uncertainty well: and monitoring health to maintain predictively

## Problem and when to use it

Two disciplines that decide whether simulation numbers deserve belief:
(1) estimating rare quantiles/probabilities efficiently and honestly;
(2) watching degradation in service and intervening before failure
(predictive maintenance / health monitoring). The runbooks below are the
documented curriculum; tools are [Cab Designer](https://cabinnovation.com/node/391) simulation/coupling,
Cabmodel degradation fitting, and the dependability evaluators. Start from the
[guide index](index.md).

## Part 1: Precise Monte Carlo (Runbook 15/17/26/52)

1. **Variance reduction** (Runbook 15): stratified sampling and importance
   sampling concentrate effort on the domain of interest, reweighted by
   total probability, for rare-event probabilities and shorter runs.
   Runbook 15 benchmarks it on resistance/stress mechanics (mR=16, σR=3 /
   mC=8, σC=2) and a 3-computer voting system, and for 1-out-of-2 active
   redundancy (MTTF 1000 h, MTTR 500 h), stating limitations for the general
   case. The Cab Designer skills document plain Monte Carlo draws; treat
   variance-reduction schemes as operator-model techniques whose estimator
   must be documented, the manual does not prescribe a built-in switch:
   TODO / Unverified in source for any built-in variance-reduction option.
2. **Quantile estimation** (Runbook 17): Wilks' method (distribution-free
   tolerance bounds from order statistics) and bootstrap, for mastering
   uncertainty on a calculation code's output quantile. Report the sample
   size logic with the quantile.
3. **Tails** (Runbook 26): extreme-value theory models a distribution tail
   with few observations and estimates exceedance probabilities, for
   events your Monte Carlo barely samples. Use beside, not instead of,
   direct simulation; state the fitted tail model.
4. Runbook 52 (particles in an encoder) shows Monte Carlo applied to a
   miscellaneous risk-estimation problem, the generic pattern transfer.
5. Runbook 27 (decision under uncertainty) frames constraint handling inside
   random environments, the coupling guide's home ground (optimise the
   statistic, keep constraints explicit).

## Part 2: Bayesian and interval estimates (Runbook 14/50/54/67)

1. Runbook 14 estimates new-equipment reliability minimising test numbers at
   constant failure rate (exponential) via Bayesian estimation; Runbook 50
   exploits field-return durations by Bayesian methods *and states their
   limits*; Runbook 54 estimates a confidence interval directly.
2. Runbook 67 introduces Bayesian networks for dependability, belief propagation over
   causal graphs where faults/diagnosis flow both ways. No Bayesian-network
   feature is documented in the Cab Designer manuals supplied: use Runbook 67 as
   methodology reference, TODO / Unverified in source for software support.
3. Frequentist anchor: Cabmodel's Fisher intervals (see
   [fitting guide](fitting-reliability-and-test-data.md) Step 4), quote
   prior choice explicitly whenever a Bayesian figure appears.

## Part 3: Health monitoring and predictive maintenance (Runbook 28/31/46, Runbook 24)

1. Runbook 28 frames control of a random process: maintenance of a partially
   observable system under a monitoring model. Runbook 46 (satellite-operator
   health monitoring) extends predictive maintenance to replacement-programme
   execution. Runbook 31 applies the Cox proportional-hazards model (cf. Runbook 33's
   Cox-type FIDES form) to optimise intervention timing from covariates.
2. Practical loop with Cabmodel: fit degradation trajectories (Gamma/
   Wiener/inverse-Gaussian/variance-Gamma, §1.2.2 of its manual) → threshold
   crossing gives residual life (MRE) per unit → schedule interventions by
   optimising periods under availability/cost constraints (see
   [maintenance guide](optimising-maintenance-and-spares.md)) → refit as
   monitoring data accrues (online updating is the Runbook 44 objective's
   "hors ligne / en ligne" distinction).
3. Runbook 24 documents the Bertholon four-parameter two-phase ageing model
   used in railways, a domain model to encode in your workbook/Cabmodel
   comparison, TODO / Unverified in source for its equations here.
4. Runbook 60 (sensitivity test & reliability of pyrotechnic systems, incl. a
   Bayesian-treatment v2) is the extreme-environment companion: sensitivity
   testing where each test may destroy the article.

Exit condition: every quoted probability/quantile with its estimator
(plain/variance-reduced/Wilks/bootstrap/EVT/Bayesian prior), sample basis
and interval; every maintenance recommendation tied to a fitted degradation
model and threshold.

## Pitfalls and abstention

- Variance reduction and EVT change the estimator, not the physics: an
  importance-sampling bias or wrong tail model invalidates the tail number
  silently, benchmark against analytic results as Runbook 15 does.
- Bayesian numbers without stated priors are not comparable (Runbook 50's limits).
- Health-monitoring models fitted offline must be revalidated online
  (Runbook 44/46); do not extrapolate a degradation law past its observed range
  without flagging it.

## Runbooks and examples for reference

- Runbook 14, Estimation Bayésienne [Bayesian estimation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2014.pdf
- Runbook 15, Réduction de variance [Variance reduction]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2015.pdf
- Runbook 17, Estimation d'un quantile (Wilks, bootstrap) [Estimating a quantile (Wilks, bootstrap)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2017.pdf
- Runbook 24, Modèle de Bertholon et vieillissement 3 phases [Bertholon model and three-phase ageing]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2024.pdf
- Runbook 26, Théorie des valeurs extrêmes [Extreme-value theory]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2026.pdf
- Runbook 27, Prise de décision dans l'incertain [Decision-making under uncertainty]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2027.pdf
- Runbook 28, Maintenance prédictive (health monitoring) [Predictive maintenance (health monitoring)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2028.pdf
- Runbook 31, Modèle de Cox et maintenance prédictive [Cox model and predictive maintenance]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2031.pdf
- Runbook 46, « Health monitoring » chez un opérateur de satellites [Health monitoring at a satellite operator]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2046.pdf
- Runbook 50, Exploitation d'un REX par méthodes bayésiennes [Exploiting field-return data by Bayesian methods]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2050.pdf
- Runbook 52, Particules dans un codeur (Monte Carlo) [Particles in an encoder (Monte Carlo)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2052.pdf
- Runbook 54, Estimation d'un intervalle de confiance [Estimating a confidence interval]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2054.pdf
- Runbook 60, Sensibilité et fiabilité des systèmes pyrotechniques [Sensitivity and reliability of pyrotechnic systems]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2060_0.pdf
- Runbook 67, Réseaux Bayésiens [Bayesian networks]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2067.pdf

## Concept references

Background reading (Wikipedia): [Importance sampling](https://en.wikipedia.org/wiki/Importance_sampling), [Stratified sampling](https://en.wikipedia.org/wiki/Stratified_sampling), [Extreme value theory](https://en.wikipedia.org/wiki/Extreme_value_theory), [Bayesian network](https://en.wikipedia.org/wiki/Bayesian_network), [Predictive maintenance](https://en.wikipedia.org/wiki/Predictive_maintenance).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
