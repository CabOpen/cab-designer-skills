---
name: cab-designer-cabmodel
description: Drive Cabmodel in Excel, maximum-likelihood fitting of reliability and stochastic-degradation models to accelerated-life/stress-test (ALT) or field-return (REX) data with censoring, physical acceleration laws (Arrhenius, Norris-Landzberg, Peck, Basquin, Eyring, Coffin-Manson), AIC/BIC selection, B10/B50/MTTF and residual-life (MRE) metrics, Fisher confidence intervals, and 0-to-2-hidden-layer neural-network metamodels via RN_Predict. Use for "fit this Weibull/lognormal law to censored failures", "accelerated test extrapolation to use conditions", "degradation trajectories, threshold crossing and remaining life", or "train this neural metamodel". Do not use for static fault trees (use cab-designer-new-cabtree), Markov/Petri evaluation (use cab-designer-new-supercab or cab-designer-petricab), APR/FMECA risk sheets (use cab-designer-new-failcab), or generic optimisation searches (use cab-designer-optimisation).
metadata:
  scope: tool
  references: >-
    [Cabmodel Manual FR §§1-2 and annex](https://cabinnovation.com/node/391) and
    [references/models-acceleration-metrics.md](references/models-acceleration-metrics.md).
---

# Cabmodel: reliability fitting, degradation and neural metamodels

Cabmodel estimates physical and stochastic parameters by maximum likelihood
(MLE) coupled to the hybrid genetic solver `AlgoG`, for two data families:
accelerated life tests (ALT, controlled, aggravated conditions) and
operational field return (REX), covering exact failures, right/left/interval
censoring, and continuous degradation indicators (§1.1). Formulae are
equation objects in the manual extraction: cite sections, abstain on
transcription.

## When to use / when not to use

- **Use when:** observations (times-to-failure possibly censored, or
  degradation trajectories) must be turned into fitted laws and extrapolated
, via acceleration equivalence, to nominal/use conditions; or a response
  surface must be metamodelled by a small neural network (§§1.1–1.3, 1.6).
- **Do not use when:** a system architecture must be evaluated from already
  known component laws (Cabtree/Supercab/Petricab), or when a decision
  variable must be optimised against a spreadsheet criterion, that is Cab
  Designer optimisation, which fitting *uses internally* (`AlgoG`) but does
  not replace.

## Preconditions

- Excel workbook; route at launch: `Fitting` for Reliability & Degradation,
  `Neural Networks` for the neural branch; choose language (English, French,
  Spanish); the manual checkbox (`CheckBox1`) opens the manual PDF in the
  environment language (§2 step 1).
- The active sheet is auto-sized and formula-filled; if the sheet is not
  blank a new workbook is generated (§2 step 1), work on the generated
  sheet, do not paste structure over an existing sheet.

## Core workflow

1. **Configure the branch.** Reliability & Degradation: statistical law
   (reliability, exponential, Weibull 2P/3P, lognormal, normal,
   Birnbaum-Saunders; degradation, Gamma, Wiener, inverse Gaussian,
   variance Gamma), acceleration laws to tick (Arrhenius, Coffin-Manson,
   Norris-Landzberg, Peck, Basquin, Eyring), sample size and measurement
   points per component, time dynamics (stationary, power law `b(t)`, or
   neural). Neural Networks: inputs/outputs/nodes/activation (§2 step 1).
2. **Enter or simulate data** (§2 step 2). Columns sized per model/covariates.
   Reliability censoring syntaxes: none, right, left, interval
   `t1;t2` / `t1,t2` / `t1-t2` (parsed by `EXTRAIRE_BORNE_T`). Or click
   `Simuler Données` (Simulate Data) for a Monte Carlo synthetic ALT set calibrated on the
   `DATA` initialisation to verify MLE/`AlgoG` convergence before trusting
   real data.
3. **Fit.** `Optimiser (AlgoG)` maximises global log-likelihood (or minimises
   SSE for neural nets); read AIC/BIC and B10/B50/MTTF immediately (§2 step 3;
   metrics defined §1.2). Select between competing laws by lower AIC/BIC
   (§1.5), formula objects for the criteria themselves are TODO / Unverified
   in source.
4. **Degradation decision step (step 3 bis).** Set critical threshold, initial
   level and target use constraints; `Calculer Survie & Weibull Équivalente` (Calculate Survival & Equivalent Weibull)
   gives mean residual life (MRE), equivalent-Weibull parameters by least
   squares on linearised Weibull paper, and fit quality `R²`. Reliability
   from degradation: marginal CDF for Gamma, Monte Carlo (1500 replicates)
   for Wiener/neural, exact expression for inverse Gaussian (§1.2.4).
5. **Plot.** `Tracer Graphiques`: fitted `R(t)` overlaid on Kaplan-Meier
   empirical points (reliability); trajectories, fitted-model simulated
   trajectory and automatic monotonicity diagnostic, strictly monotone if
   100 % of increments `ΔZ ≥ 0`, quasi-monotone within the manual's recoil
   bound (value is an equation object, TODO / Unverified in source),
   non-monotone otherwise (§2 step 4).
6. **Uncertainty.** At chosen confidence level (90 % by default), tick
   `Fisher` in the `0ptimisation` window [sic, manual spelling with a zero]
   to fill table `INCERTITUDES`: standard errors and bilateral intervals
   `[IC Lower ; IC Upper]` from Fisher-information inversion; neural branch
   projects `[IC_Inf, IC_Sup]` residual bounds on observations (§2 step 5).
7. **Report.** `Générer Rapport` (Generate Report) (`GenererRapportCabModel`) drives Word in
   the background and saves `.docx` and `.pdf`: header, covariates/parameters,
   metrics (likelihood, AIC, BIC, B10/B50/MTTF/MRE), high-resolution active
   Excel charts (§2 step 6). Exit condition: fitted parameter set + metrics +
   intervals, with data/censoring/acceleration choices recorded for audit.

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | law, acceleration laws, sample/measurement sizing, dynamics | §2 step 1 |
| In | failure/degradation data with censoring syntax / `Simuler Données` | §2 step 2 |
| Out | `DATA` parameters, log-likelihood, AIC/BIC, B10/B50/MTTF | §§1.2, 2 step 3 |
| Out | `INCERTITUDES` (Std Err, `[IC Lower ; IC Upper]`) via Fisher | §2 step 5 |
| Out | MRE, equivalent Weibull `(β, η)`, `R²`; `.docx`/`.pdf` report | §§1.2.4, 2 steps 3bis/6 |

## Failure modes and abstention

- Fit will not converge → first validate the pipeline on `Simuler Données`
  synthetic data with known `DATA` parameters (§2 step 2); only then suspect
  the real data/censoring coding.
- Interval syntax silently mis-parsed → use exactly `t1;t2` (documented
  tolerated separators) and confirm via `EXTRAIRE_BORNE_T` behaviour (§2 step 2).
- Wrong acceleration law for the mechanism → use the selection guide (§1.4:
  e.g. Birnbaum-Saunders for cyclic microcrack growth, Wiener for noisy
  trajectories, variance Gamma for shocks), do not stack every law.
- Exact likelihood, acceleration and neural formulae are equation objects:
  TODO / Unverified in source, never reconstruct them from memory; cite the
  section and read values in the workbook/manual PDF.

## English technical note (delta)

CAB technical note NT-CAB-MOD-2026-010 (25 Nov 2026, [Technical_Note_CABMODEL_v1_EN.pdf](https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_CABMODEL_v1_EN.pdf)) and the RAMS working-group presentation ([Modelisations_Taux_Defaillance_Non_Constant_Cabmodel.pdf](https://cabinnovation.com/telechargements/notes_techniques/Modelisations_Taux_Defaillance_Non_Constant_Cabmodel.pdf), 16 slides, French) add four deltas to the manual-based workflow:

- **Norris-Landzberg + Ramp** is a seventh acceleration variant, `FA_NL_Ramp = FA_NL × [(dT/dt)_stress / (dT/dt)_use]^p_ramp`, for ramp-rate-sensitive thermal shocks.
- The Wiener-process first-passage reliability is computed by built-in Monte Carlo with **1,500 replicates** (vendor-stated), where Gamma and inverse-Gaussian conversions are analytical.
- Automatic monotonicity diagnostics classify increments as strictly monotone, quasi-monotone (≤5% reversal) or non-monotone, guiding process choice before fitting.
- The presentation frames the residual-life result as predictive maintenance: from a measured degradation `z₀`, `MRE = ∫ R(u | z₀) du`, with the equivalent Weibull `(β_eq, η_eq, R²)` made directly injectable into fault-tree and Petri-net studies, replacing a constant failure rate summed over a series system with the product of time-dependent reliabilities. Demo: [Cabmodel demo](https://www.youtube.com/watch?v=6rplvJXccN0).

## References
- [references/golden-example.md](references/golden-example.md), one sanitised ALT fitting example with routing rationale and exit-condition artefact.

- [references/models-acceleration-metrics.md](references/models-acceleration-metrics.md)
, model catalogue, acceleration library, B-metrics, neural architectures
  and activations, annex examples.
- [references/runbooks.md](references/runbooks.md), runbook-grounded fitting/test-design patterns (FIDES Runbook 33, Weibull Runbook 20, degradation Runbook 44/45/51, Fisher Runbook 41).
- Worked degradation/wear workflow: [modelling degradation and wear guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/modelling-degradation-and-wear.md).
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
