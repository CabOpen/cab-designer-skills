<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Assessing system reliability: which dependability tool?

## Problem and when to use it

You must assess a system's reliability, availability or safety, but four
different assessed quantities hide in that sentence. This guide routes by
the *shape of the question*, using each tool's documented worked example.
Identification of failure laws from test data is a separate prior step
(`cab-designer-cabmodel` skill); all tools below *consume* component laws.

| Your question | Tool | Documented exemplar |
| --- | --- | --- |
| Probability of one feared event from Boolean failure combinations? Dominant basic events? | New Cabtree | Emergency-braking fault tree (order‑3/4 cut sets, sensor `c` critical) |
| Availability/reliability *over time* of a repairable Markov architecture (redundancy, standby, repairers, spares)? | New Supercab | Hydraulic generation `a * (b + c)`, `R(1000 h) = 0.997985` |
| Dynamics with queues, shared repairers, stocks, non-exponential delays, guards? Mean availability over a mission? | Petricab | Repairable 1/2 system; k/n with repairer pool; standby + TAT logistics |
| Structured risk worksheet: hazards (APR) or failure modes per component (FMECA) with criticities and actions? | New Failcab | AOCS APR example; avionics filter-stage enriched FMECA |
| Laws not yet known, fit them from ALT/field data first? | Cabmodel | Weibull 3P + Arrhenius on censored actuator tests |

## Route 1: Static combination (New Cabtree)

1. On `FaultTree_Input`, write the Top Event expression and subsystem
   equations (`G1 = a*b*c`, vote notation `2(c,d,e)`); iterate until the
   check cell says `OK`.
2. Give every basic event a distribution (`Exponential`, `Weibull`,
   `Exp_Repairable`, `Exp_Periodic`, `Constant`, …) and click `Calculer`.
3. `COUPES` (MOCUS with cut-off) → ordered minimal cut sets on
   `FaultTree_CutSets`; exact Top Event probability as the union of cuts.
4. Prioritise with Birnbaum and Fussell-Vesely factors + Pareto; `DESSINER`
   draws the IEC 61025 tree; `RAPPORT` emits the Word/PDF dossier.
Repeated events are handled exactly (Shannon decomposition), do not
approximate them branch-by-branch.

## Route 2: Markov architecture (New Supercab)

1. Direct behaviour known as rates? Enter `MAT`/`INIT`/`ETAT`/`T` and read
   `A(T)`, asymptotic availability, MTTF/MTBF/MUT/MDT immediately.
2. Components with active/standby behaviour? Use the Boolean generator
   (success condition, per-element active/standby rates and OFF condition,
   `Actualiser`), or cell UDFs (`=Markov(...)`, `=Redondance(...)`,
   `=RedondanceComplete(...)`, `=EvaluerSystemeGlobal(...)`).
3. Larger hierarchies? `Architecture` mode: subsystems as redundancy tables
   (with spares `S`, turnaround `TAT`, repairer mode in `G4:H4`), logical
   structures or direct values, composed by one success equation; `Calculer`
   then `Rapport`. The annex's hydraulic example (main pumping = active
   1/2 redundancy, backup = standby 1/2, distribution = `c1*(c2+c3)`,
   global `a * (b + c)`) is the template.

## Route 3: Dynamic discrete-event system (Petricab)

Choose this when Routes 1–2 cannot say it: token/resource contention,
repairer pools, spares logistics loops, production buffers, guarded or
non-exponential transitions. Model places/transitions/arcs (flux or matrix
mode), laws and guards on `Lois_Transitions`, duplicate standard cells with
`Dupliquer K Plans` or start from `Generateur_Metier`; read **mean**
availability `E[A]` (whole horizon, not at instant `t`), confidence
intervals, costs/counters and bottlenecks on `Resultats_MC`, and verify
behaviour on one `Trace_Simulation` life. Remember: token-count delay
division is exact only for exponential laws (§1.1).

## Route 4: Risk worksheet (New Failcab)

1. APR at concept stage: format `APR Standard`, interrogate each function
   with the 5 guide words (cell C1 tooltip), criticity 1/2/3, barrier
   actions with states.
2. FMECA in detailed design: pick `Standard`, `CEI 812`, `MIL-STD-1629A` or
   `Automobile` (automatic IPR with residual IPR); enrich components from
   `Fault database` (temperature + Pi_E environment correction, one line
   per failure mode).
3. Close the loop: filter `Criticité=1` / open actions with
   `Restitution > Filtrer (ET/OU)` (Reporting > Filter, AND/OR;
   `Sel_hhmmss` sheet), synthesise, and
   issue `Rapport Word / PDF` from the filtered sheet.
Failcab criticities/IPR are *prioritisation scores*, not probabilities,
quantify with Routes 1–3 when a probability is required.

## Pitfalls and abstention

- Mixing quantities: cut-set probability (static), `A(T)` (point in time),
  asymptotic availability, and Petricab `E[A]` (horizon mean) are four
  different numbers; name the one you computed, every time.
- Boolean state explosion in Supercab (2^n states) → decompose into
  Architecture subsystems instead of enlarging one matrix.
- Exact formulae/values lost as DOCX equation objects (cut-off defaults,
  solver settings, annex parameters) are TODO / Unverified in source,
  read them in the workbooks/manual PDFs; the skills list each case.

## Concept references

Background reading (Wikipedia): [Fault tree analysis](https://en.wikipedia.org/wiki/Fault_tree_analysis), [Markov chain](https://en.wikipedia.org/wiki/Markov_chain), [Petri net](https://en.wikipedia.org/wiki/Petri_net), [Failure mode and effects analysis](https://en.wikipedia.org/wiki/Failure_mode_and_effects_analysis), [Reliability engineering](https://en.wikipedia.org/wiki/Reliability_engineering).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Designer product page](https://cabinnovation.com/node/391), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
