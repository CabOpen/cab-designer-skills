<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Planning a solar plant: concentrator design, yield uncertainty and generator reliability

## Problem and when to use it

You are sizing a solar installation, concentrator geometry, array layout,
storage/dispatch size, and must defend three numbers: how much energy it
captures, what it produces in a poor year, and whether defects or failures
can sink the output. CAB documentation covers all three steps separately:

- CAB Energie (created 2010) develops solar-concentration devices, four
  patents on thermal and photovoltaic energy, autonomous solar street lamps
  (tracking the sun around the mast, alleviating winter shortfall and wind
  load), and lists further systems from solar masts and a **solar power
  plant** to a **solar field compatible with agricultural production**
  (CAB Energie pages, fetched 2026-12-22).
- Practical work **Runbook N°18** optimises the *shape* of a solar concentrator;
  **Runbook N°66** estimates a solar generator's reliability by Monte Carlo.

Tools: `cab-designer-optimisation`, `cab-designer-simulation`,
`cab-designer-optimisation-simulation-coupling`, and for the reliability
step `cab-designer-new-cabtree`/`cab-designer-new-supercab` as the question
dictates. Start from the [guide index](index.md).

## Step 1: Optimise the concentrator geometry (Runbook N°18 pattern)

Runbook 18's concentrator is a reflecting spiral channelling sunlight onto a black
cylindrical tube carrying heat-transfer fluid; the goal is total capture at
maximum concentration ratio with no parasitic outward reflection (Runbook 18 p. 1).

1. Express optimality conditions first (which normal/tangent rules hold in
   each spiral zone, Runbook 18 §§1–2). An Archimedean spiral is shown there to
   be non-optimal near the tube: do not default to it.
2. Parametrize the curve (Runbook 18 §3 family in its coefficients `k_i` and tube
   diameter `d`) and put the coefficients in `DATA` as `Real` variables.
3. Criterion: maximise the spiral's final radius/opening (`Objective`),
   under the slope constraint at checked points, expressed as `RESULT`
   inequality constraints between cells, penalty or barrier handling per
   the optimisation skill.
4. Solve with the hybrid GENCAB/[Cab Designer](https://cabinnovation.com/node/391) optimiser. Runbook 18's reported
   run (80 points) reached `k_1 = 2.49637`, `k_2 = 4.21646`, `k_3 = 0.03027`
   at `d = 10`, `r_max = 28.3` with εmax ≈ 2E-08, that study's numbers, to
   be reproduced only with its workbook, not quoted as a design default.
5. Beyond zone 1, evaluate the spiral point-by-point with the three-point
   conditions as constraints and solve globally by optimisation (Runbook 18 §5);
   a marching (Euler) construction cannot define the whole spiral there.

Exit condition: a shape (coefficients + verified slope/capture constraints)
not merely a best-found number.

## Step 2: Yield under weather uncertainty (simulation, then coupling)

1. In the workbook calculation, express captured energy as a function of
   geometry (Step 1) and of uncertain inputs you model per site/season,
   irradiance, cloudiness, soiling, temperature. Declare those as `RANDOM`
   variables under the documented laws (the operator's calc maps each draw
   into energy; Cab Designer draws and aggregates).
2. `SIMULATION_RESULTS`: average annual energy, standard deviation,
   quantile (e.g. Q90, a poor-year yield), probability of falling below a
   contracted threshold, with graphs.
3. If geometry/storage choices must be robust, couple: re-open for
   optimisation, accept the prompt, optimise the mean with rough-then-fine
   evaluation or the Q90 directly (coupling skill). Quote simulations per
   evaluation with every figure.

Exit condition: mean **and** poor-year (quantile/threshold) yield for the
retained layout, at a stated simulation count.

## Step 3: Defect and failure impact (Runbook N°66 pattern)

Runbook 66 estimates a *non-repairable* generator's reliability by Monte Carlo in
a spreadsheet: 200 strings × 20 cells, series degradation per shorted cell
(1 cell → 96 % string power, 2 → 90 %, more → string lost), blocking diodes
per string, bypass diodes per cell, redundant interconnections. It converts
a production test finding (8 defective diode interconnections) into a defect
probability and simulates delivered power over 16,000 runs, finding mean
0.998 of nominal and `P(power ≤ 95 %) = 0` *for that case*, then discusses
the project decision (launch unrepaired vs cost/schedule/repair risk).

Apply the pattern to your plant:

1. Model constituents and architecture logic in cells (string lost on any
   open-circuit cell; conservative short-circuit on bypass-diode loss,
   Runbook 66's stated conventions, neglect of coupled failures noted there).
2. Estimate defect probability from test/inspection counts
   (`p = defects / at-risk interconnections`, as Runbook 66's 8/(200·20·2)).
3. Simulate delivered power; report the probability of breaching your
   required fraction of nominal, and record the decision rationale.
   For repairable plant (inverters, trackers, cleaning crews), switch
   formalism: New Supercab (rates/markov) or Petricab (queues, spares,
   repairers) via the [reliability guide](assessing-system-reliability.md).

## Agrivoltaics note

"CAB Energie leads" also list a solar field compatible with agricultural
production. Combined layout (panels + cropping) is a *composed* use case
here: Step-1/2 variables gain crop-relevant outputs (shading, land share)
and Step-2 randomness gains rainfall, no combined case is documented in
the sources, so mark any such study's agronomy model as operator-supplied.

## Pitfalls and abstention

- Runbook 18's coefficients and Runbook 66's 0.998 are study outputs under stated
  hypotheses (Runbook 66 neglects coupled component/interconnection failures and
  assumes non-evolving defects per expert statement), never transfer the
  numbers without the hypotheses.
- Exact Runbook 18 parametric formula and slope-constraint expressions are
  garbled in text extraction (equation objects): TODO / Unverified in
  source, transcribe from the Runbook 18 PDF/workbook (`Zone 1.xls`).
- Yield laws must come from your site data/model; the documented laws list
  is the sampling vocabulary, not a solar-resource model.

## Concept references

Background reading (Wikipedia): [Concentrated solar power](https://en.wikipedia.org/wiki/Concentrated_solar_power), [Solar power plant](https://en.wikipedia.org/wiki/Solar_power_plant), [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
