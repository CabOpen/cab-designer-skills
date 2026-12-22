<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Modelling degradation and wear: from measurements to remaining life

## Problem and when to use it

Things wear out gradually, a battery fades, a bearing abrades, a coating
thins, a crack grows, and you must turn periodic measurements of that
wear into a reliability statement and a remaining-life estimate. That is
**stochastic degradation modelling**, the second Cabmodel branch
(`cab-designer-cabmodel`). Background:
[Wear](https://en.wikipedia.org/wiki/Wear),
[Tribology](https://en.wikipedia.org/wiki/Tribology),
[Fatigue (material)](https://en.wikipedia.org/wiki/Fatigue_(material)),
[Remaining useful life](https://en.wikipedia.org/wiki/Remaining_useful_life)
(Wikipedia). Start from the [guide index](index.md); fitting mechanics are
in the [fitting guide](fitting-reliability-and-test-data.md).

## Step 1: Pick the degradation process by the trajectory shape

Cabmodel's increments likelihood (§1.2.2) supports four processes; choose
by observed monotonicity and noise (selection guide §1.4):

| Process | Use it when |
| --- | --- |
| Gamma | Strictly monotone, irreversible wear (abrasion, erosion, material loss); increments stay positive |
| Inverse Gaussian | Strictly monotone wear needing the exact first-passage (threshold-crossing) reliability in closed form |
| Wiener | Local reversibility / measurement noise around a drift (quasi-monotone trajectories, metrology noise) |
| Variance Gamma | Shock-loaded damage: jumps plus heavy tails (subordinated Brownian-with-drift) |

The fitted-model plot makes the diagnostic explicit: strictly monotone
(100 % of increments ≥ 0), quasi-monotone within the manual's recoil bound,
or non-monotone, read it before trusting a monotone process.

## Step 2: Pick the time kinetics

How wear rate evolves with (equivalent) age (Cabmodel §1.2.3):

- **Stationary**, constant rate; one wear-speed parameter. Abrasive
  steady wear, stable drift at fixed stress.
- **Power law**, rate evolves as a power of age; the exponent has direct
  physical reading: =1 stationary-linear, <1 decelerating (running-in,
  passivation), >1 accelerating (crack propagation by the Paris law,
  film-rupture wear, advanced thermomechanical fatigue).
- **Neural kinetics**, non-parametric rate/shape functions
  (`1→3→2` for Gamma/Wiener rate+exponent; `1→H→4` for variance Gamma)
  when no simple equation fits.

Acceleration (temperature, vibration, humidity, cycling) re-scales time
into equivalent time via the §1.3 law catalogue (Arrhenius,
Norris-Landzberg, Peck, Basquin, Eyring, Coffin-Manson), the same laws
as in the [stress-testing guide](stress-testing-a-system.md), where Runbook 53's
temperature+vibration plan is the worked template.

## Step 3: Fit, then convert degradation to reliability

1. Configure `Fitting` (process + dynamics + acceleration laws, sample
   size, measurement points), enter trajectories, click `Optimiser (AlgoG)`
   (MLE on increments). Validate on `Simuler Données` (Simulate Data) synthetic data first
   when the pipeline is new.
2. Set the failure threshold (the degradation level you call failure) and
   run `Calculer Survie & Weibull Équivalente` (Calculate Survival & Equivalent Weibull): reliability is the
   first-passage distribution, marginal CDF (Gamma), exact expression
   (inverse Gaussian), or Monte Carlo with 1,500 replicates (Wiener/neural).
3. Read the **mean residual life (MRE)** by integrating that reliability,
   and the equivalent Weibull `(β, η)` by least squares on linearised
   Weibull paper with its `R²`, the bridge back to ordinary reliability
   language. Runbook 44/45 build exactly this degradation→predictive-reliability
   model (offline before use; nonlinear accelerated form in Runbook 45).

**Worked pattern (Runbook 51, battery):** lithium-ion capacity fade tracked at
several temperatures and depths of discharge, ignoring an initial ~10 %
storage/first-cycle transient; a non-stationary Gamma process accelerated
by temperature and DOD is fitted, then remaining life is estimated for a
battery at 30 °C / 50 % discharge sitting at 70 % capacity with a 50 %
minimum for the application. Same moves, your threshold and conditions.

## Step 4: When wear is not a trajectory: life-phase laws (Runbook 24/37/70)

Not every ageing story is measured degradation:

- **Bertholon model (Runbook 24, railways):** 4-parameter two-phase ageing,
  constant failure rate, then a rising-rate (Weibull) phase after time T,
  fitted to (here simulated) field data; a 7-parameter three-phase
  extension covers the full bathtub curve. Use when only lifetimes exist
  but the hazard clearly changes regime.
- **Runbook 37 (non-repairable replacement):** mortality-law fitting from field
  data plus the optimal replacement instant, the decision endpoint of a
  degradation/life model (see the
  [maintenance guide](optimising-maintenance-and-spares.md)).
- **Runbook 70 (electronic wear):** taking component wear into reliability
  estimates, the check that constant-rate (exponential) electronics
  assumptions are not silently expiring.
- **Multiple phenomena (Runbook 29):** field data with several simultaneous
  degradation mechanisms must be modelled as such (competing processes
  per mechanism, then combined); a single pooled process hides which
  mechanism kills first. Equations are in the Runbook, cite it for specifics.

## Pitfalls and abstention

- Threshold choice *is* the reliability definition: quote it with every
  MRE/Weibull-equivalent figure (50 % capacity in Runbook 51's case).
- Extrapolating a fitted kinetics law beyond observed ages/stresses,
  especially power-law exponents > 1, is the classic wear-model failure;
  flag the observed range beside any remaining-life claim.
- Wiener vs Gamma is a measurement question, not a taste question: noisy
  readings on a monotone process fitted as Gamma will bias the rate;
  use the monotonicity diagnostic from Step 1.
- Exact process densities/transitions are equation objects in the manual
  extraction: TODO / Unverified in source, read them in Cabmodel/manual
  PDF rather than reconstructing formulae.

## Runbooks and examples for reference

- Runbook 24, Modèle de Bertholon et vieillissement 3 phases [Bertholon model and three-phase ageing]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2024.pdf
- Runbook 29, Exploitation d'un REX à dégradations multiples [Exploiting field returns with multiple degradations]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2029.pdf
- Runbook 37, Remplacement de matériels non réparables [Replacement of non-repairable items]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2037.pdf
- Runbook 44, Processus de dégradation stochastique prédictif [Predictive stochastic degradation process]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2044.pdf
- Runbook 45, Dégradation non linéaire accélérée [Accelerated nonlinear degradation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2045.pdf
- Runbook 51, Fiabilité d'une batterie d'accumulateurs [Reliability of a battery pack]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2051.pdf
- Runbook 53, Plan d'essai accéléré sous dégradation [Accelerated test plan under degradation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2053.pdf
- Runbook 70, Usure des composants électroniques [Wear of electronic components]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2070.pdf

## Concept references

Background reading (Wikipedia): [Wear](https://en.wikipedia.org/wiki/Wear), [Tribology](https://en.wikipedia.org/wiki/Tribology), [Fatigue (material)](https://en.wikipedia.org/wiki/Fatigue_(material)), [Paris' law](https://en.wikipedia.org/wiki/Paris%27_law), [Remaining useful life](https://en.wikipedia.org/wiki/Remaining_useful_life), [Prognostics](https://en.wikipedia.org/wiki/Prognostics).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
