---
name: cab-designer-design-of-experiments
description: Plan experiments with Cab Designer optimisation, factor encoding in DATA, constrained/mixture test domains, D-optimal design by maximising the determinant of the Fisher information matrix, sensitivity-test planning (Neyer), and response-surface fitting to find optimal conditions. Use for "design of experiments", "experimental design", "DOE", "D-optimal test plan", "mixture design", "which experiments should I run", "factorial/response-surface design", or "sensitivity test sequence". Do not use to optimise the product itself (use cab-designer-optimisation), to fit reliability laws to existing failure data (use cab-designer-cabmodel), or to run Monte Carlo uncertainty studies (use cab-designer-simulation).
metadata:
  scope: tool
  references: >-
    [Runbook 61/62/65 and Runbook 60/64 runbooks and examples](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/designing-experiment-plans.md),
    [references/d-optimal-mixture-and-sensitivity.md](references/d-optimal-mixture-and-sensitivity.md) and
    [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
---

# Design of experiments (DOE) with Cab Designer

[Cab Designer](https://cabinnovation.com/node/391)'s role in DOE is the *global optimisation of the plan itself*:
the test matrix is the decision vector, information (Fisher determinant) is
the criterion, and the experimental domain's constraints bound the search
(Runbook 61 objective; Runbook 62 D-optimal method). The response model is the
operator's workbook calculation. See the
[experiment-plans guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/designing-experiment-plans.md).

## When to use / when not to use

- **Use when:** choosing which experiments to run, factor levels,
  run count, mixture proportions, stimulus sequences for one-shot items,
  so the resulting model is estimable at minimum cost (Runbook 61/62/65), or
  planning accelerated/sensitivity tests informationally (Runbook 64/60).
- **Do not use when:** the product/formulation is being optimised directly
  (that is the *second* optimisation, after fitting responses, route to
  cab-designer-optimisation), data already exist and need fitting
  (cab-designer-cabmodel), or uncertainty propagation is wanted
  (cab-designer-simulation).

## Preconditions

- Excel with `Designer.xlam`/V3 suite open (licence, macros, trusted
  location per AGENTS prerequisites).
- A response *model form* chosen and its parameter count compatible with
  the affordable run count (Runbook 62's discipline: ~10 experiments ⇒ a
  10-parameter linear model, 4 factors, degree 2, cross terms, no
  intercept for a mixture). Model choice is the operator's; the optimiser
  cannot rescue an over-parameterised model.

## Core workflow

1. **Define factors, responses, domain.** Factors with ranges/types
   (mixture proportions, temperatures, coded levels); responses to model
   (Runbook 65: detonation velocity D and sensitivity criterion CS; Runbook 62: fuel
   performance). Draw the domain and its constraints first (Runbook 62 step 1:
   graphical representation, bounds, forbidden tenors for safety,
   relational constraints such as constant sums/ratios, Σ = 100 % for
   mixtures).
2. **Encode the design as decision variables.** Each planned run's factor
   levels are `DATA` variables (Real for continuous levels, Integer/
   Binary/Alphanumeric for discrete choices, rigorous typing per the
   MDO note's Rule 1). Run count is a structural choice, not a variable.
3. **Criterion = information.** Maximise D-optimality: determinant of the
   Fisher information matrix of the chosen model (Runbook 62), computed in cells
   from the design matrix as `det(XᵀX)` (operator's formula; CAB sources
   state the determinant objective, not a built-in DOE wizard,
   TODO / Unverified in source for any built-in design generator).
   Domain constraints from Step 1 go in `RESULT` as inequalities.
4. **Optimise the plan** (hybrid GA + simplex; global search matters,
   Runbook 61's stated contribution). Exit condition: a concrete design matrix
   (one row per run) with its D-criterion value and every domain
   constraint satisfied; record run count vs parameter count.
5. **Run the experiments; fit responses.** Runbook 65 fits degree-2 response
   polynomials for each response (e.g. D and CS separately) from the
   executed design; Runbook 62 step 3 then finds optimal conditions from the
   fitted model. Multi-response cases optimise the compromise
   (efficacy vs sensitivity in Runbook 65) as a second, product-level
   optimisation (cab-designer-optimisation).
6. **Sensitivity-test variant (one-shot items).** For items destroyed by
   functioning, plan stimulus sequences by D-optimality (Runbook 60: Neyer's
   method improved with global optimisation; Runbook 64: Caboum/D-optimal
   planning for accelerated wear tests), same Steps 1–4 with stimulus
   level as the factor and the threshold law's parameters as the model.

## Inputs and outputs

| Direction | Artefact | Meaning (source) |
| --- | --- | --- |
| In | factors, levels/bounds, domain constraints, response list | Runbook 62 steps 1–2; Runbook 65 factor table |
| In | response model form + parameter count vs run budget | Runbook 62 step 1 (~10 runs ⇒ 10 params) |
| Out | design matrix (runs × factor levels), D-criterion | Runbook 62 step 2 |
| Out | fitted response surfaces; optimal conditions | Runbook 62 step 3; Runbook 65 step 1–2 |
| Out (sensitivity) | stimulus sequence; threshold-law parameters | Runbook 60 |

## Failure modes and abstention

- More parameters than runs (or a singular `XᵀX`): D-criterion collapses,
  shrink the model or add runs; do not let the optimiser paper over it.
- Domain constraints dropped for a prettier determinant: the plan becomes
  unexecutable/unsafe (Runbook 62's forbidden tenors are safety constraints).
- No built-in DOE wizard, factorial catalogue or D-optimal solver button
  is documented in the manuals: the workbook-computed criterion above is
  the mechanism, TODO / Unverified in source for anything more specific.
- Response optimisation after fitting is a *new* decision problem
  (trade-offs, extrapolation limits): do not extrapolate response surfaces
  outside the designed domain without flagging it.

## References

- [references/d-optimal-mixture-and-sensitivity.md](references/d-optimal-mixture-and-sensitivity.md)
, Runbook 62 mixture constraints/model, Runbook 65 formulation factors/responses,
  Runbook 60 Neyer and Runbook 64 Caboum variants.
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
