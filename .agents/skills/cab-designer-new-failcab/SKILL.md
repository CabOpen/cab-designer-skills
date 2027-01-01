---
name: cab-designer-new-failcab
description: Drive New Failcab Version 1 in Excel, guided APR (Preliminary Risk Analysis, 5 guide words) and FMECA/FMEA studies (CEI 60812, MIL-STD-1629A, Automobile AIAG-VDA/IPR), automatic hierarchical numbering, Fault database enrichment with Arrhenius temperature correction and Pi_E environment factors, custom formats, AND/OR multicriteria filtering (Sel_hhmmss tabs) and Word/PDF reporting. Use for "APR/HAZOP-style preliminary risk analysis", "FMECA/FMEA worksheet", "failure modes and rates for these components", "criticality 1 actions to close", or "automotive IPR ≥ 100 items". Do not use for quantified fault trees (use cab-designer-new-cabtree), Markov/Petri evaluation (use cab-designer-new-supercab or cab-designer-petricab), fitting reliability laws (use cab-designer-cabmodel; Failcab consumes published base rates), or optimisation (use cab-designer-optimisation).
metadata:
  scope: tool
  references: >-
    [New Failcab Manual FR §§1-8 and annex](https://cabinnovation.com/node/391) and
    [references/formats-databases-filters.md](references/formats-databases-filters.md).
---

# New Failcab V1: APR and FMECA/FMEA

New Failcab V1 is a self-contained Excel add-in (`Failcab.xlam`, ribbon
`Failcab`, plus right-click access) for two complementary analyses: APR at
project start (functional hazards, feared events, protective barriers) and
FMECA/FMEA in detailed design (per-component failure modes, effects,
rates) (§1.1). Also distributed integrated in [Cab Designer](https://cabinnovation.com/node/391) V4 preliminary
(downloads page) and standalone as `.xlam`; the manual states no server or
complex database is needed (§2.1).

## When to use / when not to use

- **Use when:** a risk-analysis worksheet must be built, enriched from
  failure-mode libraries, criticised, filtered and reported, APR with the
  5 guide words, or FMECA in Standard, CEI 812, MIL-STD-1629A or Automobile
  (automatic IPR) format (§§2.2, 4–6).
- **Do not use when:** probabilities must be *combined* logically, that is
  fault-tree quantification (New Cabtree); when time dynamics matter
  (Petricab/Supercab); when base failure rates must be fitted from test
  data (Cabmodel); or when design variables must be optimised.

## Preconditions

- Open `Failcab.xlam`; at the welcome screen choose language (Français,
  English, Español), tick APR or FMECA, optionally tick `Exemple` for a
  pre-filled study, then OK, the `Failcab` ribbon tab appears (§3.1).
- Keep the three sibling folders beside the program file: `Fault database\`,
  `Custom formats\` (holds `Formats_Perso.xlsx`), `User manuals\` (§2.1).
- Column A (number) is automatic (up to 8 levels), never edit it by hand;
  column B holds the indented title; analysis starts at column C (§3.2).

## Core workflow

1. **Choose the study format.** Ribbon `Étude > Format` (Study > Format): `APR Standard`
   (5-case help tooltip on `Evénements redoutés` (feared events), criticity colours 1/2/3),
   `FMECA Standard`, `FMECA CEI 812` (separate Gravité/Probabilité/Criticité),
   `FMECA MIL-STD-1629A` (local/upper/final effects, mode ratio),
   `FMECA Automobile` (automatic `IPR = G × O × D` and residual IPR), or
   `Nomenclature / Modes` (§2.2).
2. **Build the tree** with `+ Élément` (Add Element), `+ Sous-élément` (Add Sub-element), `+ Risque / Panne` (Add Risk / Failure),
   `Branche gauche (<-)` / `Branche droite (->)`, `Renumber` after manual
   edits, and `Import / Export` (e.g. reuse the APR functional tree for the
   FMECA, limited to level N) (§3.2). Criticity 1 red (critical, mandatory
   action), 2 orange (major), 3 green (minor) (§3.2).
3. **APR pass (§4):** list life phases/functions (levels 1–3); hover cell C1
   for the 5 guide words, absence of function, untimely operation, degraded
   operation, degradation of the environment, sensitivity to the environment
 , and add one risk line per relevant case (`+ Risque / Panne`); set
   criticity and observable symptoms (alarms/TM); record prevention/protection
   actions and status (`A lancer` (To do), `En cours` (In progress), `Soldé` (Closed)).
4. **FMECA enrichment (§5):** write component names in the `Composant`
   column; `Données > Enrichir étude` (Data > Enrich study) → option 1 (external `Fault database`
   base) → pick the Électronique/Mécanique/Fluidique (Electronics/Mechanics/Fluidics) workbook; validate column
   mapping (wildcards recognise e.g. `*Condensateur*tantale*`); one line per
   failure mode is generated (mode, rate, % of mode, equipment effects,
   detection means, source). Give operating temperature (°C) and environment:
   25 °C / Pi_E = 1 (Sol Fixe/GB) applies base rates directly; otherwise the
   dynamic `Taux corrigé (h-1)` (corrected rate) column applies Arrhenius interpolation
   between the λ25 °C/λ50 °C bases times Pi_E (1 = 1.0 … 7 = 25.0, table in
   references, §5.3). Edit the temperature per line to correct a single hot
   component.
5. **Automotive scoring (§6):** enter integer G, O, D (1–10); `IPR = G × O × D`
   auto-colours (≥ 100 red, mandatory action; 40–99 orange; < 40 green) and
   residual `G', O', D'`, IPR after actions show the gain.
6. **Customise, filter, report (§§7–8):** `Étude > Format` tools create/save
   custom column formats in `Custom formats\Formats_Perso.xlsx` (columns
   from C onward only); `Données > Dictionnaire` (Data > Dictionary) reuses entered values,
   `Remplacer (SI)` (Replace, IF) does conditional replacement;
   `Restitution > Filtrer (ET/OU)` (Reporting > Filter, AND/OR) extracts
   to a fresh `Sel_hhmmss` sheet without touching the main
   study (`;` = AND, `|` = OR, `= <> < <= > >=`, `*` wildcard; parent number/
   title restored automatically); `Restitution > Synthèse` (Reporting > Summary) pivots by a chosen
   column (splitting `;`-separated alarms on request); `Mise en page`
   (Page Layout) prints landscape, one page wide; `Rapport Word / PDF`
   (Word/PDF Report) emits `.docx`/`.pdf` with
   cover, KPI summary, critical points and the full grid. Exit condition:
   study filtered to the decision scope and report generated from that scope.

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | functions tree (cols A/B), feared events/failure modes, components | §§3–5 |
| In | `Fault database\` workbooks (FR/EN sheets), temperature, environment/Pi_E | §§2.1, 5 |
| Out | enriched FMECA lines, `Taux corrigé (h-1)`, criticity/IPR colours | §§5–6 |
| Out | `Sel_hhmmss` extracts, syntheses, Word/PDF dossier | §8 |

## Failure modes and abstention

- Hand-edited column A numbering → `Renumber` (§3.2); never renumber by typing.
- Component not recognised during enrichment → check the wildcard-mapped
  `Composant` text against the technology/mode wording of the base (§5.2
  step 3); do not invent a base rate. Bases and standards cited: FIDES 2022,
  MIL-HDBK-217F, IEC TR 62380, NPRD-2016, NSWC-11, OREDA (§5.1).
- Custom formats must never break columns A/B; reorganisation acts from
  column C only (§7).
- Exact Arrhenius interpolation formula is a live Excel formula in the sheet
  (editable per line, §5.3), not printed in text extraction,
  TODO / Unverified in source: read it from the generated column.

## References
- [references/golden-example.md](references/golden-example.md), one sanitised worksheet example with routing rationale and exit-condition artefact.

- [references/formats-databases-filters.md](references/formats-databases-filters.md)
, format catalogue, Pi_E table, database volumes, filter grammar, annexes.
- [references/runbooks.md](references/runbooks.md), Risk-analysis runbooks and examples: mechatronic Runbook 3, bicycle-brake FMECA Runbook 42.
- Worked FMECA/FMEA workflow: [FMECA/FMEA guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/fmeca-fmea-analysis.md).
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
