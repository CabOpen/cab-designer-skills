---
name: cab-designer-simulation
description: Drive Cab Designer Monte Carlo simulation in Excel, RANDOM variables over 20 named probability laws, SIMULATION_RESULTS outputs (average, standard deviation, quantile, threshold exceedance) and distribution graphs. Use for "simulate", "Monte Carlo", "what is the distribution/mean/quantile/risk of this result", or "probability of exceeding a threshold". Do not use to choose between alternatives or maximise a criterion (use cab-designer-optimisation, or cab-designer-optimisation-simulation-coupling when the criterion is a simulation result), and not when the calculation lives in another Windows program without the external interface (use cab-designer-external-interface).
metadata:
  scope: tool
  references: >-
    [User Manual EN §3 (pp. 11-14)](https://cabinnovation.com/node/391) and
    [references/laws-and-outputs.md](references/laws-and-outputs.md).
---

# Cab Designer Monte Carlo simulation

Monte Carlo simulation repeats a calculation over randomly drawn variable
configurations to obtain a *distribution* of results (§3.1, p. 11). Each
random variable is drawn uniformly in [0, 1) and mapped through the inverse
distribution function where it exists, the manual's example is operating
time `TTF = -LN(RAND())/λ` for an exponential law (§3.1, p. 11).

## When to use / when not to use

- **Use when:** workbook inputs are uncertain, are declared as random
  variables under named laws, and the requested outputs are distributional
  (average, standard deviation, quantile, exceedance probability, curves,
  §§1.1, 3.3).
- **Do not use when:** the goal is to *choose* parameter values against a
  criterion, cab-designer-optimisation; or to optimise such a distributional
  result directly, cab-designer-optimisation-simulation-coupling. Do not use
  it for a one-off evaluation of a fixed configuration, the calculation
  itself (or Assessment, §5.1) does that.

## Preconditions

- Excel with `Designer.xlam` open and the Simulation menu available (§1.3,
  p. 5). TODO / Unverified in source: supported versions and any headless
  execution; none are documented.
- The calculation must read each simulated variable from the `Value` cell of
  the `RANDOM` table once the simulation formulas are entered (§3.4, p. 14).

## Core workflow

1. **Declare random variables.** "Variables" (Simulation menu) creates the
   `RANDOM` table: row 1 name, row 2 probability law (drop-down, 20 laws),
   following columns the law parameters (§3.2, p. 12). Use the "Help" button
   for the nature of each law's parameters, the manual does not tabulate
   them, so never assert a parameter order without it.
2. **Declare expected results.** "Outputs" (Simulation menu) creates
   `SIMULATION_RESULTS`: row 1 result name, row 2 optional graph request,
   row 3 result type, average value, standard deviation, quantile, or
   probability of exceeding/not exceeding a threshold, with the quantile
   (e.g. Q90) or threshold entered in the "Parameter" line (§3.3, p. 13).
3. **Enter formulas.** Simulation formulas go in the `Value` column of
   `RANDOM`; requested-result formulas go in the `Value` column of
   `SIMULATION_RESULTS`. Result cells take names such as `Var_1_Average`,
   `Result_1_Standard_deviation`, `Result_2_Quantile`,
   `Result_below_threshold` (§3.4, p. 14).
4. **Launch.** "Simulation" (Simulation menu): give the number of simulations;
   tick boxes to display graphs and/or keep detailed results (§3.4, p. 13).
   Exit condition: each declared result shows the requested statistic (and
   graph where requested) over that many draws, the manual's worked example
   reports e.g. an average, a quantile and a 3 % below-threshold risk (p. 14).

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | `RANDOM` Name/Law/parameters + `Value` formulas | §3.2, §3.4 |
| In | `SIMULATION_RESULTS` Name/Chart/Output/Parameter + `Value` formulas | §3.3, §3.4 |
| In | number of simulations; graph/detail options | §3.4 |
| Out | named result cells (`*_Average`, `*_Quantile`, …), graphs | §§1.1, 3.4 |
| Out | side effect: `Monte_Carlo_Simulation = true` name created in the file | §4, p. 15 (enables coupling) |

## Failure modes and abstention

- Wrong law parameters → stop and consult the "Help" button mapping (§3.2);
  parameter tables per law are TODO / Unverified in source (see
  [KNOWN_ISSUES.md](https://github.com/CabOpen/cab-designer-skills/blob/main/KNOWN_ISSUES.md)).
  "Gamma Variance" appears in the law lists (§§1.1, 3.2; Presentation slide
  14) but is nowhere defined, abstain on its parameters.
- Results look degenerate (e.g. a law formula reads a constant cell) →
  re-check the `Value`-column wiring (§3.4, p. 14) before touching the model.
- Seeds/reproducibility, parallel draws and any CLI: not documented,
  TODO / Unverified in source; do not promise a reproducible run.

## English technical note (delta)

CAB technical note NT-CAB-OPT-2026-011 ([Technical_Note_CAB_DESIGNER_v3_EN.pdf](https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_CAB_DESIGNER_v3_EN.pdf)) describes the optimisation-to-simulation coupling as adaptive-allocation accelerated stochastic coupling with a claimed 15× to 60× speedup against brute-force Monte Carlo per candidate. The law list and output definitions remain those of the manuals in this skill; treat the speedup range as the vendor's claim, not a measured guarantee for a given workbook.

## References
- [references/golden-example.md](references/golden-example.md), one sanitised Monte Carlo distribution example with routing rationale and exit-condition artefact.

- [references/laws-and-outputs.md](references/laws-and-outputs.md), the 20
  law names, output types, named-result conventions and the worked example.
- [references/uncertainty-estimation.md](references/uncertainty-estimation.md), Rare-event/quantile estimation patterns (Runbook 15/17/26).
- Worked simulation workflow: [Monte Carlo simulation guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/monte-carlo-simulation.md).
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
