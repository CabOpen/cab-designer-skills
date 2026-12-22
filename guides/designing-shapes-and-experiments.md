<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Optimising shapes, trajectories and experiment plans

## Problem and when to use it

The decision variables are continuous geometry, a trajectory, a mixture or
an experiment design, and the objective is multi-modal enough that local
search stalls. This is [Cab Designer](https://cabinnovation.com/node/391)'s home ground (hybrid GA + simplex; the
GENCAB predecessor in the older runbooks). This guide collects the documented
design-optimisation patterns; the executable workflow is the
`cab-designer-optimisation` skill. Start from the [guide index](index.md).

## Pattern 1: Size a flying machine (Runbook 73 drone, Runbook 81 wing, Runbook 59 blade)

Runbook N°73 sizes a 2.5 kg drone: catapult launch at 15 m/s at sea level, then
longest possible flight at 3 km / 25 m/s carrying 800 g payload. Only six
parameters are optimised, span and mean chord (`Real`), tip profile, root
profile, propeller type and motor type (`Alphanumeric` catalogue choices),
with taper fixed a priori (½) and winglets fitted. The model is split into
mass estimation, aerodynamics, propulsion, and a typical-mission model;
outputs compared are consumption, payload, speed, autonomy and radius of
action. Runbook N°81 (optimal aircraft-wing design) is the same pattern at wing
scale; Runbook N°59 shapes a helicopter rotor blade; the presentation adds the
outcome figure (+30 % elongation/range for the 4 kg Cabiota drone, see the
[drone guide](designing-a-drone.md)).

Steps: build the performance/mission calculation → `DATA` with the few
influential parameters (fix the rest at typical values, explicitly) →
criterion (autonomy/range) with mass/payload constraints in `RESULT` →
optimise → Curve/Assessment around the optimum. Catalogue (`Alphanumeric`)
parameters are how profile/motor/propeller databases enter the search.

## Pattern 2: Shape by coefficient optimisation (Runbook 58, Runbook 18)

Runbook N°58 optimises a 3D-printed motor assembly jointly with additive
manufacturing constraints ("best solutions without constraints" framing in
its objective); Runbook N°18 optimises solar-concentrator spiral coefficients
under slope constraints at checked points (see the
[solar plant guide](planning-a-solar-plant.md)). Shape families get
coefficient variables (`Real`); manufacturing/physics conditions become
inequality constraints at discretised points, never a single aggregated
constraint when the physics is pointwise. Runbook N°10 is the cautionary
companion: worst-case analysis of a magnetoresistive position sensor's
precision, bound the error sources before optimising anything.

## Pattern 3: Trajectory (Runbook 35)

Runbook N°35 chooses the best emergency landing trajectory for an aircraft that
has lost its engines, to reach a runway. Variables are trajectory/path
parameters in the workbook model; criterion and constraints (reach the
runway, energy/height margins) in `RESULT`; hybrid search over a
multi-modal path space. Same workflow as Pattern 1 with path parameters in
`DATA`; feasibility constraints (minimum altitude over obstacles etc.) are
cell inequalities the operator must encode from the scenario.

## Pattern 4: Design of experiments (Runbook 61, Runbook 62, Runbook 65)

Runbook N°61 introduces plans d'expériences (DOE): planning then resolving
experiments with a global optimisation tool. Runbook N°62 treats mixture
designs by maximising the determinant of the Fisher information matrix
(inverse of the estimator covariance matrix), minimising estimator variance
, i.e. the *points* of the experiment are the decision variables.
Runbook N°65 formulates an explosive by experimental design. Workflow:

1. Encode candidate-factor settings as `DATA` variables (continuous factor
   levels `Real`; choice factors by type), the response model in cells.
2. Criterion: D-optimality proxy from the Runbook (determinant of information
   matrix / inverse covariance trace, as your calc computes it), or
   response quality under cost constraints.
3. Optimise the design points; then run the experiments and fit responses
   with Cabmodel-style regression where applicable. The runbooks document the
   optimisation of the plan, not a DOE wizard in the software, the model
   is yours.

## Pattern 5: Climate-scale scenario (Runbook 80)

Runbook N°80 (Earth temperature at end of century) is listed among the runbooks; its
internal model was not extracted in depth for this guide. Treat it as a
pointer that workbook-scale coupled models (here: climate-response
parameters under uncertainty via the simulation skill) follow Patterns 1–2
, TODO / Unverified in source for its variables/criterion; read the PDF
before citing specifics.

Exit condition (all patterns): retained parameter set with criterion value,
every constraint's margin, and the list of parameters deliberately *fixed*
(not optimised) recorded beside the result.

## Pitfalls and abstention

- Fixing influential parameters silently invalidates "optimal": Runbook 73's
  discipline (six optimised, taper/winglets fixed and stated) is the model.
- Pointwise physics (slope, clearance) needs pointwise constraints; one
  aggregate constraint hides local violations.
- DOE criterion choice (D-optimality vs response) changes the design:
  state which Runbook objective you implemented.

## Runbooks and examples for reference

- Runbook N°10, Analyse pire cas d'un capteur magnétique:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2010_0.pdf
- Runbook N°35, Optimisation d'une trajectoire d'atterrissage d'urgence:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2035.pdf
- Runbook N°58, Optimisation d'un ensemble de motorisation imprimé 3D:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2058.pdf
- Runbook N°59, Optimisation de la forme d'une pale de rotor d'hélicoptère:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2059.pdf
- Runbook N°61, Les plans d'expériences:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2061.pdf
- Runbook N°62, Plan d'expériences relatif à un mélange:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2062.pdf
- Runbook N°65, Formulation d'un explosif par plan d'expérience:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2065_0.pdf
- Runbook N°73, Dimensionnement d'un drone:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2073.pdf
- Runbook N°80, Température de la Terre à la fin du siècle:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2080.pdf
- Runbook N°81, Conception optimale d'une aile d'avion:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2081_0.pdf

## Concept references

Background reading (Wikipedia): [Design of experiments](https://en.wikipedia.org/wiki/Design_of_experiments), [Genetic algorithm](https://en.wikipedia.org/wiki/Genetic_algorithm), [Sensitivity analysis](https://en.wikipedia.org/wiki/Sensitivity_analysis).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
