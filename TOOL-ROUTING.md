<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Tool routing: which Cab Designer skill, when

[Cab Designer](https://cabinnovation.com/node/391) Version 2 is one Excel add-in (`Designer.xlam`) with General,
Optimisation and Simulation menus (User Manual EN §1.3, p. 5). The skills in
this repository mirror those documented workflows. This page decides between
them and sequences multi-tool work.

## Decision table

| User request | Skill | Why / why not the others |
| --- | --- | --- |
| "Find the best X (maximise/minimise) subject to constraints" over spreadsheet parameters | cab-designer-optimisation | Deterministic performance function in cells. Not simulation: no random variables are documented as needed. Not coupling: the criterion is not a simulation result. |
| "Fit a probabilistic/degradation/reliability model to data; give confidence intervals" | cab-designer-optimisation (maximum-likelihood reference) | Manual §2.3: maximum-likelihood adjustment, `{=Fisher_matrix}`, Wald intervals. |
| "What distribution / mean / quantile / exceedance probability does this calculation produce when inputs are random?" | cab-designer-simulation | Monte Carlo over named laws (§3). Not optimisation: nothing is being chosen yet, one configuration is characterised. |
| "Optimise X when the objective depends on random inputs" (mean profit, quantile Qα, loss probability) | cab-designer-optimisation-simulation-coupling | Criterion is a simulation result (§4). Requires both optimisation and simulation skills first. |
| "The calculation lives in GRIF / Xfoil / another Windows program; drive it from Cab Designer" | cab-designer-external-interface | Sequential `Write`/`Read`/`Launch`/`LaunchWait`/`Wait`/`Calculation` columns (§5.3). Combine with optimisation, simulation or coupling as the outer loop. |
| "Evaluate this one configuration once" / "show me the objective surface" | cab-designer-assessment-and-curves | Assessment evaluates one configuration by calculation or simulation (§5.1); Curve plots the performance function against one or two real/integer parameters (§5.2). Neither searches. |
| "Probability of this feared event? Minimal cut sets? Which basic event dominates?" | cab-designer-new-cabtree | Static Boolean FTA to a Top Event (CEI 61025), exact repeated-event handling, MCS + importance factors. Not Petricab/Supercab: no time dynamics, repairs or resources over a mission. |
| "Markov model: availability at T, asymptotic availability, MTTF/MTBF/MUT/MDT, k/n redundancy with repair/standby/spares?" | cab-designer-new-supercab | Constant-rate state-transition evaluation (direct matrix, Boolean generator, Architecture) plus its UDF library. Not Cabtree (static, no repair over time); not Petricab (no non-exponential delays/guards). |
| "Dynamic discrete-event system: repairers, stocks, production line, queues, timed transitions, mean availability over a horizon?" | cab-designer-petricab | Stochastic Petri nets simulated by Monte Carlo (`Resultats_MC` gives *mean* availability `E[A]`, not point availability). Not Supercab when delays are non-Markovian or guarded/prioritised. |
| "Fit a reliability/degradation law to ALT or field data (censored); extrapolate to use conditions with an acceleration law; remaining life?" | cab-designer-cabmodel | MLE fitting (`AlgoG`) of the documented law/acceleration catalogue, AIC/BIC selection, Fisher intervals. Not the evaluation tools above: Cabmodel *identifies* laws, they *evaluate* given laws. |
| "APR with guide words, or an FMECA/FMEA worksheet (CEI 812, MIL-STD-1629A, Automobile IPR)? Failure-mode library enrichment? Criticality-1 open actions?" | cab-designer-new-failcab | Worksheet risk analysis with hierarchical numbering, Fault database rates (Arrhenius/Pi_E correction) and ET/OU extraction. Not quantification: Failcab does not combine modes into a Top Event probability (Cabtree) or propagate dynamics (Supercab/Petricab). |
| "Author / validate a new skill in this repository" | skill-creator (`scope: repo`) | Repository process only; contains no Cab Designer behaviour. |

**Suite composition (downloads page, corroborated by Cab Designer V3 manual
§5.1):** the V3 complete suite integrates New Cabtree, New Supercab,
Petricab and Cabmodel; the preliminary V4 additionally integrates New
Failcab natively. Standalone `.xlsm`/`.xlam` packages of each module are
also offered. Licence keys arrive by e-mail and macro files must be
unblocked before use; V4-specific behaviour beyond that composition statement
is `TODO / Unverified in source` (no V4 manual supplied).

## When NOT to use a tool skill

- Do not use optimisation to characterise uncertainty, that is simulation;
  do not use simulation to choose between alternatives, that is
  optimisation (or coupling, if the choice criterion is stochastic).
- Do not use the external interface when the whole calculation already lives
  in the workbook: the manual presents it for applications "external to the
  Excel environment" (§5.3, p. 18).
- Do not use Assessment/Curve as a substitute for a search: Curve is display
  only, and Assessment evaluates a single configuration (§5.1–5.2).
- Do not use a dependability *evaluation* tool (Cabtree,
  Supercab, Petricab, Failcab) to fit laws to test data, nor Cabmodel to
  evaluate a system architecture/combination, identification and evaluation
  are different steps, in that order.
- Do not treat Failcab criticity colours or automotive IPR scores as
  probabilities, or Petricab's mean availability `E[A]` as point
  availability at instant `t` (Petricab Manual §5.1 says so explicitly).
- Do not invent a use for any other menu, function or law: menus are General,
  Optimisation and Simulation only (p. 5), and the law list is the 20 names in
  §1.1/§3.2, including the undefined-in-source "Gamma Variance" (see
  [extraction-summary.md](extraction-summary.md), question 7).

## Multi-tool workflows (documented)

1. **Simulation → coupling.** Run a simulation file first; it creates
   `Monte_Carlo_Simulation = true`. Re-using that file for optimisation makes
   Cab Designer offer coupling and ask for the number of simulations per
   evaluation (Manual EN §4, p. 15). On a mean criterion, optionally give a
   minimum number of simulations and a risk level for the optimised
   rough-then-fine evaluation (p. 16).
2. **External application → optimisation/simulation.** Declare the interface
   (`External_Application = 1`, §5.3), build the action columns, then run the
   ordinary optimisation or simulation; each evaluation executes the columns
   in order. Worked examples: Xfoil drag minimisation at CL = 0.5 from Naca
   0010 (pp. 18–19) and GRIF/MOCA-RP satellite-constellation deployment
   (p. 19), which returns its result in `Result_value`.
3. **External Monte Carlo application → optimiser.** If the external program
   itself performs the Monte Carlo simulations (e.g. GRIF/Moca RP), declare
   the workbook an external interface (`External_Interface = True`,
   §5.3, p. 19) and expose the evaluation as `Result_value`.
4. **Optimisation → assessment/curve.** After a run, use Assessment to
   re-evaluate the chosen configuration and Curve to inspect the performance
   function around it (§5.1–5.2). These verify/display; they do not re-search.

## What these skills can and cannot drive

Cab Designer is driven through the Excel GUI after opening `Designer.xlam`
(V2, §1.3) or the V3/module `.xlsm` packages (downloads page; V3-manual
§§1.2–1.3 prerequisites, trusted locations, language and licence activation).
**No standalone command-line interface, headless mode, scripting
API or file-format specification beyond the named tables defined below is
documented in the sources.** TODO / Unverified in source: any automation
beyond GUI operation and the documented defined names, confirm with CAB
Innovation (Manual §§1–5; Presentation slide 12 mentions coupling to other
software "via their command prompt", i.e. the external program's prompt, not
a Cab Designer CLI).

Accordingly, an agent using these skills can verifiably:

- prepare and check workbook structures, `DATA`, `RESULT`/`Objective`,
  `RANDOM`, `SIMULATION_RESULTS`, external-interface action columns, and
  the formulas/defined names the manual prescribes;
- give exact, menu-by-menu run instructions for a human operator, with the
  expected artefacts (updated `Init/End`, result cells, graphs, `Result_value`);
- interpret returned results and iterate (reset vs. warm start, loop counts,
  simulations per evaluation).

An agent must not claim to have run Cab Designer headlessly, and must abstain
(`TODO / Unverified in source`) on any step the manual does not describe.
