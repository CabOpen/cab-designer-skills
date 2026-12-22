<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Monte Carlo simulation: distributions, quantiles and rare events

## Problem and when to use it

Your calculation is fine, its inputs are not single numbers. Monte Carlo
simulation propagates random inputs through the workbook many times and
returns the *distribution* of each result: mean, spread, quantiles,
probability of breaching a threshold. That is [Cab Designer](https://cabinnovation.com/node/391) (§3) and the
simulation half of every coupled stochastic tool in this suite. Background:
[Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method),
[Importance sampling](https://en.wikipedia.org/wiki/Importance_sampling),
[Stratified sampling](https://en.wikipedia.org/wiki/Stratified_sampling)
(Wikipedia). Tool: `cab-designer-simulation`; selection guidance is in
[TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).

## Mechanics (Manual §3)

Each random variable is drawn uniform on [0,1) and mapped through the
inverse distribution function where it exists, the manual's example is
exponential operating time `TTF = -LN(RAND())/λ`. The 20 named laws (V2
§3.2; the V3 manual lists 17, confirm in Help, see the extraction summary):
Beta, Binomial, Chi square, Erlang, Exponential, Gamma, Geometric, Gumbel,
Hypergeometric, Lognormal, Normal, Normal Standard, Pareto, Pearson,
Poisson, Student, Triangular, Uniform, Gamma Variance, Weibull.

## Workflow

1. **Declare variables**, *Variables* (Simulation menu) builds `RANDOM`:
   name, law (drop-down), parameters per the Help button's convention.
   Never guess a law's parameter order: the manual tabulates none, and
   “Gamma Variance” is named but undefined in every source.
2. **Declare results**, *Outputs* builds `SIMULATION_RESULTS`: name,
   optional graph, output type (average, standard deviation, quantile with
   its level in the Parameter line, or probability of exceeding / falling
   below a threshold).
3. **Wire formulas**, simulation formulas in `RANDOM`'s `Value` column;
   requested-result formulas in `SIMULATION_RESULTS`' `Value` column.
   Result cells take names like `Var_1_Average`, `Result_2_Quantile`,
   `Result_below_threshold`. A law reading a constant cell is the classic
   silent failure, trace the `Value` wiring first.
4. **Launch**, *Simulation*: number of draws, graph display, keep-detail
   options. Exit condition: every declared statistic over a stated draw
   count (the manual's worked launch example reports an average, a
   quantile and a 3 % below-threshold risk).

Side effect worth knowing: a simulation run creates
`Monte_Carlo_Simulation = true` in the file, the trigger that later
offers optimisation coupling. See
[Planning a market garden](planning-a-market-garden.md) and
[Simulating a constellation](simulating-a-constellation.md) for coupled
uses.

## Making estimates trustworthy (Runbook 15/17/26/2)

- **Cross-check calculation vs simulation** on the same system (Runbook 2):
  analytic and Monte Carlo reliabilities at the same horizon; disagreement
  localises modelling error, not “simulation noise”.
- **Rare events:** Runbook 15's variance reduction (stratified sampling,
  importance sampling) concentrates draws in the domain of interest and
  reweights by total probability, benchmarked there against analytic
  results (resistance/stress, voting, 1oo2 redundancy) with stated limits.
  No built-in variance-reduction switch is documented in the manuals.
- **Quantiles with few runs:** Runbook 17's Wilks order-statistic bounds and
  bootstrap put distribution-free confidence logic around an estimated
  quantile, state the sample-size basis.
- **Tails:** Runbook 26 (extreme-value theory) models a scarcely observed tail
  and estimates exceedance probabilities beyond your sample, beside, not
  instead of, direct simulation.
- **Spreadsheet-scale Monte Carlo** (Runbook 66, solar generator): cell-per-
  constituent logic formulas (`SI(ALEA()<p;…)` in the French Runbook) plus many
  repetitions (16,000 runs via Simcab there) give a delivered-power
  distribution and `P(power ≤ 95 %) = 0` for that case, the pattern for
  when the “simulation” is your own cell logic.

## When simulation alone is not enough

- Choosing between alternatives *on* a simulated statistic → coupling
  (optimise the mean with rough-then-fine screening, or the quantile
  directly). Runbook 85 quantifies the cost problem: 5,000 evaluations × 5,000
  simulations = 25 million naive draws; its OCBA coupling example cut a
  63-minute optimisation to 7 minutes (50 rough / 2,000 fine simulations).
- Fitting the input laws themselves to data → Cabmodel
  ([fitting guide](fitting-reliability-and-test-data.md)).
- Dynamics with queues/resources → Petricab's internal Monte Carlo
  ([Stochastic Petri nets](stochastic-petri-nets.md)) rather than
  spreadsheet draws.

## Pitfalls and abstention

- A mean without its quantile/threshold probability hides exactly the
  tail a decision usually cares about, declare all three output kinds.
- Seeds/reproducibility, parallel draws and any CLI/headless run are not
  documented: TODO / Unverified in source. Do not promise a reproducible
  run or a batch mode.
- Law parameter orders come from the Help button/workbook, never from
  memory (see Step 1), and the 20-vs-17 law-list conflict (§3 mechanics)
  decides availability of Pearson/Student/Gamma Variance.

## Runbooks and examples for reference

- Runbook 2, Calcul vs simulation de Monte-Carlo [Calculation versus Monte Carlo simulation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%202_0.pdf
- Runbook 15, Réduction de variance [Variance reduction]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2015.pdf
- Runbook 17, Estimation d'un quantile (Wilks, bootstrap) [Estimating a quantile (Wilks, bootstrap)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2017.pdf
- Runbook 26, Théorie des valeurs extrêmes [Extreme-value theory]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2026.pdf
- Runbook 52, Particules dans un codeur (Monte Carlo) [Particles in an encoder (Monte Carlo)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2052.pdf
- Runbook 66, Perte d'interconnexions dans un générateur solaire [Interconnection loss in a solar generator]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2066.pdf
- Runbook 85, Optimisation à partir de résultats de simulation [Optimisation from simulation results]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2085.pdf

## Concept references

Background reading (Wikipedia): [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method), [Importance sampling](https://en.wikipedia.org/wiki/Importance_sampling), [Stratified sampling](https://en.wikipedia.org/wiki/Stratified_sampling), [Latin hypercube sampling](https://en.wikipedia.org/wiki/Latin_hypercube_sampling), [Extreme value theory](https://en.wikipedia.org/wiki/Extreme_value_theory).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
