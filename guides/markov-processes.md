<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Markov processes: state-transition models of repairable systems

## Problem and when to use it

Your system moves between discrete states at rates you can state,
components fail, are repaired, standbys switch in, and you need
availability/reliability *over time*, including transients, not just a
static probability. That memoryless, constant-rate world is exactly
Markov modelling, implemented here by New Supercab (§§1.1–1.2:
Kolmogorov equation; Taylor-series transient with scaling-and-squaring,
stationary solution by Gauss-Jordan inversion, and first-passage
indicators). Background:
[Markov chain](https://en.wikipedia.org/wiki/Markov_chain),
[Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering)
(Wikipedia). Tool: `cab-designer-new-supercab`; tool selection is in the
[reliability guide](assessing-system-reliability.md).

## When Markov fits: and when it does not

Fits: constant transition rates, discrete condition states, repair and
standby logic expressible as rates between states. Fails (use Petricab
instead): non-exponential delays, guards/priorities, shared-resource
queues, token logistics. Fails (use New Cabtree instead): a purely static
Boolean combination with no time evolution. Runbook 68's whole point is the
modelling discipline, rules to avoid errors, before any solver runs.

## The three Supercab routes (Manual §3)

1. **Direct matrix.** `Markov`: fill off-diagonal rates in `MAT`
   (diagonal recomputed), initial vector `INIT` (sums to 1), operational
   vector `ETAT`, mission time `T`. Read availability at `T`, asymptotic
   availability, MTTF, MTBF, MUT, MDT and the full time series. Solvers:
   exact transient (scaling-and-squaring Taylor, order 20–25),
   stationary system, MTTF from the fundamental matrix of working states,
   MTBF/MUT/MDT from asymptotic failure-boundary crossing frequency.
2. **Boolean generator.** `NON (Système Booléen)` (Boolean System): `n` elements with
   active rate, standby rate and OFF condition (0 = permanently active or
   a logical standby condition), plus a global success condition
   (e.g. `a * (b + c)`); `Actualiser` builds the 2^n-state matrix, rates
   commuting between active/standby per state.
3. **Architecture evaluation.** `Architecture`: subsystems as redundancy
   tables (with spares stock and turnaround logistics), internal logical
   Markov structures, or direct values, composed by one success
   equation; `Calculer` runs the chain, `Dessiner` builds
   `Architecture_Graphique`, `Rapport` exports Word/PDF. Cell UDFs
   (`=Markov(...)`, `=MarkovBooleen(...)`, `=Redondance(...)`,
   `=RedondanceComplete(...)`, `=EvaluerSystemeGlobal(...)`) cover the
   same ground formula-side.

## The two modelling lessons that make or break a study

**Group equivalent states (Runbook 30).** Runbook 30 evaluates a satellite
mechatronic system, 4 identical mechanisms, each with position sensor(s)
and drive electronics (rates: electronics 1000 fits, sensor 250 fits,
mechanism 200 fits; standby λON = 10·λOFF), against a reliability
objective of 0.87 at 10 years across six architectures (none; per-mechanism
electronics redundancy; global electronics+sensor redundancy; cold-standby
2oo3 blocks; cold-standby 4oo5 electronics with 1oo8 sensors nominally OFF;
same with 4oo8 OFF), then re-evaluates the chosen architecture in degraded
3-of-4-mechanisms operation. Its stated lesson: regrouping equivalent
states is *necessary* at this complexity, and automatic model generation
earns its keep. Apply it before the Boolean generator's 2^n explosion
forces your hand.

**Model the switching, not just the standby (Runbook 68).** Runbook 68's application
set is a checklist of where Markov models go wrong: cold standby 1oo2
*with switching delay*, the same commutated by a switch, shared resources
(one power converter feeding redundant chains), 3oo4 mechanism redundancy,
a communication system. A switch with a delay is an extra state/phase in
your chain, if your rates cannot express it, say the model assumes
instantaneous switching and record the assumption.

## Worked pattern (Supercab annex: hydraulic generation)

Success `a * (b + c)` at `T = 1000 h`: `a` main pumping (active repairable
1/2) → 0.998004; `b` backup pumping (passive-standby 1/2) → 0.996512;
`c` distribution (`c1*(c2+c3)`) → 0.994210; **global 0.997985**. Rates
behind those numbers are equation objects in extraction, read them from
the manual annex; reuse the *structure* (redundancy table + logical
structure composed by one equation), not the values.

## Cross-checks

- **EN 61508 architectures (Runbook 40):** evaluate the standard's safety-system
  architectures (sensors/processing/actuators, each with failure rate λ)
  by Markov modelling and confront PFD/PFH with the standard's own
  formulas, operating assumptions stated, the template for “textbook
  formula vs explicit state model” verification studies.
- **Runbook 16/Runbook 48:** the same constellation/architecture treated analytically,
  by Markov chains and by simulation, agreement across formalisms (and
  the analytic shortcut of Runbook 69 for a conservative first figure) is the
  study's credibility. See
  [Evaluating production and network systems](evaluating-production-and-network-systems.md).

Exit condition: availability/reliability named by regime (transient at
`T` vs asymptotic), MTTF/MTBF/MUT/MDT as applicable, state count and
grouping stated, switching/repair assumptions explicit.

## Pitfalls and abstention

- Memoryless rates fitted to wearing items: constant λ hides ageing,
  pair with Cabmodel degradation fits ([degradation guide](modelling-degradation-and-wear.md))
  or accept the approximation explicitly.
- Ungrouped Boolean state spaces explode combinatorially; group
  equivalents (Runbook 30) or decompose into Architecture subsystems.
- Exact solver settings (scaling counts, series order beyond “20 to 25”,
  any state limits) are partly lost in extraction:
  TODO / Unverified in source, Manual §1.2.

## Runbooks and examples for reference

- Runbook 16, Stratégie de déploiement d'une constellation de satellites [Deployment strategy for a satellite constellation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2016.pdf
- Runbook 30, Modélisation markovienne d'un système mécatronique (regroupement d'états) [Markov modelling of a mechatronic system (state grouping)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2030.pdf
- Runbook 40, Évaluation des architectures EN 61508 [Evaluating EN 61508 architectures]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2040.pdf
- Runbook 48, Évaluation d'une architecture (plusieurs outils) [Evaluating an architecture (several tools)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2048.pdf
- Runbook 68, Démarche de modélisation markovienne [Markov modelling approach]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2068.pdf
- Runbook 69, Disponibilité opérationnelle par formules analytiques [Operational availability by analytic formulas]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2069_0.pdf

## Concept references

Background reading (Wikipedia): [Markov chain](https://en.wikipedia.org/wiki/Markov_chain), [Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
