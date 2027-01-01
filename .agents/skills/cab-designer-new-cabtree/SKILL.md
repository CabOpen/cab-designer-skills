---
name: cab-designer-new-cabtree
description: Drive New Cabtree fault-tree analysis in Excel (CEI 61025 / ARP4761), Top Event and subsystem Boolean expressions on FaultTree_Input, basic-event reliability distributions, MOCUS minimal cut sets with truncation, Birnbaum and Fussell-Vesely importance factors with Pareto chart, FaultTree_Diagram rendering and Word/PDF safety reports. Use for "build/quantify a fault tree", "minimal cut sets", "which basic event dominates the Top Event probability", or "importance factors". Do not use for repairable-system dynamics over time (use cab-designer-petricab or cab-designer-new-supercab), for fitting reliability laws to test data (use cab-designer-cabmodel), or for optimisation/simulation in Cab Designer (use the optimisation and simulation skills).
metadata:
  scope: tool
  references: >-
    [New Cabtree Manual FR §§1-5 and annex](https://cabinnovation.com/node/391) and
    [references/gates-distributions-results.md](references/gates-distributions-results.md).
---

# New Cabtree: fault tree analysis

New Cabtree quantifies a fault tree (FTA) top-down to a single feared `Top
Event`: a Boolean structure function over basic events and subsystems,
solved exactly for repeated events by Shannon pivotal decomposition with
memoisation, rather than by independent propagation (New Cabtree Manual FR
§1.1). It is distributed as a secured standalone add-in `CABTREE.xlam` (English technical note §6; the downloads page badge says `.xlsm`, see the delta section below);
licence key activation is by e-mail (see [AGENTS.md](https://github.com/CabOpen/cab-designer-skills/blob/main/AGENTS.md)
precondition notes in the routing doc).

## When to use / when not to use

- **Use when:** the question is a static Boolean combination of failures,
  probability of the Top Event, minimal cut sets (MCS), importance factors
  (§§1.3, 5).
- **Do not use when:** repairs, standby switching over time, queues or
  resources evolve dynamically, stochastic Petri nets (Petricab) or Markov
  chains (New Supercab) model that. Do not use it to fit a distribution to
  censored test data, Cabmodel. Do not use it to search parameter values,
  [Cab Designer](https://cabinnovation.com/node/391) optimisation.

## Preconditions

- Excel workbook `CABTREE.xlsm` open; choose working language (Français,
  English, Español); optionally tick `Example` to load the aeronautical
  school case, or leave blank for a blank analysis (§3 step 1).
- Every basic event needs a distribution from the documented list before
  `Calculer` (§4); formulae themselves are equation objects in the manual,
  TODO / Unverified in source: transcribe from the workbook, not from text
  extraction.

## Core workflow

1. **Enter logic on `FaultTree_Input`.** Top Event title and global Boolean
   expression (e.g. `(G1+G2)*~d`); subsystems `G1, G2, …` each defined by an
   equation (e.g. `G1 = a*b*c`, vote `G2 = G1+2(c,d,e)`, notation as in
   §3 step 2). The adjacent check cell shows `OK` or identifies the grammar
   error (undeclared variable, missing parenthesis, circular reference);
   resolve until `OK`. Gates: `*` AND, `+` OR, `^` XOR, `~` NOT, `k(a,b,c...)`
   vote, subsystems `G1, G2, …` to 30 levels (§1.2 table).
2. **Parametrise basic events** (label, `Distribution` drop-down: `Constant`,
   `Exponential`, `Exp_Repairable`, `Exp_Periodic`, `Weibull`, `Normal`,
   `Lognormal`, `Triangular`; parameters 1–4, §4), then click `Calculer` to
   compute individual unavailabilities `Q(t)` and propagate (§4).
3. **Minimal cut sets.** Click `COUPES`: MOCUS with cut-off lists minimal
   combinations triggering the Top Event, sorted by increasing criticality;
   sets below the adjustable truncation threshold (default value is an
   equation object in the manual, TODO / Unverified in source) are
   discarded; the exact Top Event probability is the exact probabilistic
   union of the retained cuts (§5.1). Results sheet: `FaultTree_CutSets`
   (global probability, ordered MCS inventory, Pareto ranking, §2).
4. **Importance and Pareto.** Read Birnbaum (structural sensitivity,
   independent of the event's own probability) and Fussell-Vesely (relative
   contribution to global unavailability) factors plus the combined Pareto
   diagram (histogram + cumulative %) to prioritise components (§5.2).
5. **Draw and report.** `DESSINER` renders the IEC 61025 vector tree on
   `FaultTree_Diagram` (AND blue, OR yellow, XOR salmon, NOT light red,
   vote orange; basic events green, short or full designations selectable,
   §5.3 in manual numbering). `RAPPORT` compiles the Word `.docx` / PDF
   safety justification file: cover page and assumptions, Top Event summary
   with unit probabilities, full cut-set and importance tables, Pareto and
   tree vector graphics (§5.4). Exit condition: exact `P(Top)` named,
   retained MCS listed, report generated.

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | Top Event + subsystem expressions, `G1…` | §3 step 2 |
| In | per-event label + `Distribution` + parameters 1–4 | §4 |
| Out | `P(Top)` exact, MCS inventory (truncated, ordered) | §§2, 5.1 |
| Out | Birnbaum / Fussell-Vesely factors, Pareto diagram | §5.2 |
| Out | vector diagram, Word/PDF report | §§5.3–5.4 |

## Failure modes and abstention

- Check cell not `OK` → fix grammar/circular reference first; never force a
  calculation past it (§3 step 2).
- Repeated events present → expect Shannon decomposition to change naive
  independent-propagation results; do not hand-combine subtrees (§1.1).
- Missing default truncation value, exact gate formulae and distribution
  parameter conventions are equation objects lost in extraction:
  TODO / Unverified in source, read them in the workbook/manual PDF.
- A time-dynamic repairable question framed as a static tree → route to
  Petricab/New Supercab instead of stretching the tree.

## English technical note (delta)

CAB technical note NT-CAB-FTA-2026-007 (17 Nov 2026, [Technical_Note_CABTREE_v1_EN.pdf](https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_CABTREE_v1_EN.pdf)) states the MOCUS default cut-off explicitly as `10⁻¹²` (previously an equation object, TODO / Unverified in source) and gives the exact-evaluation worked values for the emergency-braking case in §5 (exact `Q_TOP = 1.4272×10⁻⁴`; sensor `c` in all retained cut sets, Fussell-Vesely 100%, Birnbaum `3.6140×10⁻²`), usable as an independent cross-check of a reproduction. Distribution formulae are confirmed in the note's §3 table. Distribution is a secured standalone add-in `CABTREE.xlam` (note §6; the downloads page badge says `.xlsm`, see [KNOWN_ISSUES.md](https://github.com/CabOpen/cab-designer-skills/blob/main/KNOWN_ISSUES.md)). Demo: [New Cabtree demo](https://www.youtube.com/watch?v=5v-6HXOiOlw).

## References
- [references/golden-example.md](references/golden-example.md), one sanitised fault-tree example (repeated event, inhibitor) with routing rationale and exit-condition artefact.

- [references/gates-distributions-results.md](references/gates-distributions-results.md)
, gate table, distribution list, sheet map, worked aeronautical annex.
- Worked FTA workflow: [fault tree analysis guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/fault-tree-analysis.md).
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
