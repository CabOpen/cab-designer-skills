---
name: cab-designer-petricab
description: Drive Petricab stochastic Petri nets in Excel, places/transitions/arcs, incidence-matrix or flux modelling, transition laws (EXPONENTIAL, WEIBULL, DETERMINISTIC, NORMAL, UNIFORM, TRIANGULAR, CUMULD), guards, priorities and global-variable actions, business generators, Monte Carlo results on Resultats_MC, single-trajectory Trace_Simulation and Graph_View drawing. Use for "simulate this repairable/standby/logistics/production/satellite system dynamically", "mean availability over a mission with repairers and spares", or "token/queue dynamics". Do not use for static fault-tree probabilities or minimal cut sets (use cab-designer-new-cabtree), for memoryless Markov matrices (use cab-designer-new-supercab), for fitting laws to data (use cab-designer-cabmodel), or for optimisation searches (use cab-designer-optimisation).
metadata:
  scope: tool
  references: >-
    [Petricab Manual FR §§1-5 and annexes](https://cabinnovation.com/node/391) and
    [references/sheets-laws-generators.md](references/sheets-laws-generators.md).
---

# Petricab: stochastic Petri nets

A Petri net models a state system by its marking (token counts per place);
a stochastic Petri net attaches a random firing delay law to each transition
(§1.1). Petricab runs a compiled C++ engine (`PetriEngine.dll`, OpenMP
parallelisation) with transparent fallback to a pure VBA solver if the DLL
is absent (§1.3). When an upstream place holds `m` tokens feeding a
transition, the drawn delay is divided by `m`, exact for exponential
(parallel components), an operational approximation of the minimum of `m`
draws for non-Markovian laws (§1.1).

## When to use / when not to use

- **Use when:** behaviour is dynamic and discrete-event, parallel activities,
  synchronisation, shared resources (repairers), stocks/logistics, production
  lines, multi-plane constellations, and mean availability over a horizon
  plus cost counters are wanted (§§1.1, 4–5).
- **Do not use when:** the model is a static Boolean failure combination
  (New Cabtree), a memoryless rate matrix (New Supercab), or data must be
  fitted (Cabmodel). Do not route an optimisation search through Petricab:
  it *simulates/evaluates*; searching stays in [Cab Designer](https://cabinnovation.com/node/391) (possibly
  coupled/integrated per flow, but no documented Petricab optimiser).

## Preconditions

- Excel workbook open; choose language FR/EN/ES. `Example` ticked loads the
  satellite-constellation case (3 places, non-Markovian CUMULD wear, launch
  logistics); unticked loads the repairable 1/2 system (2 active units,
  1 shared repairer, MTBF/MTTR), or size a blank place/transition matrix
  (§3 step 1). Tick `User manual` to open this manual as PDF.
- Decide modelling mode first: sheet `Mode_Matrice` is the default, with
  switch to `Mode_Flux` (§3 step 3).

## Core workflow

1. **Define transitions on `Lois_Transitions`:** `Transition ID`, `Type Loi`
   (`EXPONENTIAL`, `WEIBULL`, `DETERMINISTIC`, `NORMAL`, `UNIFORM`,
   `TRIANGULAR`, `CUMULD`), `Param 1–3`, optional `Garde / Prédicat` (Guard / Predicate) (e.g.
   `M(Stock_Orbite) < 5`), `Action / Effet` on global variables (e.g.
   `Cout_Total = Cout_Total + 120; Nb_Pannes = Nb_Pannes + 1`), and integer
   `Priorité` (Priority) for conflict resolution (§3 step 2). CUMULD empirical laws
   take 10 steps defined in the law columns, drawn by linear interpolation
   on the inverse CDF (§§1.3, 3 step 2).
2. **Model the net.** `Mode_Flux`: places + initial marking (cols A–B), arcs
   (cols D–G: Source, Cible, Poids, Type Arc `NORMAL`/`INHIBITEUR`/`TEST`),
   then `Flux -> Matrice`. `Mode_Matrice`: edit pre/post-condition and
   incidence matrices, then `Matrice -> Flux` (§3 step 3; inhibitor arcs
   block at/above guard threshold, TEST/read arcs check marking without
   consuming, §1.2).
3. **Scale patterns if needed:** model one cell subsystem, click violet
   `Dupliquer K Plans`, enter total planes, places/transitions indexed
   `_P1, _P2, …` and guards are generated and the matrix updated (§3 step 4).
   Or use `Generateur_Metier`: open a template, set MTBF/delays/costs/
   availability thresholds, `Générer & Simuler` (Generate & Simulate) builds and runs everything
   (§4; templates formalised in annex B: k/n with repairer pool, standby
   with spares stock and TAT loop, regulated-buffer production line,
   multi-plane satellite constellation).
4. **Run and read `Resultats_MC`:** mean global availability `E[A]` over the
   horizon (asymptotic/operational mean availability, explicitly *not*
   point availability at a fixed instant), confidence intervals at the
   chosen level, expected cumulative costs and event counters, mean markings
   and mean firings (bottleneck/utilisation diagnosis), and the convergence
   graph versus replication count (§5.1). Global variables live on
   `Variables_Globales` (costs, firings, failures).
5. **Inspect one life:** `Trajectoire` → `Trace_Simulation` step-by-step log
   of state jumps, fired transitions, token stocks and state variables;
   `Dessiner` → `Graph_View` schematic (blue place circles with marking,
   grey transition rectangles; red upstream, green downstream, violet-disc
   inhibitor, blue-dashed test arcs, §§5.2–5.3). Exit condition: `E[A]` +
   interval + counters reported with horizon and replication basis stated.

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | `Lois_Transitions` (law, params, guard, action, priority) | §3 step 2 |
| In | flux arcs or incidence matrices; initial marking | §3 step 3 |
| In | register `Variables_Globales`; generator/template parameters | §§2, 4 |
| Out | `Resultats_MC`: `E[A]`, CI, costs/counters, mean markings/firings, convergence | §5.1 |
| Out | `Trace_Simulation` log; `Graph_View` drawing | §§5.2–5.3 |

## Failure modes and abstention

- Mean availability quoted as point availability at time `t` → correct the
  reading: §5.1 defines `E[A]` over the whole horizon only.
- Deadlock/conflict surprises → check guards, inhibitor/test arcs and
  `Priorité` before changing laws (§§1.2–1.3); inspect `Trace_Simulation`
  for the first incoherent jump (§5.2).
- Non-exponential delay divided by token count is an *approximation* for
  minimum-of-draws (§1.1), state it when claiming accuracy; exact laws
  parameter conventions for `CUMULD` 10‑step tables are partly equation
  objects: TODO / Unverified in source.
- Missing `PetriEngine.dll` is documented fallback behaviour (VBA solver,
  §1.3), not an error to “fix” by inventing engine settings.

## English technical note (delta)

CAB technical note NT-CAB-RDP-2026-009 (25 Nov 2026, [Technical_Note_PETRICAB_v1_EN.pdf](https://cabinnovation.com/telechargements/notes_techniques/Technical_Note_PETRICAB_v1_EN.pdf)) confirms the hybrid engine (`PetriEngine.dll`, C++/OpenMP, with transparent VBA fallback), the divided-delay rule for `k` tokens (exact for exponential, operational approximation otherwise), and inhibitor arcs typed `INHIBITEUR` blocking at/above a threshold. It also reports a 50-run C++/OpenMP benchmark table; treat timings as vendor benchmarks, not guarantees. Demo: [Petricab demo](https://www.youtube.com/watch?v=XMqQ7wpPnHI).

## References
- [references/golden-example.md](references/golden-example.md), one sanitised constellation-logistics example with routing rationale and exit-condition artefact.

- [references/sheets-laws-generators.md](references/sheets-laws-generators.md)
, sheet map, law table, generator patterns, 1/2 repairable annex.
- [references/runbooks.md](references/runbooks.md), Production/network runbooks and examples: MINIPLANT Runbook 4, ARGENO Runbook 34, model generation Runbook 32.
- Worked Petri-net workflow: [stochastic Petri nets guide](https://github.com/CabOpen/cab-designer-skills/blob/main/guides/stochastic-petri-nets.md).
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
