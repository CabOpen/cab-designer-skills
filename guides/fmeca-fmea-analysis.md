<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# FMECA / FMEA analysis: failure modes, effects and criticality, bottom-up

## Problem and when to use it

You know the components (or must list them) and need, for each one: how it
can fail, what happens at equipment/subsystem/system level, how likely and
how serious that is, and what to do about it. That inductive, bottom-up
analysis is the **FMECA** (Failure Modes, Effects and Criticality Analysis;
French **FMECA** when criticality is scored, the same Failcab workbook
serves both words). Background:
[Failure mode and effects analysis](https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis)
(Wikipedia). Tool: `cab-designer-new-failcab` (New Failcab V1); the
executable detail is that skill. Start from the
[guide index](index.md).

> Terminology (Runbook 42): risk identification is iterative, identify, rank by
> severity and/or occurrence probability, then treat by **prevention**
> actions (reduce probability) or **protection** actions (reduce severity).
> Runbook 42 distinguishes the *deductive top-down* route (from feared events to
> causes of any kind, the APR/Failcab functional analysis, fed by the
> 5 guide words) from the *inductive bottom-up* route (elementary component
> failures → equipment → subsystem → system effects), which is the FMECA
> route below, “notably when the elementary failure modes are known or
> imposed by standards”. Failcab's APR/FMECA vocabulary follows exactly
> this split.

## Step 1: Choose the format before touching the sheet

In Failcab's ribbon (`Étude > Format`, Study > Format, manual §2.2):

| Format | Use when |
| --- | --- |
| `FMECA Standard` | Fast, versatile hardware analysis: Système, Bloc, Composant, Mode de panne, Taux de panne, Effets, Observable, Criticité (System, Block, Component, Failure mode, Failure rate, Effects, Observable, Criticality) |
| `FMECA CEI 812` | General international industry/rail/energy framing, with Gravité (Severity), Probabilité (Probability) and resulting Criticité (Criticality) separated explicitly |
| `FMECA MIL-STD-1629A` | Aeronautics/space/defence: local effect, upper-level effect, end effect, and mode ratio |
| `FMECA Automobile` | AIAG-VDA automotive: G/O/D scoring with automatic IPR and residual IPR |
| `Nomenclature / Modes` | Building the component (BOM) list first, before enrichment |

## Step 2: Build the structure (columns A/B are automatic)

1. Open `Failcab.xlam`, choose language, tick FMECA (and `Exemple` only to
   learn the tool on its pre-filled study).
2. Build the tree with `+ Élément` (Add Element) / `+ Sous-élément` (Add Sub-element) / `+ Risque / Panne` (Add Risk / Failure);
   column A numbering (to 8 levels) is computed, never hand-edit it
   (`Renumber` after any manual edit). Runbook 42's bicycle brake and Runbook 3's
   mechatronic actuator chain (converter → computer → motor, position
   sensor) are the didactic templates: decompose until each leaf is a
   component whose failures you can enumerate.
3. For hardware FMECA, list components in the `Composant` column
   (e.g. “Condensateur C101 (tantale)”, “Diode D204”).

## Step 3: Enrich from the failure-mode libraries

1. `Données > Enrichir étude` (Data > Enrich study) → external `Fault database` base → pick
   Électronique / Mécanique / Fluidique (Electronics / Mechanics / Fluidics) workbook (bilingual FR/EN sheets;
   sources cited by the manual: FIDES 2022, MIL-HDBK-217F, IEC TR 62380,
   NPRD-2016, NSWC-11, OREDA, 62/35/36 modes by family set).
2. Validate column mapping; wildcard recognition (`*Condensateur*tantale*`)
   generates one line per failure mode with rate, % of mode, equipment
   effects, detection means and source.
3. Correct rates to your conditions: operating temperature and environment
   (Pi_E 1.0 fixed ground … 25.0 missile/launch in the manual's table) via
   the dynamic `Taux corrigé (h-1)` (corrected rate) column (Arrhenius between the 25 °C
   and 50 °C bases × Pi_E). Edit temperature per line for hot components.
   FIDES contributors (temperature, thermal cycling, humidity, vibration,
   electrical stress, Runbook 33) explain *why* these corrections exist; fitting
   them to your own data is Cabmodel territory
   ([fitting guide](fitting-reliability-and-test-data.md)).

## Step 4: Score, act, and watch the residual risk

- **CEI/Standard scoring:** enter criticity 1 (red/critical, corrective
  action mandatory), 2 (orange/major) or 3 (green/minor) per the manual's
  colour convention; MIL format additionally carries the mode ratio.
- **Automotive scoring:** integer Gravité × Occurrence × Détection (1–10)
  gives IPR automatically (≥100 red, 40–99 orange, <40 green); the
  residual `G′, O′, D′` / IPR columns prove the gain after actions.
- Record prevention/protection actions and their status
  (`A lancer` (To do) / `En cours` (In progress) / `Soldé` (Closed)). Runbook 3's table is the pattern: feared
  event → system effect → risk-reduction action (redundancy for a converter
  loss; breaker/fuse for an input short-circuit threatening the shared
  28 VDC bus).

## Step 5: Filter, synthesise, report

1. `Restitution > Filtrer (ET/OU)` (Reporting > Filter, AND/OR) extracts
   decision scopes to a fresh
   `Sel_hhmmss` sheet without touching the study (`;` AND, `|` OR;
   `Criticité=1`, `Criticité<=2 ; Etat des actions<>Soldé`,
   `IPR (G×O×D)>=100`, `Taux corrigé (h-1)>=1E-6` are the manual's
   documented examples; parent hierarchy is restored automatically).
2. `Restitution > Synthèse` (Reporting > Summary) pivots by a chosen column (detection means,
   alarm, owner, criticity), splitting `;`-separated alarms on request.
3. `Mise en page` then `Rapport Word / PDF` on the filtered sheet produces
   the deliverable dossier (cover, key indicators, critical points, full
   grid).

Exit condition: an FMECA whose every line carries mode, effects (to the
level your format separates), rate or score with its environment basis,
action + status, and a filtered report scoped to the decision at hand.

## When FMECA is not enough

- IPR/criticity are **prioritisation scores, not probabilities**: when the
  question becomes “probability of the feared event”, quantify with
  New Cabtree (cut sets, importance factors), see
  [Assessing system reliability](assessing-system-reliability.md).
- Rates are *consumed* here, not fitted: derive laws from test/field data
  with Cabmodel first (FIDES adjustment is Runbook 33).
- Dynamic behaviour (repair, spares, queues) belongs to Petricab/Supercab.

## Runbooks and examples for reference

- Runbook 3, Analyse de risques et évaluation de fiabilité d'un système mécatronique [Risk analysis and reliability assessment of a mechatronic system]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%203.pdf
- Runbook 42, AMDEC et analyses dysfonctionnelles (frein de vélo) [FMECA and dysfunctional analyses (bicycle brake)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2042.pdf

## Concept references

Background reading (Wikipedia): [Failure mode and effects analysis](https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis), [Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
