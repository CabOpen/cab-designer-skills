<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Fitting reliability models to test and field data: and designing the test

## Problem and when to use it

You have data, failures, suspensions, degradation readings, accelerated
tests, messy field returns, and need defensible reliability numbers:
fitted law, confidence intervals, extrapolated life at use conditions, and
a test plan that proves enough. The tool is `cab-designer-cabmodel`
(maximum likelihood via the hybrid `AlgoG` solver, censoring, acceleration
laws, Fisher intervals). This guide sequences the documented practical
works that teach each stage. Start from the [guide index](index.md).

## Step 1: Get the data model right (censoring first)

1. Classify every observation before fitting: exact failure, right
   censoring (suspended), left censoring, interval censoring between
   inspections (Cabmodel §2 step 2; interval syntax `t1;t2`).
2. Heterogeneous field data (Runbook 36: exploiting REX from heterogeneous
   environments/uses; Runbook 29: multiple degradation phenomena; Runbook 50:
   Bayesian REX exploitation with its limits stated), enter per-unit
   conditions/covariates, never pool raw times blindly.
3. Validate the whole pipeline on synthetic data first: Cabmodel's
   `Simuler Données` (Simulate Data) generates a Monte Carlo ALT set from known `DATA`
   parameters; if the fit cannot recover those, the problem is your setup,
   not the field data.

## Step 2: Fit candidate laws and select (Runbook 19/20/21/33)

1. Configure `Fitting`: reliability law (Weibull 2P/3P, exponential,
   lognormal, normal, Birnbaum-Saunders) or degradation process (Gamma,
   Wiener, inverse Gaussian, variance Gamma), time dynamics, and ticked
   acceleration laws (Cabmodel §2 step 1).
2. Runbook 19 fits mechanical reliability models to test/REX data; Runbook 20 is
   the Weibull fitting reference (characteristics + adjustment techniques);
   Runbook 21 covers accelerated testing and the Standard Accelerated Life
   model. Selection guide (Cabmodel §1.4): constant rate → exponential;
   fatigue/wear → Weibull 2P; scatter/minimum life → 3P; cyclic
   microcracks → Birnbaum-Saunders; multiplicative degradation →
   lognormal; noisy trajectories → Wiener; shocks → variance Gamma.
3. Physical failure rates, FIDES-style (Runbook 33): a Cox-type model
   `λ = λ₀·exp(ΣβᵢXᵢ)` over five contributors, temperature, thermal
   cycling, humidity, vibration level, electrical stress, with Arrhenius,
   Norris-Landzberg, Peck, Basquin and Eyring acceleration factors. Fit
   λ₀ and the β/acceleration parameters jointly to heterogeneous-condition
   data; test recoverability on simulated data first (Runbook 33's own method).
   This mirrors New Failcab's Fault-database bases (also FIDES-based).
4. Fit with `Optimiser (AlgoG)`; select by AIC/BIC (lower is better) and
   read B10/B50/MTTF. Runbook 39 warns about an apparent contradiction in
   acceleration factors for normal/lognormal laws, check the factor's
   definition before extrapolating.

## Step 3: Degradation → reliability and residual life (Runbook 44/45/51/53)

1. Fit the degradation process to trajectories (Cabmodel: stationary,
   power-law, or neural time scaling). Runbook 44 (stochastic degradation →
   predictive reliability model, offline/online before use) and Runbook 45
   (nonlinear accelerated degradation) are the templates; Runbook 51 applies
   the same construction to a battery/accumulator's degradation.
2. Set the failure threshold; `Calculer Survie & Weibull Équivalente` (Calculate Survival & Equivalent Weibull)
   yields mean residual life (MRE) and an equivalent Weibull `(β, η, R²)`.
   Runbook 53 builds a degradation model for accelerated-test equipment and
   converts it via an acceptability threshold. Runbook 24 (Bertholon railway
   ageing model, 4 parameters, two-phase wear used in rail) is a
   domain-specific alternative the sources document by title/objective,
   its equations are TODO / Unverified in source here.

## Step 4: Intervals, demonstrations and test design (Runbook 12/41/63/64/71/82/83)

1. Tick `Fisher` (Cabmodel §2 step 5; manual spells the dialog
   `0ptimisation`): table `INCERTITUDES` gives standard errors and
   bilateral intervals. Runbook 41 derives the confidence interval from the
   Fisher matrix at the MLE; Runbook 12 builds reliability estimators and
   intervals from statistical data generally; Runbook 54/83 estimate
   reliability *with* a confidence level (how many failures may be
   tolerated while claiming a reliability).
2. Demonstrate operational reliability (Runbook 63: forecast pre-exploitation
   and in-operation demonstrations); Runbook 71 implements and optimises an
   accelerated test campaign to show a product meets its mission *without*
   necessarily evaluating a success probability, read its framing before
   promising one.
3. Design the test before running it: Runbook 64 plans accelerated tests on
   wearing equipment by maximising the model likelihood of the planned
   observables (densities for exact, probabilities for censored data);
   Runbook 82 optimises the *sizing* of a reliability test; Runbook 43 optimises
   a present-day test procedure. Optimise durations/stress levels/sample
   sizes in `DATA`, criterion = information/likelihood objective.

Exit condition: fitted law + parameters, AIC/BIC comparison, Fisher
intervals at a stated confidence level, use-condition extrapolation with
its acceleration laws named, and (if designing tests) the optimised plan.

## Pitfalls and abstention

- A fitted law is only as good as its censoring coding and acceleration
  assumptions: record both with every quoted B10/MTTF.
- FIDES/Cox factors (Runbook 33) and Cabmodel acceleration laws overlap in name
  (Arrhenius, Peck, Basquin, Eyring, Norris-Landzberg), cite which
  implementation produced the numbers.
- Runbook PDFs embed the worked Excel files in the shop (Word) version; the free
  PDFs are the specification to follow, values in them are case-specific.

## Runbooks and examples for reference

- Runbook 12, Estimations de fiabilité [Reliability estimation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2012.pdf
- Runbook 19, Ajustement d'un modèle de fiabilité en mécanique [Fitting a reliability model in mechanics]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2019.pdf
- Runbook 20, La loi de Weibull [The Weibull law]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2020.pdf
- Runbook 21, Les essais accélérés [Accelerated tests]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2021.pdf
- Runbook 29, Exploitation d'un REX à dégradations multiples [Exploiting field returns with multiple degradations]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2029.pdf
- Runbook 33, Ajustement du modèle FIDES [Fitting the FIDES model]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2033.pdf
- Runbook 36, Exploitation d'un REX hétérogène [Exploiting heterogeneous field-return data]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2036.pdf
- Runbook 39, Facteur d'accélération (loi normale/lognormale) [Acceleration factor (normal/lognormal law)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2039.pdf
- Runbook 41, Intervalle de confiance par la matrice de Fisher [Confidence interval from the Fisher matrix]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2041.pdf
- Runbook 43, Optimisation d'une procédure d'essai [Optimising a test procedure]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2043.pdf
- Runbook 44, Processus de dégradation stochastique prédictif [Predictive stochastic degradation process]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2044.pdf
- Runbook 45, Dégradation non linéaire accélérée [Accelerated nonlinear degradation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2045.pdf
- Runbook 50, Exploitation d'un REX par méthodes bayésiennes [Exploiting field-return data by Bayesian methods]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2050.pdf
- Runbook 51, Fiabilité d'une batterie d'accumulateurs [Reliability of a battery pack]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2051.pdf
- Runbook 53, Plan d'essai accéléré sous dégradation [Accelerated test plan under degradation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2053.pdf
- Runbook 63, Démontrer une fiabilité en opération [Demonstrating reliability in operation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2063.pdf
- Runbook 64, Planification optimale d'essais accélérés (usure) [Optimal planning of accelerated tests (wear)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2064.pdf
- Runbook 70, Usure des composants électroniques [Wear of electronic components]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2070.pdf
- Runbook 71, Campagne d'essais accélérés de fiabilité [Accelerated reliability test campaign]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2071.pdf
- Runbook 82, Optimisation du dimensionnement d'un essai de fiabilité [Optimising the sizing of a reliability test]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2082_0.pdf
- Runbook 83, Estimation de la fiabilité avec niveau de confiance [Reliability estimation with a confidence level]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2083_0.pdf

## Concept references

Background reading (Wikipedia): [Accelerated life testing](https://en.wikipedia.org/wiki/Accelerated_life_testing), [Weibull distribution](https://en.wikipedia.org/wiki/Weibull_distribution), [Design of experiments](https://en.wikipedia.org/wiki/Design_of_experiments).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
