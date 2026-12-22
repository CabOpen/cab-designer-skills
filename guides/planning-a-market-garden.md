<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Planning a market garden for next year: cropping plan under weather and price uncertainty

## Problem and when to use it

You run a market garden (small-scale vegetable production for direct sale)
and must commit next year's plan before you know the weather, yields or
prices: how much of each crop, on which beds, with what labour, water and
cash constraints, maximising expected income without courting a loss year.
This is a documented CAB case, not just an analogy: the MDO technical note
(NT-CAB-EXT-2026-006, §6) couples [Cab Designer](https://cabinnovation.com/node/391) to the Hector/Ouvretaferme
farm-management platform for exactly this problem, 1 ha (8,500 m² open
field, 1,500 m² under cover), 8 crops, 2,400 h labour ceiling, solanaceae
rotation ≤ 30 %, solved as deterministic optimisation, then Monte Carlo
simulation (10,000 draws), then robust coupled optimisation of expected
margin. The mapping below (from the manual's §4 stock example) is how that
case is structured; results quoted in the pitfalls note are its reported
figures.

Manual pattern (§4, pp. 15–16): optimise a stock of **three product types**
whose **procurement cost and selling price are random variables** under
different laws; criterion = **expected profit**; stock quantities carry
**two constraints**; coupling asks for simulations per evaluation, with an
optimised rough-then-fine mode on a mean criterion.

| Manual example | Your market garden |
| --- | --- |
| 3 stocked product types | your crop list (e.g. tomatoes, salad, roots, your choice) |
| random procurement cost | random input/labour cost per crop (seed, fertiliser, casual labour) |
| random selling price | random price per crop (market/direct-sale prices) |
| stock quantities | area per crop (beds or m²), or planting counts |
| 2 constraints on quantities | land area total; irrigation water quota (or labour-hours cap) |
| expected profit criterion | expected gross margin over the season |
| simulations per evaluation | weather/yield/price scenarios per candidate plan |

Tools: `cab-designer-simulation`, `cab-designer-optimisation` and
`cab-designer-optimisation-simulation-coupling`. Start from the
[guide index](index.md).

## Step 1: Build the season calculation (your agronomy, in cells)

1. For each crop: expected yield per bed, input costs, labour hours, water
   need, as workbook cells/formulas (operator data; the suite supplies no
   agronomic model). Profit of a plan = Σ area × (yield × price − costs),
   with waste/spoilage terms if you model them.
2. Sanity-check one hand-made plan: enter areas, read profit, margins and
   constraint use. An optimiser cannot rescue a wrong season model.

## Step 2: Declare the uncertainty (simulation skill)

1. `RANDOM` variables: per-crop yield factor (weather-driven), selling
   price, and input cost where it varies, each under a named law via
   *Variables* (choose by your data; the Help button gives each law's
   parameter convention: e.g. `Triangular` min/probable/max for yields and
   prices from your records, `Normal`/`Lognormal` where justified).
2. `SIMULATION_RESULTS`: profit **Average**, `Standard deviation`,
   a **Quantile** (e.g. a poor-year profit), and `<` threshold probability
   at break-even (loss probability). Keep graphs for the profit
   distribution.
3. Run a first simulation on the hand-made plan: you now see its loss
   probability and poor-year income, the baseline to beat.

## Step 3: Optimise the cropping plan (coupling skill)

1. Parameters in `DATA`: area per crop as `Integer` (beds) or `Real` (m²)
   within per-crop bounds (rotation, market absorption, perishability);
   optionally binary/alphanumeric for technique choices (greenhouse tunnel
   or open field, catalogue varieties). Documented parameter types also
   include permutation/arrangement, usable *by analogy* for bed-sequence
   rotations your calculation encodes; mark that as your modelling choice.
2. `RESULT`: criterion = expected (mean) profit, `Max`; constraints =
   total area ≤ available land, water (or labour/cash) ≤ quota, the
   manual example's two-constraint shape, extended to as many inequalities
   as your farm needs.
3. Launch optimisation on the simulated file; accept coupling when asked.
   Set simulations per evaluation from your compute budget; on the mean
   criterion enable the optimised mode (minimum simulations + rejection-risk
   level; V3 manual §4.2: risk levels 1–3) so candidates screen roughly
   (~50 simulations) before fine assessment (up to 10,000), manual-reported
   saving ×15–60 depending on problem and risk (EN §4, p. 16).
4. If income security matters more than the mean, optimise a profit
   **quantile** criterion instead (coupling supports simulation-result
   criteria such as Qα, EN §4) and accept the higher compute cost.

## Step 4: Verify the winning plan at fine resolution

1. Freeze the retained areas (`Init/End`) and re-run a standalone simulation
   with many draws: report mean profit, standard deviation, chosen quantile,
   and loss probability below break-even.
2. Check constraints exactly (area, water/labour) and per-crop exposure:
   a plan whose mean depends on one crop's price spike is fragile, compare
   with the Step-2 baseline.
3. Cheap sensitivity: *Assessment* for one-off "what if I drop crop X"
   evaluations, and 2D *Curve* of profit vs one crop's area around the
   optimum (1–2 real/integer parameters only).

Exit condition: areas per crop with expected profit, poor-year quantile,
loss probability, and resource use, each quoted with its simulation count.

## Pitfalls and abstention

- The suite knows nothing about your soil, varieties or markets: yields,
  prices and laws are operator-supplied and must be defended from your
  records. Cab Designer contributes distributions, search under constraints,
  and the coupled evaluation, no more.
- Optimising the *mean* maximises the average year, not safety: if a loss
  year ends the business, use the quantile criterion or add a
  loss-probability constraint (documented output types support both).
- Rough-screening can discard the true best plan (that is the documented
  rejection-risk trade-off): always fine-assess the winner (Step 4) and
  raise the risk setting if the plan's economics hinge on week-level
  differences.

## Concept references

Background reading (Wikipedia): [Market garden](https://en.wikipedia.org/wiki/Market_garden), [Agrivoltaics](https://en.wikipedia.org/wiki/Agrivoltaics), [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method), [`Robust optimization`](https://en.wikipedia.org/wiki/Robust_optimization).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
