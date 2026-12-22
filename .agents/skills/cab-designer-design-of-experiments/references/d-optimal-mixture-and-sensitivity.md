<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# D-optimal, mixture and sensitivity designs in the runbooks

Runbook PDFs: https://cabinnovation.com/sites/default/files/fichiers/TP%20NN.pdf
(`_0` variants as named). Worked guide:
https://github.com/CabOpen/cab-designer-skills/blob/main/guides/designing-experiment-plans.md

## Runbook 61: Les plans d'expériences (design of experiments, general method)

Objective: show the contribution of a global optimisation tool to the
*planning then resolution* of experiment designs. This is the curriculum
Runbook 62/65 apply.

## Runbook 62: Mixture design (fuel)

New fuel from 3 constituents in unknown proportions (X2, X3, X4) plus
temperature X1 (20–50 °C). Mixture constraints include forbidden
high/low tenors (safety), relational constraints (constant ratio
X2/X4 ∈ [0.5, 1.5], constant sum X3+X4 ≤ 0.8 in the extracted table) and
Σ proportions = 100 %. Budget ≈ 10 experiments ⇒ linear model limited to
≈10 parameters: 4 factors degree 2 with cross terms, no intercept
(4 + C(4,2) = 10). Steps: choose model + draw constraints graphically →
D-optimal planning (maximise det of Fisher information matrix = inverse
covariance matrix, minimising estimator variance) → exploit results to
find optimal conditions. Pure-product points are the triangle vertices in
the graphical representation.

## Runbook 65: Explosive formulation by DOE

Seek efficacy/safety compromise. 12 experiments, 4 coded factors in
[−1, 1] (`X = (2x − max − min)/(max − min)`): X1 HMX/NTO proportion,
X2 wax proportion, X3 aluminium proportion, X4 TNT→TNMA substitution
(the Runbook table lists X3 twice; second is X4 by context). Responses:
detonation velocity D and sensitivity criterion CS. Fit degree-2
polynomial response surfaces (cross terms per Runbook text), then optimise the
compromise. The Runbook takes its example from a referenced article, cite the
Runbook, not reconstructed data.

## Runbook 60: Sensitivity testing (one-shot pyrotechnics)

Items destroyed on use: test procedures estimate reliability-law
parameters (threshold location/spread) from sensitivity tests. Method:
Neyer's D-optimal approach, improved with a global optimisation tool
(Runbook 60 objective). A version 2 with Bayesian treatment exists
(`Runbook 60 V2.pdf`).

## Runbook 64: D-optimal accelerated-test planning (wear)

Optimise accelerated reliability test planning (temperature + fatigue) by
D-optimality and the "Caboum" method: 2-parameter Weibull reliability
coupled to Arrhenius (temperature) and Basquin (vibration); goal is
better precision or fewer tests. Maximise the model likelihood of the
planned observables (densities for exact failures, probabilities for
censored), the planning criterion computed in the workbook.

## Boundary with neighbouring skills

- Product/formulation optimisation after fitting → cab-designer-optimisation.
- Fitting failure/degradation laws from existing data → cab-designer-cabmodel.
- Planning accelerated campaigns at programme level → see the
  [stress-testing guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/stress-testing-a-system.md)
  (Runbook 71/82) and [fitting guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/fitting-reliability-and-test-data.md).
