<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Agent guidance: cab-designer-skills

## What this repository is for

This repository makes the **[CAB Designer](https://cabinnovation.com/node/391) Suite** usable from a coding agent. The goal is practical: to help users set up their project spreadsheets quickly and easily, so their time goes into engineering decisions rather than tool mechanics.
It contains **skills** (`.agents/skills/*/SKILL.md`) that teach an agent how
to prepare, drive and interpret each documented CAB Designer workflow, plus
**use-case guides** (`guides/`) that sequence the tools for a concrete design
case. It does **not** contain CAB Designer itself: no licence, installer or
manual is redistributed here, the operator's machine runs Excel with the
suite installed (see Prerequisites). If your harness does not load skills,
read the relevant `SKILL.md` files directly; the repository is
harness-agnostic.

## Prerequisites (operator machine, before any suite task)

- Windows 10/11 (64-bit recommended) and Microsoft Excel 2016, 2019, 2021 or
  Microsoft 365 (Cab Designer V3 manual §1.2).
- Macros enabled (File/Options > Trust Centre > Macro Settings > Enable VBA
  macros; on a French UI: Fichier/Options > Centre de gestion de la
  confidentialité > Paramètres des macros > Activer les macros VBA) and the
  install folder added under Trusted Locations (Emplacements approuvés),
  subfolders approved (V3 §1.2).
- Downloaded packages (`.zip` archives; module formats per the English technical notes, the downloads page badges say `.xlsm`, notes prevail): unblock the file (right-click >
  Properties > Unblock; on a French UI: Propriétés > Débloquer) before first
  use (downloads page).
- A Cab Designer licence, bought from CAB Innovation's shop
  (https://www.cabinnovation.com/shop/); the personal key is sent by
  e-mail and entered at first launch; choose
  the working language (Français/English/Español) at the welcome dialog
  (V3 §1.3, downloads page). V2 used `Designer.xlam`; V3/modules are `.xlsm`.
- An examples/demo workbook to sanity-check reproduction before trusting a
  new model (Examples command, “General” menu). Vendor demo videos and the
  MDO Interface Kit workbooks are linked from the downloads page.

## Getting the skills into your study project

Consumers install with `vercel-labs/skills` (Node.js ≥ 22.20); full
instructions, project-vs-global semantics and troubleshooting are in
[INSTALLING-SKILLS.md](INSTALLING-SKILLS.md):

```bash
# Preview what this repository offers
npx skills add CabOpen/cab-designer-skills --list
# One suite skill into this project
npx skills add CabOpen/cab-designer-skills --skill cab-designer-simulation -a opencode
# All suite skills, user-wide (exclude the repo-only authoring skill)
npx skills add CabOpen/cab-designer-skills --skill '*' --exclude skill-creator -g -y
```

Note: the installer's own “scope” (project vs global) is unrelated to this
repository's `metadata.scope` (`tool`/`repo`); select by skill name as above.

## Choosing the tool for a request

Start from the catalogue in [README.md](README.md#the-skills), the
decision table in
[TOOL-ROUTING.md](TOOL-ROUTING.md) and the worked
cases in [guides/index.md](guides/index.md). In short:

| Request shape | Skill(s) | Worked guide |
| --- | --- | --- |
| Best values for a spreadsheet criterion under constraints | cab-designer-optimisation | designing a drone |
| Distribution/quantile/loss-risk of one configuration | cab-designer-simulation | any case, Step “uncertainty” |
| Optimise a simulation statistic (mean, Qα, loss probability) | cab-designer-optimisation-simulation-coupling | planning a market garden; project slots in planning-a-project |
| Calculation lives in GRIF/Xfoil/other Windows code | cab-designer-external-interface | simulating a constellation (Route A); drone aerodynamics |
| One-off evaluation, or plot the objective vs 1–2 parameters | cab-designer-assessment-and-curves | sensitivity checks in most guides |
| Feared-event probability, cut sets, dominant basic events | cab-designer-new-cabtree | assessing system reliability |
| Markov availability, MTTF/MTBF, k/n redundancy with repair/spares | cab-designer-new-supercab | assessing system reliability |
| Timed dynamics: repairers, stocks, queues, production lines | cab-designer-petricab | simulating a constellation (Route B); production systems |
| Fit laws to test/field data; extrapolated life; residual life | cab-designer-cabmodel | fitting reliability and test data |
| APR hazards or FMECA/FMEA worksheet, failure-mode library | cab-designer-new-failcab | assessing system reliability |
| Maintenance periods, spare stocks, replacement ages | cab-designer-optimisation + Supercab/Petricab | optimising maintenance and spares |
| Whole dependability study: which method, cross-checks, safety case | cab-designer-dependability (router) | dependability engineering |

## Standard agent loop for a suite task

1. **Restate the decision problem** with the operator: decision variables
   (exact `DATA` types/ranges), criterion and its sense (Max/Min), every
   constraint as a cell inequality, random inputs and their laws, required
   outputs (mean/quantile/threshold). If any of these is missing, ask,
   do not guess a model.
2. **Select skills** with the table above (revisit if scope changes) and
   state the selection and why neighbouring tools were *not* used.
3. **Prepare/check the workbook structure** the skill documents, tables
   (`DATA`, `RESULT`/`Objective`, `RANDOM`, `SIMULATION_RESULTS`),
   external-interface action columns, sheet names (`FaultTree_Input`,
   `Resultats_MC`, …), defined names, quoting upstream names verbatim.
4. **Issue exact operator run instructions**: menus/buttons by their
   documented names, every setting (loop counts, penalty vs barrier and
   factor, `Reset` vs warm start, simulations per evaluation, truncation
   thresholds), and the expected exit artefacts (e.g. retained `Init/End`,
   named result cells, `Result_value`, report file).
5. **Interpret what the operator returns**: constraints actually satisfied?
   objective and its statistic named (mean vs quantile vs point
   availability)? Sanity-check with Assessment/Curve or a fine standalone
   re-evaluation; iterate (warm start, more loops/simulations) only as a
   recorded decision.
6. **Report the deliverable as one of**: prepared workbook structure,
   run instructions, or interpreted results, and say which. Never claim
   the agent executed Cab Designer headlessly (no such documented mode;
   see Driving limits).

## Grounding rules (binding)

1. The sole source of truth for CAB Designer Suite behaviour is the CAB
   Innovation documentation, the V2 manuals (EN/FR) and V.2
   presentation (cabinnovation.com/node/391), the downloads page
   (cabinnovation.com/logiciels/download.html, V3/V4
   composition, licence activation), the supplied French manuals for
   Cab Designer V3, Cabmodel, New Cabtree, New Failcab, Petricab and New
   Supercab, and the runbooks and examples linked from the guides.
   DOCX equation objects do not survive text extraction: abstain
   on those formulae. Do not invent CLI flags, GUI menus, file formats or
   APIs that are not present in those sources.
2. Preserve exact upstream product names, UI labels, defined names, table
   names, file extensions and formula spellings verbatim (for example
   `Designer.xlam`, `DATA`, `RESULT`, `RANDOM`, `SIMULATION_RESULTS`,
   `Objective`, `Penality` [sic], `{=Fisher_matrix}`). This applies even where
   upstream uses US spellings such as `Optimization`.
3. **Exact-match abstention.** If a manual does not cover a flag, workflow or
   edge case, say so explicitly, write `TODO / Unverified in source`, and name
   the exact manual section or slide to confirm. Never fill the gap from
   general Excel, VBA or optimisation knowledge.
4. Where sources conflict, record both readings and the document/section for
   each in [KNOWN_ISSUES.md](KNOWN_ISSUES.md).
5. Cite sources as `User Manual EN §x.y (p. n)` or `Presentation V.2, slide n`.
   Page numbers are the printed PDF pages of the extracted sources.
6. Write all prose in British English (*optimisation*, *organisation*,
   *behaviour*, *catalogue*, *licence* as a noun). Code, identifiers and
   quoted UI labels are exempt.

## Driving limits

- Cab Designer (V2 `Designer.xlam`; V3 complete suite and modules as `.xlsm`
  packages per the downloads page) is driven from Excel/GUI with no
  documented standalone command-line interface, headless mode or API in the
  sources, V3 §1.1's "CLI / file exchange" gateway is the in-Excel
  external-application file interface of §5.3, not a shell tool.
  TODO / Unverified in source: any automation beyond the documented defined
  names and workbook tables, confirm with CAB Innovation before asserting
  one. See [TOOL-ROUTING.md](TOOL-ROUTING.md#what-these-skills-can-and-cannot-drive).
- An agent's verifiable outputs are therefore prepared and checked workbook
  structures (tables, defined names, formulas, external-interface columns),
  run instructions for a human operator, and interpretation of results the
  operator returns. State which of these a task produced.

## Authoring skills in this repository

For anything about creating or editing skills, guides or docs in this
repository (frontmatter, validation, change fragments, submission checks),
follow the repo-scoped authoring skill,
[`.agents/skills/skill-creator/SKILL.md`](.agents/skills/skill-creator/SKILL.md).
That skill is normative for authoring; this file deliberately does not
restate it.
