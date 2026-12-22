<!--
SPDX-License-Identifier: Apache-2.0
-->
# Stress-testing a system: accelerated tests, worst cases and extreme events

## Problem and when to use it

You want to learn how a system behaves *at its limits*, by accelerating
ageing, sweeping parameters to their corners, simulating rare extremes, or
running sensitivity (step-stress) tests on items destroyed by use. No single
[CAB Designer](https://cabinnovation.com/node/391) feature is named “stress testing” in the sources; this guide
composes the documented patterns that do exactly that job. Pick the route
by what you can actually apply to the system:

| What you can do | Route | Tools/skills |
| --- | --- | --- |
| Apply aggravated environments (temperature, vibration, humidity…) and measure failures/degradation | 1. Accelerated life testing | Cabmodel; test-design runbooks |
| Sweep parameters/combinations in the model to find worst cases | 2. Worst-case & sensitivity sweeps | Optimisation, Assessment/Curve, DOE |
| Simulate extremes that are too rare/expensive to wait for | 3. Rare-event & tail estimation | Simulation, coupling |
| Test items that are destroyed by functioning (single-shot) | 4. Sensitivity testing | Optimisation (D-optimal design) |
| Enumerate stressors and degraded modes systematically | 5. Scenario stress via dependability models | Failcab guide words; Petricab/Supercab scenarios |

Start from the [guide index](index.md); fitting machinery is detailed in
[Fitting reliability and test data](fitting-reliability-and-test-data.md).

## Route 1: Accelerated life/stress testing (ALT)

Principle (Cabmodel manual §1.1): run controlled, aggravated conditions so
failure mechanisms appear sooner, then convert observed durations to
reference-use conditions through physical acceleration laws (Arrhenius,
Norris-Landzberg, Peck, Basquin, Eyring, Coffin-Manson, Cabmodel §1.3;
FIDES Cox form in Runbook 33). Runbook 21 teaches the Standard Accelerated Life
(SVA) model against the Cox model (Runbook 19/Runbook 33 family) on a 70 °C test of
21 items (18 failures, 3 suspensions in its worked data).

1. Choose stress covariates from the failure physics (Runbook 53's example: a
   mechatronic measuring equipment degrading to a 20 000 tolerance level,
   driven by temperature and vibration; nominal 20 °C / 2 Grms, qualified
   to 90 °C / 12 Grms, those are *its* numbers, not limits to copy).
2. *Plan* the test before running it: Runbook 64 optimises accelerated-test
   planning (temperature + fatigue) by D-optimality, reliability as a
   2-parameter Weibull each coupled to Arrhenius (temperature) and Basquin
   (vibration), improving result precision or cutting test count; the
   “Caboum” method is the Runbook's planning approach. Runbook 53 builds the
   accelerated plan for degradation-measured equipment specifically.
3. Run the campaign lean: Runbook 71 implements and optimises an accelerated
   reliability campaign (cost reduction for electronics presumed not
   wear-dominated; its framing is a mission-capability demonstration, not
   a success-probability evaluation, read it before quoting one).
   Runbook 82 optimises the sizing of a reliability test itself.
4. Fit with Cabmodel (`Fitting` branch): exact/censored durations
   (right/left/interval), degradation trajectories where measured;
   read AIC/BIC, B10/B50/MTTF at reference conditions, Fisher intervals.
   Runbook 39 examines an apparent contradiction in acceleration factors for
   normal/lognormal laws, verify factor definitions before extrapolating.

Exit condition: a law *at use conditions*, with acceleration laws named,
stresses actually applied recorded, and intervals, plus the test plan
(D-optimality basis) that produced the data.

## Route 2: Worst-case and sensitivity sweeps in the model

1. Runbook 10 (worst-case analysis of a magnetoresistive sensor) is the
   template: establish the output function over the parameter ranges and
   bound the precision in the worst corner before optimising anything.
2. In Cab Designer: use *Assessment* for single configurations and
   *2D/3D Curve* for the performance function vs one/two real/integer
   parameters (optimisation skill area §5.1–5.2); use DOE planning
   (Runbook 61/62, D-optimal designs) to place sweep points economically.
3. For schedules/plans, Runbook 47's pattern makes robustness explicit:
   deterministic optimum first, then simulate duration bands
   (−10 %/+20 % style, per project risk analysis), then couple to find a
   schedule robust to those hazards.

## Route 3: Rare and extreme events in simulation

1. Declare the stressed/rare quantities as `SIMULATION_RESULTS` outputs:
   probability below/above a threshold, extreme quantile. Plain Monte
   Carlo (simulation skill) is the baseline estimator.
2. When the event is rare, Runbook 15's variance reduction (stratified and
   importance sampling, concentrating draws where the action is,
   reweighted) tightens intervals and shortens runs; it benchmarks the
   techniques against analytic results (resistance/stress, voting
   reliability, 1-out-of-2 availability) and states limitations.
3. For tails beyond your sample, Runbook 26 (extreme-value theory) models the
   tail from scarce observations; Runbook 17 (Wilks, bootstrap) bounds output
   quantiles distribution-free. State estimator and sample basis with
   every extreme figure.
4. To *design against* the extreme, couple optimisation to the quantile or
   threshold-exceedance statistic directly (coupling skill).

## Route 4: Sensitivity (step-stress) testing of one-shot items

Runbook 60 treats pyrotechnic (single-shot, destroyed on use) systems:
estimate the reliability-law parameters (threshold location/spread) from
sensitivity tests, improving Neyer's D-optimal method with a global
optimisation tool. The transferable pattern: encode stimulus levels as
decision variables, criterion = D-optimality/information of the planned
test series, optimise the sequence of levels with Cab Designer
optimisation, then fit the response law (Cabmodel branch as appropriate).
A Bayesian-treatment version of Runbook 60 also exists (linked below).

## Route 5: Stress scenarios at system level

1. Enumerate stressors with New Failcab's guided APR (5 guide words,
   notably degraded functioning and *sensitivity to the environment*):
   the worksheet question “is the system vulnerable to gel, vibration,
   humidity, lightning…?” becomes your scenario list.
2. Replay each scenario in the dynamic model: Petricab (loss of repairer,
   spares depletion, buffer saturation, token/guard scenarios) or
   Supercab (degraded rates, standby disabled). Compare mean availability
   and cost counters vs the unstressed baseline; keep point-in-time vs
   horizon-mean availability straight (see the reliability guide).

## Pitfalls and abstention

- Acceleration only helps while the *same* mechanism dominates: extreme
  stress that introduces new physics invalidates extrapolation, the
  fitted law's validity range is the tested range (Runbook 21/39 cautions).
- Variance-reduction and EVT numbers are only as good as their estimator
  assumptions; benchmark against analytic/plain-Monte Carlo where possible
  (Runbook 15's own method).
- “Worst case” from a 2D curve is conditional on everything else held
  fixed, say so; multi-parameter corners need DOE/coupling, not sweeps.
- Exact Runbook 60 Neyer/Caboum formulations and Runbook 82 sizing rules are in the
  PDFs; this guide cites their objectives/methods, not reconstructed
  formulae (TODO / Unverified in source for the formulae themselves).

## Runbooks and examples for reference

- Runbook 10, Analyse pire cas d'un capteur magnétique [Worst-case analysis of a magnetic sensor]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2010_0.pdf
- Runbook 15, Réduction de variance [Variance reduction]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2015.pdf
- Runbook 17, Estimation d'un quantile (Wilks, bootstrap) [Estimating a quantile (Wilks, bootstrap)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2017.pdf
- Runbook 21, Les essais accélérés [Accelerated tests]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2021.pdf
- Runbook 26, Théorie des valeurs extrêmes [Extreme-value theory]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2026.pdf
- Runbook 47, Ordonnancement robuste [Robust scheduling]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2047.pdf
- Runbook 53, Plan d'essai accéléré sous dégradation [Accelerated test plan under degradation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2053.pdf
- Runbook 60, Sensibilité et fiabilité des systèmes pyrotechniques [Sensitivity and reliability of pyrotechnic systems]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2060_0.pdf
  (Bayesian v2: https://cabinnovation.com/sites/default/files/fichiers/TP%2060%20V2.pdf)
- Runbook 64, Planification optimale d'essais accélérés (usure) [Optimal planning of accelerated tests (wear)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2064.pdf
- Runbook 71, Campagne d'essais accélérés de fiabilité [Accelerated reliability test campaign]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2071.pdf
- Runbook 82, Optimisation du dimensionnement d'un essai de fiabilité [Optimising the sizing of a reliability test]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2082_0.pdf

## Concept references

Background reading (Wikipedia): [Accelerated life testing](https://en.wikipedia.org/wiki/Accelerated_life_testing), [Sensitivity analysis](https://en.wikipedia.org/wiki/Sensitivity_analysis), [Extreme value theory](https://en.wikipedia.org/wiki/Extreme_value_theory), [Importance sampling](https://en.wikipedia.org/wiki/Importance_sampling).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
