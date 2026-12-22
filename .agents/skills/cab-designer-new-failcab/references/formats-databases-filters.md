<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Formats, databases and filters (New Failcab Manual FR §§2, 5, 8)

## Study formats (§2.2)

| Format (menu) | Documented particularities |
| --- | --- |
| `APR Standard` | help tooltip (5 cases) on `Evénements redoutés` (feared events); criticity colours 1/2/3 |
| `FMECA Standard` | Système, Bloc, Composant, Mode de panne, Taux de panne, Effets, Observable, Criticité (System, Block, Component, Failure mode, Failure rate, Effects, Observable, Criticality) |
| `FMECA CEI 812` | explicit Gravité (Severity), Probabilité (Probability), resulting Criticité (Criticality) |
| `FMECA MIL-STD-1629A` | local / upper-level / end effects; mode ratio |
| `FMECA Automobile` | automatic `IPR = G × O × D` and residual IPR, coloured (AIAG-VDA / IATF 16949) |
| `Nomenclature / Modes` | component/BOM listing before enrichment |

## Fault database (§5.1; `Fault database\`, bilingual `Base_Modes_FR/EN` sheets)

| Workbook | Volume | Coverage (documented) |
| --- | --- | --- |
| `Base_Modes_Pannes_Electronique_FR_EN.xlsx` | 21 families / 62 modes | resistors, ceramic/tantalum/electrolytic capacitors, diodes, MOSFETs, optocouplers, regulators, DC/DC, op-amps, MCUs, FPGAs, Flash, crystals |
| `Base_Modes_Pannes_Mecanique_FR_EN.xlsx` | 12 families / 35 modes | ball/roller bearings, gears, shafts, springs, fasteners, welds, housings, linear guides, couplings, cables/pulleys |
| `Base_Modes_Pannes_Autres_Electromeca_Fluidique_FR_EN.xlsx` | 12 families / 36 modes | relays, contactors, switches, connectors, brushless/stepper motors, solenoid valves, hydraulic pumps, O-rings, sensors |

Each line gives the mode's failure rate at 25 °C and at 50 °C for that
technology; sources cited by the manual: FIDES 2022, MIL-HDBK-217F,
IEC TR 62380, NPRD-2016, NSWC-11, OREDA.

## Temperature/environment correction (§5.3)

Enrichment asks for operating temperature and environment; added columns
compute the corrected rate dynamically from λ25 °C, λ50 °C (Arrhenius),
temperature and Pi_E. Environment factors as documented:

| Choice | Pi_E | Domain |
| --- | --- | --- |
| 1, Sol Fixe / Laboratoire (GB) | 1.0 | protected indoor equipment (reference); at 25 °C base rates apply directly |
| 2, Sol Mobile / Véhicule (GM) | 4.0 | land vehicle / mobile / railway equipment |
| 3, Naval / Maritime (NS) | 5.0 | shipboard equipment |
| 4, Aéroporté Habitacle / Avionique (AIC) | 6.0 | pressurised bay / avionics |
| 5, Aéroporté Soute non pressurisée (AUF) | 12.0 | severe unpressurised bay |
| 6, Spatial / Orbite (SF) | 0.5 | satellite in orbit after burn-in |
| 7, Missile / Phase de lancement (ML) | 25.0 | extreme launch mechanical/vibration stresses |

The exact interpolation formula lives in the generated `Taux corrigé (h-1)`
column and is editable per line (manual example: set one regulator to
85 °C), TODO / Unverified in source for its printed form.

## Multicriteria filter grammar (§8.2)

`Restitution > Filtrer (ET/OU)` (Reporting > Filter, AND/OR) writes matches
to a new `Sel_hhmmss` sheet
(main study untouched; parent hierarchy restored). `;` = AND, `|` = OR;
operators `=`, `<>`, `<`, `<=`, `>`, `>=`; `*` text wildcard. Documented
examples: `Criticité=1` (Criticality=1); `Criticité<=2 ; Etat des actions<>Soldé`;
`Observable=*TM4* | Symptômes observables=*TM4*`;
`Taux corrigé (h-1)>=1E-6`; `IPR (G×O×D)>=100`. Extract sheets are full
Failcab sheets: `Mise en page` / `Rapport Word / PDF` run directly on them.

## Annex examples (condensed)

Attitude-control (AOCS) APR pre-filled by `Exemple`: multi-level functional
tree, several feared events per function, TM symptoms, barrier actions and
states (`Soldé` (Closed) / `En cours` (In progress) / `A lancer` (To do)). Thermal FMECA enrichment on an
avionics filter stage (65 °C, Pi_E = 6.0): tantalum capacitor C101 and
Schottky diode D204 enriched from the electronic base with λ25 °C, λ50 °C,
corrected rates and sources (RIAC FMD-2016, FIDES 2022), numeric rows are
in the manual annex table.
