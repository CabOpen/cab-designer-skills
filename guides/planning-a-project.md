<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Planning a project and its tests: sequences, stocks and execution under uncertainty

## Problem and when to use it

"Plan a project" splits into three different [CAB Designer](https://cabinnovation.com/node/391) cases. Pick yours
first, using the wrong one is the common failure:

| Interpretation | Documented basis | Tools |
| --- | --- | --- |
| A. Optimise the *test plan*: choose test sequences using simulated outcomes | Presentation V.2, slide 19 ("Plan `optimization` from test sequence simulations" / "Test plan (`optimization`/`simulation`)") | Simulation + optimisation coupling |
| B. Plan *stocks/spares* under random costs and prices | User Manual EN §4 worked example (pp. 15–16) | Simulation + coupling |
| C. Simulate *project execution*: tasks, buffers, breakdowns, throughput over time | Petricab production-line generator (Manual FR Annexe B.3) | Petricab |

## Case A: Test-plan optimisation (read the limits first)

The presentation lists this as an application example (slide 19) but the
extracted slide text contains no variables, sequence encoding or budgets.
What *is* documented is the general machinery such a study must use:

1. Build the workbook calculation of a test sequence's outcome, with
   sequence choices as `DATA` parameters (scope: `cab-designer-optimisation`
 , binary/integer/alphanumeric types suit inclusion and ordering choices;
   permutation/arrangement types exist for orderings, §2.2).
2. Where test outcomes are stochastic, declare the uncertain inputs in
   `RANDOM` and the sequence's resulting statistic in `SIMULATION_RESULTS`
   (mean, quantile, below-threshold probability), `cab-designer-simulation`.
3. Couple: re-open the simulated file for optimisation, accept the coupling
   prompt (`Monte_Carlo_Simulation = true`), and optimise the statistic
   directly, rough-then-fine on a mean if applicable
   (`cab-designer-optimisation-simulation-coupling`).

TODO / Unverified in source: every case-A-specific element (what the
sequence variables were, the criterion, constraints and any reported gain)
, slide 19 is a title-level claim. Confirm the study definition with the
project owner before presenting numbers; do not back-fill them.

## Case B: Stock/spares planning under uncertainty (fully documented)

The manual's coupling example (§4, pp. 15–16) is a planning problem: choose
quantities of **three product types** to stock, minimising cost / maximising
**expected profit**, while procurement cost and selling prices are random
variables under different laws, and stock quantities carry **two
constraints**.

1. Simulation file first: `RANDOM` variables for procurement cost and prices
   (law per variable via the Help button), `SIMULATION_RESULTS` profit
   statistic (average; optionally a quantile for service guarantee).
2. Run the simulation once, it creates `Monte_Carlo_Simulation = true`.
3. Optimisation on the same file: accept coupling; answer simulations per
   evaluation; on the mean criterion, optionally set minimum simulations
   and rejection-risk level for the optimised rough-then-fine evaluation
   (manual magnitudes: ~50 rough → up to 10,000 fine, ×15–60 saving,
   problem- and risk-dependent).
4. Criterion `RESULT` = expected profit to maximise; constraints on stock
   quantities; integer `DATA` parameters for units stocked.
5. Accept only on a fine evaluation: re-assess the retained configuration
   with a standalone simulation (Assessment by simulation, §5.1) and report
   mean plus spread, not the rough estimate that screened candidates.

Exit condition: stock levels with expected-profit mean, a quantile or
loss-probability guard, and both constraints satisfied at the fine setting.

## Case C: Execution throughput (Petricab production pattern)

When the "project" is a flow of work through stations that break down,
Annexe B.3 of the Petricab manual models it directly: upstream/downstream
machine-state places, a buffer store `Magasin_Tampon` with a capacitive
inhibitor arc (no overproduction), a test (read) arc gating downstream
assembly on buffer content, deterministic machining cadences plus
exponential failures/repairs, and counters `Pieces_Produites` /
`Cout_Indisponibilite` (downtime costed per time unit).

1. Use `Generateur_Metier` or model flux/matrix (§3 of the Petricab skill);
   transitions on `Lois_Transitions` with cadence laws and guards/actions.
2. Run Monte Carlo; read `Resultats_MC` (mean markings = queues/bottlenecks,
   firings = utilisation, costs) and one `Trace_Simulation` life to sanity
   check blocking/starvation behaviour.
3. Iterate capacities/cadences manually per evaluation, Petricab evaluates;
   it does not search. Any outer optimisation loop is a composition via
   documented Cab Designer interfaces only.

Exit condition: throughput and downtime cost over the stated horizon, with
the bottleneck place identified from mean markings.

## Case D: Robust scheduling of parallel projects (Runbook 47, Runbook 49, Runbook 85)

Runbook 47 (robust scheduling) is the fully-worked scheduling pattern, built on
the CABPLAN tool named there (not documented in the manuals supplied here,
its screens/exports are TODO / Unverified in source; the Runbook PDF is the
specification):

1. Three parallel development projects share 7 tasks (preliminary
   definition → mechanics/electronics/software → mechanical test →
   integration → qualification test), precedence constraints, resource
   constraints (development teams and test means by simultaneous-project
   capacity), per-project durations, daily costs, integration supply costs,
   maturity gains and a 5 % interest rate.
2. *Optimisation*: schedule maximising maturity revenue discounted to T0,
   all constraints respected.
3. *Simulation*: distributions of completion date and revenue when durations
   vary (risk analysis bands per task/project, e.g. −10 %/+20 %).
4. *Coupling*: a schedule robust to those hazards, the Case-A/B machinery
   applied to dates and revenue.

Runbook 49 scales this to finances: simulate several projects' calendar-year
costs (triangular task costs between min/probable/max; uniform delay-scale
factor; overrun costed with interest), set margins guaranteeing
non-exceedance of allocated resources in 99 % of cases, then optimise the
launch decision for new projects under the same calendar resources.
Runbook 85 is the portfolio-choice version: choose between company projects to
maximise expected gains under deterministic, then random, cost and
personnel constraints, and documents the OCBA coupling that makes such
optimisation affordable (its example: 50 rough / 2000 fine simulations,
8.95× faster).

## Pitfalls and abstention

- Case A numbers do not exist in the sources (slide title only), see above.
- Rough-evaluation winners can be statistical accidents: that is exactly
  what the risk level trades off (§4). Always fine-assess the winner.
- Point availability vs mean availability confusion does not arise here, but
  the analogue does: a mean statistic hides tail risk, quote a quantile or
  below-threshold probability alongside any mean used for planning.

## Runbooks and examples for reference

- Runbook 47, Ordonnancement robuste [Robust scheduling]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2047.pdf
- Runbook 49, Programmation multi-projets sous ressources financières calendaires [Multi-project scheduling under calendar financial resources]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2049.pdf
- Runbook 85, Optimisation à partir de résultats de simulation [Optimisation from simulation results]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2085.pdf

## Concept references

Background reading (Wikipedia): [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method), [Genetic algorithm](https://en.wikipedia.org/wiki/Genetic_algorithm), [Scheduling (computing)](https://en.wikipedia.org/wiki/Scheduling_(computing)), [`Robust optimization`](https://en.wikipedia.org/wiki/Robust_optimization).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
