---
name: cab-designer-optimisation-simulation-coupling
description: Couple Cab Designer optimisation to Monte Carlo simulation results (optimise a mean, a quantile Qα, or an exceedance probability) including rough-then-fine evaluation on a mean. Use for "optimise under uncertainty", "maximise expected profit where costs/prices are random", or "optimise this simulation result". Do not use for deterministic criteria (use cab-designer-optimisation alone), for characterising one configuration's distribution (use cab-designer-simulation alone), or when the stochastic calculation is an external Windows program (use cab-designer-external-interface, combined with coupling only as documented in §5.4).
metadata:
  scope: tool
  references: >-
    [User Manual EN §4 (pp. 15-16)](https://cabinnovation.com/node/391),
    [User Manual EN §5.4 (p. 20)](https://cabinnovation.com/node/391) and
    [references/coupled-workflows.md](references/coupled-workflows.md).
---

# Coupling optimisation and Monte Carlo simulation

The optimisation criterion may be a simulation result, "such as an average
value or a quantile Qα having a probability α of not being exceeded" (§4,
p. 15; §1.1, p. 4). This skill sequences the optimisation and simulation
skills; it defines no separate menu of its own in the manual.

## When to use / when not to use

- **Use when:** decision variables are `DATA` parameters, but the criterion
  (or a constraint) is computed from random variables, so each evaluation is
  a Monte Carlo estimate (§4 example: expected profit over three stocked
  products whose procurement cost and selling price are random, p. 15).
- **Do not use when:** everything is deterministic, plain optimisation.
  When only one configuration's distribution is wanted, plain simulation.
  Do not hand-roll a coupling loop (e.g. scripting repeated runs) in place of
  the documented coupling prompts; no such automation is documented.
  TODO / Unverified in source: any such scripting route.

## Preconditions

- Both parent workflows validated separately first: a working simulation
  file (`RANDOM`, `SIMULATION_RESULTS`, §3) and a working optimisation file
  structure (`DATA`, `RESULT`, `Objective`, §2).
- `Designer.xlam` open in Excel (§1.3); each evaluation is an operator-run
  optimisation whose evaluations internally simulate.

## Core workflow

1. **Run the simulation once.** Launching a simulation creates the name
   `Monte_Carlo_Simulation = true` in that file (§4, p. 15). Exit condition:
   the named result cells (§3.4) hold the statistics the criterion will use.
2. **Open the same file for optimisation.** [Cab Designer](https://cabinnovation.com/node/391) detects
   `Monte_Carlo_Simulation` and asks whether to couple with the simulation,
   and if so with how many simulations per evaluation (§4, p. 15). Answer
   with the criterion's statistic in mind (mean vs. quantile change the
   cost/accuracy trade-off, §1.1).
3. **Give simulations per evaluation; on a mean, optionally use the
   optimised coupling.** For an average-value criterion the user may enter a
   minimum number of simulations and a level of risk of inappropriate
   rejection of candidates, enabling rough-then-fine assessment, the manual
   cites 50 rough simulations followed by up to 10,000, saving a factor of
   15 to 60 depending on the problem and risk level (§4, p. 16). The
   presentation (slide 17) names the underlying principle "OCBA" and cites
   10–50× (16.5× in its case study, 2 hours → 7 minutes); record which source
   a figure came from, TODO / Unverified in source: the exact inputs mapped
   to the algorithm in V.2 (see extraction summary, question 4).
4. **Run the optimisation as usual** (§2.3 loop/simplex settings, `Reset` vs
   `Init/End`). Exit condition: retained `Init/End` configuration with the
   coupled statistic as criterion, and, for a mean, a final fine evaluation
   rather than a rough one before accepting the result.

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | `Monte_Carlo_Simulation = true` (created by a simulation run) | §4, p. 15 |
| In | coupling yes/no; simulations per evaluation | §4, p. 15 |
| In (mean only) | minimum simulations; risk of inappropriate rejection | §4, p. 16 |
| Out | retained configuration + coupled criterion value | §§2.3, 4 |

## Failure modes and abstention

- No coupling prompt appears → the file was not previously simulated in this
  session/file; run §3 first and check the defined name (§4). Do not rename
  or fabricate the defined name to force coupling, TODO / Unverified in
  source: whether hand-defining it is supported.
- Criterion is a quantile/exceedance probability but a mean-style
  rough-then-fine setting is offered/assumed → abstain and re-read §4;
  rough-then-fine is documented only "in the case of `optimization` on an
  average value" (p. 16).
- Time blow-ups are the norm to budget for: the presentation's typical case is
  5,000 evaluations × 5,000 simulations = 25 million (slide 17). Quote
  manual/presentation figures with their sources; do not promise a speedup.
- External-application variant: §5.4 (`Optimisation_Simulation_Coupling = 1`)
  is documented for interface files, route via
  cab-designer-external-interface; do not conflate the two defined names.

## References

- [references/coupled-workflows.md](references/coupled-workflows.md),
  detection prompt, rough/fine evaluation, documented example and costs.
- Parents: cab-designer-optimisation, cab-designer-simulation.
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
