<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Runbooks and examples behind the fitting steps (Runbook 12/19/20/21/24/29/33/36/39/41/43–45/50–51/53/63–64/70–71/82–83)

URLs: https://cabinnovation.com/sites/default/files/fichiers/TP%20NN.pdf
(`_0` suffix where the catalogue file carries it; see the
[fitting guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/fitting-reliability-and-test-data.md) for the
linked list). Extracted texts live locally in locally downloaded Runbook PDFs (kept outside the repository).

- **Runbook 20 Weibull**, characteristics and adjustment techniques; the
  reference behind Weibull 2P/3P fitting choices.
- **Runbook 19 mechanical fitting**, model adjustment from test/field data.
- **Runbook 21 accelerated tests**, Standard Accelerated Life model; with
  **Runbook 39**, acceleration-factor definitions for normal/lognormal laws are
  checked for an apparent contradiction, verify the factor definition
  before extrapolating.
- **Runbook 33 FIDES adjustment**, Cox-type physical failure-rate model
  `λ = λ₀·exp(ΣβᵢXᵢ)`; five contributors (temperature, thermal cycling,
  humidity, vibration, electrical stress); Arrhenius / Norris-Landzberg /
  Peck / Basquin / Eyring factors; feasibility shown by simulating
  heterogeneous-condition data and recovering parameters by global
  adjustment.
- **Runbook 36 heterogeneous REX / Runbook 29 multiple degradations / Runbook 50 Bayesian REX**
, field data under non-uniform conditions, stated limits of Bayesian
  exploitation.
- **Runbook 41 Fisher interval**, confidence interval from the Fisher matrix at
  the MLE (the theory behind `INCERTITUDES`); **Runbook 12** reliability
  estimators and intervals generally; **Runbook 54/Runbook 83** reliability estimates
  at a confidence level; **Runbook 63** operational-reliability demonstration
  (forecast and in-service).
- **Runbook 44/Runbook 45 degradation→predictive reliability**, stochastic degradation
  process elaborated as a function of time, transformed into a predictive
  reliability model (offline before use lines in the Runbook objective);
  **Runbook 51** applies it to accumulator/battery reliability; **Runbook 53** builds
  the degradation model for an accelerated-test article and converts it via
  an acceptability threshold; **Runbook 24** Bertholon railway ageing (4-parameter,
  two-phase), equations TODO / Unverified in source (extraction by title).
- **Runbook 64 optimal accelerated-test planning (wear)**, maximise the model
  likelihood of planned observables (densities for exact data,
  probabilities for censored); **Runbook 71** accelerated campaign implementation
  and optimisation (mission-capability demonstration framing); **Runbook 82**
  reliability-test sizing optimisation; **Runbook 43** test-procedure optimisation.
- **Runbook 70 electronic-component wear**, taking wear into reliability
  estimates for electronics (the physics behind choosing 3-parameter
  Weibull / degradation over constant-rate exponentials).
