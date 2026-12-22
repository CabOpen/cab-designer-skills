<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Laws, outputs and named results (User Manual EN §§1.1, 3.2–3.4)

## Probability laws (20, as listed in §1.1 p. 4 and §3.2 p. 12)

Beta, Binomial, Chi square, Erlang, Exponential, Gamma, Geometric, Gumbel,
Hypergeometric, Lognormal, Normal, Normal Standard, Pareto, Pearson,
Poisson, Student, Triangular, Uniform, Gamma Variance, Weibull.

- Offered via drop-down in `RANDOM`; "the subject of complementary
  calculation functions accessible with those of the spreadsheet" (§3.2).
- The "Help" button displays the nature of each law's parameters (§3.2); the
  manual does not print parameter orders. TODO / Unverified in source for
  every per-law parameter list, and for "Gamma Variance" in particular.
- Presentation slide 14 lists the same families ("Chi-square" hyphenated
  there). Manual takes precedence on spelling where they differ.

## Requested result types (§§1.1, 3.3)

Mean/average value, standard deviation, quantiles, probability of exceeding
(or not exceeding) a threshold, with associated distribution curves where a
graph is requested. The quantile type or threshold value is entered in the
"Parameter" line (§3.3, p. 13). Derived named cells documented at p. 14:
`Var_1_Average`, `Result_1_Standard_deviation`, `Result_2_Quantile`,
`Result_below_threshold` (examples, not an exhaustive naming scheme).

## Worked example (§3.4, p. 14, condensed)

New-product launch: `Result = Number_of_sales * (Price - Cost_per_unit) -
Launching_cost`, with `Launching_cost` Triangular (3800 / 2000 / 4500),
`Price` Triangular (35 / 30 / 50), `Number_of_sales` Uniform (200 / 5000),
`Cost_per_unit` Normal (25 / 3). Requested: Average of Result with chart,
a Quantile (parameter 60), and `<` a threshold (parameter 0) reported as
"Risk of loss: 3 %". This shows the table layout (`RANDOM`, `RESULTS`/
`SIMULATION_RESULTS`, `Value` column) but the parameter column order per law
remains Help-button territory (TODO / Unverified in source).
