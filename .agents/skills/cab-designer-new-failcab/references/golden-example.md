<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: New Failcab (APR/FMECA worksheet)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals. Preserve upstream UI labels verbatim (including `[sic]` spellings where applicable). Values below are illustrative, not taken from a real study.

## Input Prompt

"Analyse our bicycle brake (rim brake, cable actuated) for its preliminary FMECA: list the failure modes for the lever, cable and caliper, with rates from the Fault database, and tell me which criticality-1 items must be closed before the design review. Automotive-style IPR scoring is out of scope; the study format is the standard one."

## Routing Decision

- **Selected skill:** `cab-designer-new-failcab`
- **Why this tool fits:** Inductive (bottom-up) identification of failure modes, effects and criticality for each part, with hierarchical numbering and database-enriched rates; that is exactly a worksheet study.
- **Rejected adjacent skills:**
  - `cab-designer-new-cabtree`: a fault tree quantifies one feared Top Event top-down; it does not enumerate failure modes per component.
  - `cab-designer-cabmodel`: it fits laws to test/field data; Failcab consumes published base rates, it does not fit them.

## Preconditions & Assumptions

- **System boundary:** Bicycle rim-brake assembly only (lever, cable, caliper, pads). Wheels, frame and rider behaviour excluded.
- **Data / parameter status:** Failure rates to be enriched from the external `Fault database` (Arrhenius correction, `Pi_E`); severity/probability scales per the selected format, to confirm with the safety reviewer.
- **Manual / version anchor:** New Failcab Version 1 manual §§2–6; runbook pattern Runbook 42 (bicycle brake).

## Expected Output Artefact

One enriched FMECA line per failure mode, in the sheet's own columns, from which the `Criticité=1` filter extracts the mandatory actions.

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| `N°` (parent) | `1.2.` | Automatic hierarchical numbering; detail rows carry no number |
| Component | `Câble de frein` | Part under analysis |
| `Mode de panne` (Failure mode) | `Rupture du câble` | `Mode de panne` (Failure mode) |
| `Taux corrigé (h-1)` (corrected rate) | `2.1E-6` | After Arrhenius/`Pi_E` enrichment from the Fault database |
| `Gravité` / `Probabilité` / `Criticité` | `3` / `2` / `1` | Separate CEI 812 scales; `Criticité=1` selects the line |
| `Etat des actions` (Action state) | `A lancer` (To do) | `A lancer` (To do) / `En cours` (In progress) / `Soldé` (Closed) |

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
