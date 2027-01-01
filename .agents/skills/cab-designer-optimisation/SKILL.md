---
name: cab-designer-optimisation
description: Drive Cab Designer hybrid optimisation (genetic algorithms plus simplex/Nelder-Mead) in Excel, DATA parameters, RESULT criterion and constraints, Objective formula, penalty or interior-point handling, and maximum-likelihood adjustment with the Fischer matrix. Use for "optimise/maximise/minimise this spreadsheet criterion", "find the best values subject to constraints", "fit this probabilistic/degradation model to the data", or "give confidence intervals". Do not use when inputs are random and uncertainty must be characterised (use cab-designer-simulation), when the criterion is itself a simulation result (use cab-designer-optimisation-simulation-coupling), or when the calculation lives in another Windows program (use cab-designer-external-interface).
metadata:
  scope: tool
  references: >-
    [User Manual EN §2 (pp. 6-10)](https://cabinnovation.com/node/391),
    [references/parameters-criteria-constraints.md](references/parameters-criteria-constraints.md) and
    [references/maximum-likelihood.md](references/maximum-likelihood.md).
---

# Cab Designer optimisation

Hybrid optimisation in Excel: a global genetic algorithm combined with local
simplex/Nelder–Mead steps, so the search is not trapped on a local optimum
(User Manual EN §1.1, p. 4; §2.1, p. 6). Parametric optimisation seeks the
maximum or minimum of a performance function over decision variables limited
by constraints `Ci(x, y…) ≥ 0`.

## When to use / when not to use

- **Use when:** a deterministic workbook calculation defines one criterion to
  maximise/minimise over typed parameters with inequality constraints, or a
  probabilistic model must be adjusted to data by maximum likelihood
  (§2.3, p. 9).
- **Do not use when:** the inputs are random variables and the question is
  the *distribution* of a result, cab-designer-simulation. When the
  criterion *is* a simulation result (a mean, Qα, an exceedance probability)
, cab-designer-optimisation-simulation-coupling. When the calculation is
  in external Windows software, cab-designer-external-interface.

## Preconditions

- Excel with `Designer.xlam` open; functionalities then appear in the
  "Optimisation" menu (§1.3, p. 5). TODO / Unverified in source: installation
  steps and supported Excel/Windows versions, §1.2 gives none; do not assert
  any (§1.2, p. 4).
- The workbook calculation must already compute, in cells, every quantity the
  criterion and constraints reference, under the chosen parameter values.
- No CLI/headless run is documented; GUI operation is by a human operator.
  The agent prepares/checks the structures below and interprets results.

## Core workflow

1. **Define parameters.** "Parameters" (Optimisation menu) creates a table
   named `DATA` in the active sheet: row 1 name, row 2 type, then the
   variation range or values *k* and *n*, with the initial value optionally
   in the fifth column (§2.2, pp. 6–7). Agent check: every variable the
   calculation reads is a `DATA` column of a documented type (see
   references).
2. **Define criterion and constraints.** "Criteria and Constraints"
   (Optimisation menu) creates the `RESULT` table: a calculation result
   flagged Max/Min via drop-down, plus as many inequality constraints between
   two cells as needed (§2.2, pp. 7–8).
3. **Write the performance function into the `Objective` cell**, combining
   criterion and constraints exactly as in the manual's worked formula
   (§2.2, p. 8), including the drop-down's handling of temporary constraint
   violation and the factor (see references). Preserve the manual's
   `Penality` [sic] spelling in formulas; do not "correct" it.
4. **Choose constraint handling.** Penalty method if temporary violation is
   authorised; interior point (barrier) method if it is prohibited (§2.2,
   p. 8). Record the choice and factor with the run instructions.
5. **Launch.** "Optimisation" (Optimisation menu): give the number of
   genetic-algorithm loops and the number of simplex steps at the end of
   certain loops (simplex acts only on real parameters, and may run on only a
   percentage of loops); choose `Reset` at startup or warm-start from the
   previous `Init/End` values (§2.3, pp. 8–9). Exit condition: `Init/End`
   holds the retained configuration and `RESULT`/`Objective` show the final
   performance under the stated constraints.
6. **If fitting a probabilistic model:** after maximum-likelihood adjustment,
   calculate the Fischer matrix with `{=Fisher_matrix}` and estimate
   asymptotic confidence intervals by the Wald method (§§1.1, 2.3, pp. 4, 9–10).
   Do not use this skill for a plain distribution study, that is simulation.

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | `DATA` (Name / Type / Min–k / Max–n / Init–End) | decision variables and ranges, §2.2 |
| In | `RESULT` criterion Max/Min + constraint inequalities | §2.2 |
| In | `Objective` cell formula + penalty/barrier choice + factor | §2.2, p. 8 |
| In | loop counts; `Reset` or previous `Init/End` | §2.3 |
| Out | retained `Init/End` values, `RESULT`, `Objective` | final configuration/performance |
| Out (fitting only) | `{=Fisher_matrix}`, Wald intervals | §§1.1, 2.3 |

## Failure modes and abstention

- Search stalls on a local optimum → the documented remedy is the hybrid
  loop/simplex settings and warm start vs `Reset` (§2.3); raising loops is an
  operator decision to record, not a silent default.
- Constraints infeasible or factor extremes → re-check the `Objective`
  formula transcription (§2.2, p. 8) before changing the problem.
- Parameter limits, law/model parameter orders, and any headless execution:
  TODO / Unverified in source, see
  [KNOWN_ISSUES.md](https://github.com/CabOpen/cab-designer-skills/blob/main/KNOWN_ISSUES.md); do not
  invent values (the presentation's "< 100 spreadsheet parameters",
  slide 13, is not stated in the manual).

## English technical note (delta)

CAB technical note NT-CAB-OPT-2026-011 (25 Nov 2026, [Technical_Note_CAB_DESIGNER_v3_EN.pdf](https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_CAB_DESIGNER_v3_EN.pdf)) restates this skill's engine and adds wording worth knowing: the objective is written `Φ(X) = s · f(X) + Penalty(X)` with `s = +1` (maximise) or `−1` (minimise); simplex generations, steps and activation frequency (%) are configurable; and the nine reference cases (§5) include a worked MLE/Wiener identification (log-likelihood 34.126, automatic 90% intervals) and a stochastic inventory case claiming “>20× speedup”. Distributions remain the V2/V3 manuals: where the note and a manual differ, record both readings (see [KNOWN_ISSUES.md](https://github.com/CabOpen/cab-designer-skills/blob/main/KNOWN_ISSUES.md)). Demo video: [Cab Designer demo](https://www.youtube.com/watch?v=mCoWQQQQ6gs) on the [downloads page](https://cabinnovation.com/logiciels/download.html).

## References
- [references/golden-example.md](references/golden-example.md), one sanitised deterministic-optimisation example with routing rationale and exit-condition artefact.

- [references/parameters-criteria-constraints.md](references/parameters-criteria-constraints.md)
, the eight parameter types, worked `Objective` formula, penalty/barrier maths.
- [references/maximum-likelihood.md](references/maximum-likelihood.md)
, adjustment workflow, Fischer matrix, Wald intervals.
- [references/runbooks.md](references/runbooks.md), Design-optimisation runbooks and examples: drone Runbook 73, wing Runbook 81, DOE Runbook 61/62.
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
