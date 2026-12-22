<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Designing experiment plans (DOE): choose the tests before running them

## Problem and when to use it

Experiments are expensive; a badly placed test matrix wastes the budget on
uninformative runs. [Cab Designer](https://cabinnovation.com/node/391)'s contribution, the subject of Runbook 61, is
using global optimisation to *plan* the experiments (which factor
combinations, how many runs) and then to exploit the results. The
executable skill is `cab-designer-design-of-experiments`; this guide walks
the documented cases. Concept background:
[Design of experiments](https://en.wikipedia.org/wiki/Design_of_experiments),
[Sensitivity analysis](https://en.wikipedia.org/wiki/Sensitivity_analysis)
(Wikipedia).

## The pattern (Runbook 61/62)

1. **Model and budget first.** Choose the response model form and count
   its parameters against the affordable runs. Runbook 62's discipline: with
   ~10 experiments affordable, the model has ~10 parameters, a
   4-factor degree-2 linear model with cross terms and no intercept
   (4 + C(4,2) = 10) for its mixture.
2. **Draw the domain.** Runbook 62 step 1 represents constraints graphically:
   factor bounds, forbidden mixture tenors (safety), relational
   constraints (constant ratios/sums from chemistry), Σ proportions = 100 %.
   Pure products sit at the triangle vertices.
3. **Optimise the plan (D-optimality).** The design matrix is the decision
   vector; maximise the determinant of the Fisher information matrix
   (= inverse covariance matrix), minimising estimator variance (Runbook 62
   step 2). Domain constraints enter as `RESULT` inequalities; the
   criterion is computed in the workbook from the design matrix.
4. **Run, fit, then optimise conditions.** Runbook 62 step 3 finds optimal
   conditions from the experiment results via the fitted model. That
   second optimisation, the product/formulation itself, is ordinary
   Cab Designer optimisation (`cab-designer-optimisation`).

## Worked patterns

- **Mixture formulation (Runbook 62, fuel):** 3 constituents + temperature
  (20–50 °C); safety tenors and ratio/sum constraints shape a triangular
  domain; ~10 D-optimal runs support the 10-parameter model.
- **Formulation compromise (Runbook 65, explosive):** 12 experiments over
  4 coded factors in [−1, 1] (HMX/NTO, wax, aluminium, TNMA-for-TNT
  substitution); two responses, detonation velocity D and sensitivity
  criterion CS, each fitted by degree-2 polynomials, then the
  efficacy/safety compromise is optimised. Multi-response DOE ends in a
  trade-off decision, not a single optimum.
- **Sensitivity testing (Runbook 60, one-shot pyrotechnics):** items are
  destroyed by functioning, so the plan *is* the stimulus sequence:
  Neyer's D-optimal method, improved with global optimisation, estimates
  the threshold law's parameters from the fewest informative stimuli.
  (A Bayesian-treatment Runbook 60 v2 exists.)
- **Accelerated-test planning (Runbook 64):** D-optimal planning (Caboum method)
  for temperature + fatigue tests; Weibull-2P reliability coupled to
  Arrhenius and Basquin laws; maximise the planned-observables likelihood
  to gain precision or cut test count. See also
  [Stress-testing a system](stress-testing-a-system.md).

## Pitfalls and abstention

- Parameters ≥ runs, or a near-singular design matrix, and the D-criterion
  collapses, shrink the model (Runbook 62's counting discipline) before
  optimising anything.
- Safety/domain constraints are not decorations: dropping Runbook 62's forbidden
  tenors produces an unexecutable (or unsafe) plan with a prettier
  determinant.
- No DOE wizard/factorial catalogue is documented in the manuals: the
  design criterion is computed in your workbook (operator's model matrix);
  TODO / Unverified in source for any built-in generator.
- Never extrapolate fitted response surfaces outside the designed domain
  without flagging it (Runbook 65's compromise is searched *inside* the cube).

## Runbooks and examples for reference

- Runbook 60, Sensibilité et fiabilité des systèmes pyrotechniques [Sensitivity and reliability of pyrotechnic systems]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2060_0.pdf
  (Bayesian v2: https://cabinnovation.com/sites/default/files/fichiers/TP%2060%20V2.pdf)
- Runbook 61, Les plans d'expériences [Design of experiments]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2061.pdf
- Runbook 62, Plan d'expériences relatif à un mélange [Design of experiments for a mixture]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2062.pdf
- Runbook 64, Planification optimale d'essais accélérés (usure) [Optimal planning of accelerated tests (wear)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2064.pdf
- Runbook 65, Formulation d'un explosif par plan d'expérience [Formulating an explosive by experimental design]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2065_0.pdf

## Concept references

Background reading (Wikipedia): [Design of experiments](https://en.wikipedia.org/wiki/Design_of_experiments), [Sensitivity analysis](https://en.wikipedia.org/wiki/Sensitivity_analysis).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
