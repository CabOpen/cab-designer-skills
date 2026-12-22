---
name: cab-designer-dependability
description: Frame a dependability study (reliability, availability, maintainability and safety) and route it to the right CAB Designer method, FMECA/APR bottom-up identification, fault-tree top-down quantification, Markov or Petri-net dynamic evaluation, Monte Carlo simulation, or law fitting, then cross-check methods against each other. Use for "dependability study", "RAMS assessment", "reliability/availability/safety case", "which dependability method for this system", or "compare analytic vs simulation results". Do not use to execute one method in depth (use the cab-designer-new-failcab, cab-designer-new-cabtree, cab-designer-new-supercab, cab-designer-petricab, cab-designer-simulation or cab-designer-cabmodel skills), to fit laws to data (cabmodel), or to optimise a criterion (cab-designer-optimisation).
metadata:
  scope: tool
  references: >-
    [dependability guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/dependability-engineering.md),
    [references/methods-comparison.md](references/methods-comparison.md) and
    [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
---

# Dependability studies with the CAB Designer suite

Dependability work is a *sequence* before it is a calculation: identify
failure modes, choose a formalism that matches the question's shape,
quantify, then cross-check. This skill is the router and discipline
checklist; each concrete method is executed by its own tool skill. The
worked narrative is the
[dependability engineering guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/dependability-engineering.md).

## When to use / when not to use

- **Use when:** scoping or reviewing a dependability study; the system,
  service or feared events are known but the method is not; results from
  two methods must be reconciled; or a safety/reliability case must state
  its assumptions end-to-end (Runbook 1/Runbook 2/Runbook 48 pattern).
- **Do not use when:** one method is already chosen and must be driven,
  go straight to that tool skill. Do not use it to fit laws (Cabmodel),
  to search design variables (optimisation), or as a substitute for the
  method skills' detailed steps.

## Preconditions

- A system/service boundary and the feared events or service definition
  (without these, identification cannot start, Runbook 42's iterative framing:
  identify → rank by severity/occurrence → treat by prevention or
  protection).
- Component failure data or laws available, or a fitting task identified
  first (Cabmodel). Unidentified modes cannot be quantified by any route.

## Core workflow

1. **Identify (bottom-up).** FMECA/APR worksheet (New Failcab): component
   modes, effects at equipment/subsystem/system level, criticity or IPR
   scoring, prevention/protection actions. Output: ranked mode list with
   rates/sources, the input every quantification route consumes.
2. **Quantify by question shape.** Static feared-event probability →
   New Cabtree (cut sets, importance). Repairable dynamics at constant
   rates → New Supercab (availability at `t`, asymptotic, MTTF/MTBF/MUT/
   MDT). Timed/resource dynamics → Petricab (mean availability `E[A]`,
   costs, bottlenecks). Arbitrary workbook calculation under uncertainty →
   simulation/coupling. Laws unknown → Cabmodel first, then return.
3. **State the metric precisely.** Name the quantity every time:
   `R(t)`/`Q(t)`, point availability `A(t)`, asymptotic availability,
   horizon-mean `E[A]`, PFD/PFH (Runbook 40), or a *score* (criticity/IPR,
   prioritisation, never a probability).
4. **Cross-check methods (Runbook 1/Runbook 2/Runbook 48 discipline).** Run the cheap
   analytic/conservative estimate (cf. Runbook 69) and at least one independent
   formalism (Markov vs simulation vs fault tree) on the *same* system and
   data; report the gap as uncertainty, not embarrassment. Runbook 1 compares
   methods on one water-supply system, Runbook 2 calculation vs Monte Carlo,
   Runbook 48 one architecture across tools.
5. **Close with actions.** Importance/criticality ranking → design or
   maintenance changes (redundancy, periods, spares, see the maintenance
   guide), each traced to the mode/event it retires. Exit condition: a
   dependability statement naming system boundary, modes, method(s),
   metric definitions, key assumptions (independence, repair-as-new,
   switching) and residual risks.

## Inputs and outputs

| Direction | Artefact | Meaning (source) |
| --- | --- | --- |
| In | system boundary, feared events/service definition, component laws/rates | Runbook 42 framing; Failcab §1 |
| In | test/field data if laws must be fitted | Cabmodel branch |
| Out | ranked failure-mode list (FMECA worksheet, actions/status) | Failcab §§4–6 |
| Out | quantified probability/availability + importance ranking | Cabtree/Supercab/Petricab skills |
| Out | cross-method comparison + residual-risk statement | Runbook 1/Runbook 2/Runbook 48 discipline |

## Failure modes and abstention

- Method chosen before identification: quantification of an incomplete
  mode list is precise nonsense, return to Step 1 (Runbook 42 iteration).
- Mixing metrics (`E[A]` quoted as `A(t)`, IPR quoted as probability):
  rename or recompute; see the guide's metric table.
- Independence/repair assumptions unstated: every route embeds some
  (Cabtree repeated events, Supercab memoryless rates, Petricab token
  modulation), list them in the deliverable.
- Standards beyond those named in the sources (CEI 61025, ARP4761,
  CEI 60812, MIL-STD-1629A, EN 61508, AIAG-VDA automotive) are
  TODO / Unverified in source here: cite the standard from the Runbook/manual
  that names it, not from general knowledge.

## References

- [references/methods-comparison.md](references/methods-comparison.md),
  method-selection table, metric glossary as documented, Runbook 1/2/48/11/34
  cross-method patterns.
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
