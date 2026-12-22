<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Known Issues

Current limitations and source conflicts affecting users of the skills.
Each skill repeats the items that affect it as
`TODO / Unverified in source`.

## Suite behaviour not documented in the sources

- **No headless/CLI mode.** [Cab Designer](https://cabinnovation.com/node/391) V2/V3 is driven from Excel GUI
  menus; no command-line, batch or API route beyond the documented workbook
  tables/defined names and the external-application file interface is
  documented. Agents therefore prepare structures and interpret operator
  runs, they cannot execute the suite autonomously.
- **Cab Designer V4 has no supplied manual.** V4 (preliminary, integrating
  New Failcab natively) is known only from the downloads page composition
  statement; V4-specific behaviour is unverified. Skills are grounded in
  the V2 manuals plus the V3 manual deltas.
- **Probability-law list conflict.** The V2 manual lists 20 laws; the V3
  manual (§3.2) names 17 (no Pearson, Student or Gamma Variance, the last
  undefined in every source). Confirm the runtime list in the Help dialog
  before relying on a law.
- **Formulae lost in DOCX extraction.** Several module manuals store
  formulae as equation objects that text extraction drops (e.g. Cabtree
  gate probabilities, Supercab state counts, Cabmodel likelihoods). Read
  those values in the workbooks/manual PDFs; skills abstain where they
  would otherwise be transcribed.
- **Runbook 47's CABPLAN** is named by the runbook but is not documented
  in the supplied manuals; only the Runbook document itself is authoritative
  for that workflow.

## Skills and tooling caveats

- **`vercel-labs/skills` ignores `metadata.scope`.** The `tool`/`repo`
  distinction is this repository's convention only; installers must
  `--exclude skill-creator` explicitly for suite-only installs (see
  [INSTALLING-SKILLS.md](INSTALLING-SKILLS.md)).
- **Skill-internal relative links are repository-relative.** They resolve
  in a checkout of this repository, not necessarily after installation into
  another project; the public CAB pages remain the durable references.
- **CDS version sensitivity.** Workflows install
  `continuous-delivery-scripts` from PyPI at run time; the dependency-update
  autogeneration and `BOT_*` configuration keys require a CDS release
  supporting them. `cd-check-project-config` in CI is the early warning.
- **Generated `docs/` must be regenerated after guide edits.**
  `cd-generate-docs --output_directory docs` clears and recreates it;
  stale committed HTML is the common failure mode (the Lint workflow
  re-renders as a smoke check).
- **Detect-secrets baseline drift.** New files (e.g. long hex digests in
  provenance notes) can trip entropy detectors once tracked; review
  findings and refresh `.secrets.baseline` with `cd-record-secrets` only
  for accepted, reviewed findings (see [DEVELOPMENT.md](DEVELOPMENT.md)).

## Source conflicts recorded (selection)

- Coupling speed-up: manual 15–60× (risk-level prompt) vs presentation
  OCBA 10–50× (16.5× case study), cite the source of any figure used.
- `Penality` [sic] in the `Objective` formula vs “penalty” in prose;
  “Fischer matrix” vs `{=Fisher_matrix}`, both preserved verbatim.
- Parameter limits: presentation slide 13 says “< 100 spreadsheet
  parameters”; the manuals state no limit.
