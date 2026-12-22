<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Planning a wind farm: layout, energy yield and availability

## Problem and when to use it

You are planning a wind farm: how many turbines, where, which model, what
spacing, and what maintenance organisation keeps production up. **Honesty
note first:** no wind-farm case, product or example was found in the CAB
sources searched (product downloads page, CAB Energie pages, manuals,
runbook list, 2026-12-22). This guide is therefore a *composed* use
case, every step uses only documented [Cab Designer](https://cabinnovation.com/node/391)/dependability mechanics applied
to the operator's own wind model. It claims no CAB wind precedent.

Tools by step: `cab-designer-optimisation` (layout/count search),
`cab-designer-simulation` + coupling (wind/resource uncertainty),
`cab-designer-external-interface` (external wake/flow/power-curve codes,
same pattern as the documented Xfoil/GRIF couplings),
`cab-designer-new-supercab`/`cab-designer-petricab` (availability and
maintenance logistics, compare Runbook N°34, *production availability of an oil
field*, the closest documented analogue: a field of producing units whose
availability is the question).

## Step 1: Deterministic layout search

1. Your Excel calculation computes annual energy production (AEP) and cost
   from layout variables: turbine count and positions/spacing, hub height,
   rotor diameter, turbine model choice. Wake losses and terrain effects
   live in *your* calculation or an external code (Step 3), Cab Designer
   optimises the workbook, it supplies no wake model.
2. `DATA`: counts as `Integer`, spacing/height/diameter as `Real`, turbine
   model catalogue choice as `Alphanumeric` (documented use: selecting a
   catalogue entry/database row). Keep decision count within the
   presentation's "< 100 spreadsheet parameters" envelope only as that
   slide's claim, the manual states no limit (extraction summary).
3. `RESULT`/`Objective`: maximise AEP per unit cost, or minimise levelised
   cost proxy, constrained by land boundary, setback/noise limits, grid
   connection capacity and budget inequalities (penalty or barrier).
4. Optimise (GA loops + simplex on real variables; `Reset` vs warm start),
   then inspect 2D curves of `Objective` vs spacing before freezing layout.

Exit condition: layout + AEP/cost under deterministic resource assumptions,
with every constraint's margin stated.

## Step 2: Resource uncertainty (simulation, then coupling)

1. Declare wind-speed/resource inputs as `RANDOM` variables under a law the
   operator selects and justifies from site data (the documented vocabulary
   includes `Weibull`, the usual wind choice, via the Help button's
   parameter convention), plus availability/price uncertainties as needed.
2. Outputs in `SIMULATION_RESULTS`: mean AEP, standard deviation, a poor-year
   quantile, probability of missing a contracted energy threshold.
3. If the layout must be robust, couple and optimise the statistic (mean
   with rough-then-fine, or the quantile directly). As with the drone guide
   (slide 17), budget: evaluations × simulations per evaluation is the cost
   driver, state both numbers.

Exit condition: poor-year yield (quantile/threshold probability) for the
retained layout, not only the mean.

## Step 3: External flow/wake solver (only if you have one)

If wake/terrain CFD lives in an external Windows code, follow the
documented Xfoil/GRIF patterns exactly: sequential `Write`/`Launch`/
`LaunchWait`/`Wait`/`Read`/`Calculation` columns (`External_Application = 1`),
results read back into the criterion cells or `Result_value` if the external
tool itself Monte-Carlo-simulates. Without such a code, keep wakes in your
workbook calc (Step 1), do not invent an interface.

## Step 4: Availability and maintenance organisation

1. Repairable architecture with spares/repair crews: Petricab
   (turbines as units, repairer pool, spare-parts stock and turnaround,
   the standby-with-stock generator pattern, Annexe B.2) or New Supercab
   (`=Redondance(...)`/`=RedondanceComplete(m, N, S, ...)` with repairer
   mode), see the [reliability guide](assessing-system-reliability.md).
2. Static safety case (e.g. loss-of-production event combinations): New
   Cabtree cut sets and importance factors.
3. Feed availability back as a derating/constraint in Steps 1–2 if the
   investment case needs net (not gross) AEP. Literature analogue found:
   Runbook N°34 treats production availability of an oil field, same shape,
   different asset.

Exit condition: availability basis (markov vs mean-over-horizon) named,
availabilities not multiplied into AEP without stating the coupling step.

## Pitfalls and abstention

- Label every wind-specific number/model as operator-supplied: rotor power
  curves, wake decay, wind distributions and prices are *your* engineering,
  not Cab Designer content; the suite contributes search, sampling under
  named laws, coupling and the dependability evaluators.
- Do not present `E[A]` (Petricab) as point availability, or a mean AEP as a
  guaranteed yield, pair means with quantiles.
- Turbine-count decisions interact multiplicatively with cost of compute:
  each added layout dimension multiplies evaluations × simulations; use
  coupled rough-then-fine on means and state the screening risk level.

## Concept references

Background reading (Wikipedia): [Wind farm](https://en.wikipedia.org/wiki/Wind_farm), [Weibull distribution](https://en.wikipedia.org/wiki/Weibull_distribution), [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
