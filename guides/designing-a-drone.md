<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Designing a drone: optimisation, uncertainty and aerodynamic coupling

## Problem and when to use it

You are sizing a drone (geometry, mass, energy, aerodynamics) and want the
*best* configuration, robust to uncertain operating conditions. The CAB
Designer presentation reports this class of result directly: hybridisation
of global and local search found **+30 % elongation (>500 km) for the 4 kg
Cabiota electric drone** (Presentation V.2, slide 10). That slide gives the
outcome, not the model layout, so this guide sequences the documented
workflows that produce such a study, and flags where the sources stop.

Tools: `cab-designer-optimisation`, `cab-designer-simulation`,
`cab-designer-optimisation-simulation-coupling` and, for aerodynamic
coefficients from an external solver, `cab-designer-external-interface`.
Start with the routing table in the [guide index](index.md).

> Source honesty note: the presentation's drone result (slide 10, Cabiota)
> and the manual's Xfoil profile-shaping example (User Manual EN §5.3,
> pp. 18–19; V3 §5.3) are documented separately. The combined drone workflow
> below is a composition of those documented patterns, not a claim that the
> manual couples Xfoil specifically to that drone.

## Step 1: Deterministic sizing search (optimisation skill)

1. Open `Designer.xlam` (V2) or the V3 suite package in Excel; the
   workbook calculation must already compute the performance function
   (e.g. range/endurance proxy) from candidate parameters. (V3 manual
   §§1.2–1.3 for prerequisites, trusted locations and licence activation.)
2. Define decision variables with *Parameters* → table `DATA`: wing/airframe
   dimensions as `Real` (bounded), discrete choices (motor, cell count) as
   `Integer`/`Binary`/`Alphanumeric` (§2.2 of the optimisation skill).
3. Define the criterion and constraints with *Criteria and Constraints* →
   `RESULT`/`Objective`: maximise range (or minimise mass), with inequality
   constraints such as mass ≤ limit, stall/structural bounds, cost caps.
   Choose penalty vs interior-point handling deliberately and record it.
4. Run *Optimisation*: set genetic-algorithm loops and simplex steps
   (real variables only), `Reset` for a cold start or warm-start from
   previous `Init/End`. The hybrid GA + Nelder–Mead scheme exists precisely
   to avoid local optima in multi-modal design spaces (§2.1).
5. Inspect with Assessment (one configuration) and 2D/3D Curve around the
   optimum before believing it, `cab-designer-assessment-and-curves`.

Exit condition: a retained `Init/End` configuration with its `Objective`
value and constraint margins stated.

## Step 2: Aerodynamic coefficients from Xfoil (external-interface skill)

Use this when coefficients (lift/drag) come from a solver, not cell formulae
, the manual's worked pattern (§5.3, pp. 18–19):

1. Save `xfoil.exe`, `pplot.exe`, `pxplot.exe` in `C:\xfoil` (manual's
   example location; adapt paths as text, preserve them verbatim in the
   interface columns).
2. Create the interface (`External_Application = 1`) and lay out sequential
   action columns: `Calculation` (`All`) → `Write` profile/commands/batch
   files → `Launch`/`LaunchWait` the batch → `Wait` only if the example
   requires it → `Read` results → `Calculation`. The manual's example
   minimises drag coefficient CD at lift CL = 0.5 for a profile derived
   from the symmetric Naca 0010 by varying relative thickness and curvature,
   at Reynolds number 80,000, incidences 0–10° in 0.5° steps.
3. Wire the read-back coefficient into the `RESULT` criterion, then run the
   Step-1 optimisation unchanged, each evaluation now executes the columns.

Exit condition: the optimisation's `Objective` demonstrably reacts to the
external solver's output (change one geometry parameter, confirm the
coefficient and criterion move).

## Step 3: Uncertainty: is the design robust? (simulation + coupling skills)

1. Replace fixed operating inputs (wind, gusts, payload, temperature, unit
   costs if relevant) with `RANDOM` variables under named laws (20 laws in
   V2 §3.2; the V3 manual lists 17, confirm in Help, see the extraction
   summary). Declare outputs in `SIMULATION_RESULTS`: mean range, quantile
   (e.g. Q90) of range, probability of falling below a mission threshold.
2. Characterise the Step-1 optimum with a simulation run (graphs/details as
   needed). This does not re-search, it tells you the dispersion around the
   chosen point.
3. If the optimum is fragile, re-optimise the *statistic*: coupling detects
   `Monte_Carlo_Simulation = true` and asks for simulations per evaluation.
   Optimise a mean with the rough-then-fine setting (minimum simulations +
   rejection-risk level; V3: risk levels 1–3), or a quantile Qα directly.
   Budget honestly: the presentation's typical uncoupled cost is
   5,000 evaluations × 5,000 simulations = 25 million (slide 17).

Exit condition: a configuration *plus* its distributional guarantee, e.g.
"mean range X, Q90 below Y with probability α", both numbers quoted with
the simulations-per-evaluation setting that produced them.

## Pitfalls and abstention

- Do not quote the presentation's "+30 % / >500 km" as a promise for your
  drone: it is that study's reported outcome (slide 10), with no model
  definition in the sources. TODO / Unverified in source: the Cabiota
  model's variables, constraints and solver settings.
- Do not invent Xfoil command files: copy the manual's example interface
  columns and Examples-workbook conventions (`C:\xfoil\...` paths verbatim).
- No headless/CLI optimisation run is documented in any version; runs are
  operator-driven in Excel (see the index's grounding note).

## Concept references

Background reading (Wikipedia): [Genetic algorithm](https://en.wikipedia.org/wiki/Genetic_algorithm), [Nelder–Mead method](https://en.wikipedia.org/wiki/Nelder%E2%80%93Mead_method), [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
