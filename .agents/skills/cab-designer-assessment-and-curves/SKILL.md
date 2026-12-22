---
name: cab-designer-assessment-and-curves
description: Use Cab Designer's Tools menu Assessment (evaluate one parameter configuration by calculation or simulation) and 2D/3D Curve (plot the Objective performance function against one or two real/integer parameters). Use for "evaluate this configuration", "what-if this single case", "show/sweep/plot the objective against X". Do not use to search for an optimum (use cab-designer-optimisation), to obtain a distribution (use cab-designer-simulation), or for multi-parameter tuning beyond the documented one/two-parameter curves.
metadata:
  scope: tool
  references: >-
    [User Manual EN §5.1-5.2 (p. 17)](https://cabinnovation.com/node/391) and
    [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
---

# Assessment and 2D/3D curves

Via "Tools" in the General menu, [Cab Designer](https://cabinnovation.com/node/391) provides two inspection tools
(§5, p. 17). Both are documented in a single short section each, so this
skill is intentionally narrow: it must not inflate them into search or
statistics features.

## When to use / when not to use

- **Use when:** one known configuration must be evaluated once (by
  calculation or by simulation, §5.1), or the performance function
  (`Objective`) must be visualised against one parameter (2D) or two
  parameters (3D), restricted to real or integer parameters (§5.2).
- **Do not use when:** values must be searched/optimised, wrong tool. When a
  distribution over random draws is required, simulation. When more than
  two parameters or non-real/integer parameters are needed for a curve,
  the manual documents no such mode; TODO / Unverified in source.

## Preconditions

- Excel with `Designer.xlam` open (§1.3) and a workbook that already defines
  the optimisation or simulation structure being assessed (§§2–3 tables):
  Assessment operates on "a parameter configuration in an `optimization`
  file" (§5.1); Curve plots the file's `Objective` (§5.2).

## Core workflow

1. **Assessment (§5.1).** "Tools" (General menu) → "Assessment": evaluate
   the chosen parameter configuration in an optimisation file, by
   calculation or by simulation. Exit condition: the single-configuration
   result (calculation value, or simulation statistic for that
   configuration) is reported back to the operator/agent for interpretation.
   TODO / Unverified in source: which cells/names the result is written to,
   §5.1 does not say; have the operator confirm on the live workbook rather
   than assuming `RESULT` semantics.
2. **Curve (§5.2).** "Tools" → "Curve": plot the performance function
   (`Objective`) as a function of one (2D) or two (3D) real or integer
   parameters. Exit condition: the curve/surface over the chosen
   parameter(s) is displayed for inspection (e.g. sanity-checking an optimum
   found by optimisation, or locating a promising region before a search).

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | one parameter configuration (optimisation file) | §5.1 |
| In | `Objective` performance function; 1–2 real/integer parameters | §5.2 |
| Out | single-configuration evaluation, by calculation or simulation | §5.1 |
| Out | 2D or 3D curve of `Objective` | §5.2 |

## Failure modes and abstention

- Assessment used as a hidden optimiser or Curve read as a proof of global
  optimality → stop: neither searches (§§5.1–5.2). Route to optimisation.
- Curve requested over binary/alphanumeric/permutation/combination/
  arrangement parameters → documented scope is "real or integer parameters"
  only (§5.2); abstain beyond that.
- Sampling density, ranges and result locations for either tool are not
  documented: TODO / Unverified in source, confirm with the operator/manual
  before prescribing them, and never fabricate defaults.

## References

- Routing and sequencing with optimisation/simulation:
  [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
- Grounding: User Manual EN §5.1–5.2 (p. 17), via
  [CAB Designer product page](https://cabinnovation.com/node/391).
