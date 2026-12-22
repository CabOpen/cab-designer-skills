<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Coupled workflows (User Manual EN §4, pp. 15–16; §5.4, p. 20)

## Detection and prompt

- "When a simulation is launched, the name `Monte_Carlo_Simulation = true`
  is created in the corresponding file." (§4, p. 15.)
- If that file is used for optimisation, "the software detects it and asks
  the user if they wish to be coupled with the simulation and, if so, with
  what number of simulations per evaluation." (§4, p. 15.)
- Criterion examples: an average value, or a quantile Qα with probability α
  of not being exceeded (§§1.1, 4). Presentation slide 16 adds probability
  of exceeding a threshold; the manual §4 text names mean/quantile.

## Rough-then-fine evaluation on a mean (§4, p. 16)

- Optional inputs: a minimum number of simulations and a risk level for
  inappropriate rejection of candidates.
- Documented magnitudes: rough assessments of 50 simulations followed by
  assessments of up to 10,000; optimisation time divided "by a number
  ranging from 15 to 60, depending on the problem being addressed and the
  chosen risk level".
- Presentation slide 17 instead cites an "OCBA principle", ratio 10 to 50
  (16.5 in the study: 2 hours to 7 minutes), and a typical uncoupled cost of
  5,000 evaluations × 5,000 simulations = 25 million. Both sets of figures
  are recorded in the parent skill with sources; reconciling them is
  TODO / Unverified in source (extraction summary, question 4).

## Worked example (§4, pp. 15–16)

Optimising the inventory of three product types: procurement cost and
selling price are random variables under different distributions; expected
profit is the criterion; stock quantities carry two constraints. The user
first specifies simulations per assessment; on the mean, additionally the
minimum-simulations/risk inputs for the optimised coupling.

## §5.4 variant (p. 20)

"The 'Monte Carlo Simulation Optimisation Coupling' option allows you to
define a calculation file as a simulation file by creating the name:
`Optimisation_Simulation_Coupling = 1`. This option is particularly used
with interface files for external applications." This is a distinct defined
name from `Monte_Carlo_Simulation = true`; the manual does not state that
they are interchangeable, treat them as documented for their respective
paths (workbook simulation vs. external-interface files).
