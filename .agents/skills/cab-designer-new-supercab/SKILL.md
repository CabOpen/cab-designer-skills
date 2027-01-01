---
name: cab-designer-new-supercab
description: Drive New Supercab Markovian modelling in Excel, direct transition-matrix treatment (MAT, INIT, ETAT, mission time T) with transient/stationary solvers, Boolean Markov generator with active/standby rates, system Architecture evaluation with redundancy tables and spares logistics, and the Markov/MarkovBooleen/Redondance/RedondanceComplete/EvaluerSystemeGlobal UDF library. Use for "Markov chain availability/reliability", "MTTF/MTBF/MUT/MDT of this repairable architecture", "k-out-of-n redundancy with repair", or "standby redundancy". Do not use for static fault-tree cut sets (use cab-designer-new-cabtree), for non-Markovian/timed discrete-event dynamics (use cab-designer-petricab), for fitting laws to test data (use cab-designer-cabmodel), or for parameter optimisation (use cab-designer-optimisation).
metadata:
  scope: tool
  references: >-
    [New Supercab Manual FR §§1-5 and annex](https://cabinnovation.com/node/391) and
    [references/udf-library.md](references/udf-library.md).
---

# New Supercab: Markov chains and architectures

Continuous-time Markov modelling governed by the Kolmogorov equation, with
three documented solution regimes in one solver: exact transient (Taylor
series with scaling-and-squaring, polynomial order 20–25), stationary/
asymptotic (linear system solved by Gauss-Jordan inversion), and first-passage
indicators, MTTF via the fundamental matrix of the working states, MTBF/MUT/
MDT via asymptotic failure-boundary crossing frequency (§§1.1–1.2). Equation
objects did not survive extraction: cite sections, abstain on transcribed
formulae.

## When to use / when not to use

- **Use when:** states and (constant) transition rates suffice, availability,
  reliability and maintainability of repairable, redundant or standby
  architectures, including Boolean state-space generation (§§1.3–1.4, 3).
- **Do not use when:** failure/repair times are non-exponential or guards,
  priorities and resources make the dynamics non-Markovian, Petricab.
  When only a static Boolean failure combination matters, New Cabtree.
  When laws/parameters must be fitted, Cabmodel; when values must be
  searched, [Cab Designer](https://cabinnovation.com/node/391) optimisation (New Supercab *evaluates* an
  architecture, §3.3).

## Preconditions

- Excel workbook with the New Supercab functions available; choose language
  (EN, FR, ES) at launch (§3). The VBA engine needs no external installation
  (§2).
- For direct matrix treatment: off-diagonal rates in `MAT` (diagonal
  recomputed), initial vector `INIT` summing to 1, operational vector
  `ETAT`, mission time `T` (§3.1). For Boolean mode: component count and
  active/standby rates (§3.2).

## Core workflow

1. **Direct matrix.** Launch `Markov`; optionally tick `Example` (3‑state
   case) or leave blank to size an `n`-state matrix. Fill `MAT`, `INIT`,
   `ETAT`, `T` in section 1. PARAMÈTRES D'ENTRÉE (Input Parameters). The sheet immediately
   evaluates availability at `T`, asymptotic availability, MTTF, MTBF, MUT,
   MDT and the full time series with graph (§3.1).
2. **Boolean generator.** Select `NON` (Système Booléen, Boolean System); define element
   count, active rate, standby rate and OFF (standby) condition per element
   (0 = permanently active, or a logical standby condition); enter the
   global success condition (e.g. `a * (b + c)`); click `Actualiser`, `MAT`
   and the state vector update automatically over the 2^n binary states
   (§§1.3, 3.2).
3. **Architecture evaluation.** Launch `Architecture`; optionally tick
   `Example` (with/without spares stock); set subsystem count, optional
   maintenance logistics (stock, turnaround) and repairer count (cell
   `G4:H4`: 1 = unique, 2 = multi, §3.3). Use the top command bar as
   documented: `Adapter Type` switches the selected subsystem (column B/C)
   between redundancy table, logical structure and direct value (expression
   in column C auto-sizes components); `Ajout` adds equipment or a new
   subsystem; `Dessiner` builds sheet `Architecture_Graphique`; `Calculer`
   runs the full analytic chain and the system curve; `Rapport` exports
   Word/PDF (§3.3).
4. **Cell formulae (UDFs).** Prefer the documented library where a cell
   formula is the deliverable: `=Markov(MAT, [INIT], [ETAT], [T])`,
   `=MarkovBooleen(expr, Noms, LNom, [LRed], [CondActive], [T])`,
   `=Redondance(m, N, LOn, [LOff], [Trec], [Mu], [T], [Repairer])`,
   `=RedondanceComplete(m, N, S, LOn, [LOff], [Mu], [Trec], [TAT], [T], [Repairer])`,
   `=EvaluerSystemeGlobal(expr, Noms, Valeurs)`, signatures and meanings in
   references (§4).
5. **Graphics/reporting.** `Dessiner` compiles the system logic into the
   hierarchical System Tree (AND/OR gates) and per-subsystem reliability
   block diagrams (BDF); the 10‑interval time profile `A(t)` [manual symbol
   lost in extraction] is produced automatically; `Rapport` exports `.docx`
   or PDF (direct Excel PDF export if Word is absent) with assumptions,
   system summary, subsystem decomposition and high-resolution curve/scheme
   (§5). Exit condition: named availability/reliability value at `T` (or
   asymptotic) plus MTTF/MTBF/MUT/MDT, traceable to the chosen mode.

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | `MAT`, `INIT`, `ETAT`, `T` | §3.1 |
| In | Boolean elements, active/standby rates, OFF condition, success condition | §§1.3, 3.2 |
| In | subsystems (`G4:H4` repairers, stock/TAT), types | §3.3 |
| Out | `A(T)`, asymptotic availability, MTTF/MTBF/MUT/MDT, time series + graph | §§1.2, 3.1, 5.2 |
| Out | `Architecture_Graphique`, Word/PDF report | §§3.3, 5 |

## Failure modes and abstention

- `INIT` not summing to 1, or diagonal edited by hand → re-enter per §3.1;
  the diagonal is recomputed, never typed.
- State count exploding via the Boolean generator (2^n states, §1.3) →
  reduce by subsystem decomposition (Architecture mode, §1.4) rather than
  enlarging the matrix; any state limit is TODO / Unverified in source (the
  manual's state-count symbols are lost in extraction).
- Non-constant rates, guards or shared-resource priorities → abstain and
  route to Petricab; do not approximate silently.
- Exact solver settings (scaling counts, series order beyond “20 to 25”)
  are partially lost: TODO / Unverified in source, §1.2.

## English technical note (delta)

CAB technical note NT-CAB-MKV-2026-008, v1.1 (14 Dec 2026, [Technical_Note_SUPERCAB_v1.1_EN.pdf](https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_SUPERCAB_v1.1_EN.pdf)) restates the scaling-and-squaring transient solver (20–25 order Taylor series) and the `m/N + S` redundancy-with-stock model, including the fallback to direct on-site repair when `S = 0` and `TAT = 0`. Distribution is a secured standalone workbook (note §6; the downloads page badge says `.xlsm`, see [KNOWN_ISSUES.md](https://github.com/CabOpen/cab-designer-skills/blob/main/KNOWN_ISSUES.md)). Demo: [New Supercab demo](https://www.youtube.com/watch?v=KELTWwib-Wg).

## References
- [references/golden-example.md](references/golden-example.md), one sanitised m/N + S architecture example with routing rationale and exit-condition artefact.

- [references/udf-library.md](references/udf-library.md), UDF signatures,
  sheet roles, hydraulic-generation worked example (values as documented).
- [references/runbooks.md](references/runbooks.md), Markov runbooks and examples: state grouping Runbook 30, EN 61508 Runbook 40, analytic availability Runbook 69.
- Worked Markov workflow: [Markov processes guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/markov-processes.md).
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
