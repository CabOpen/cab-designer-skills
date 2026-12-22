<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Stochastic Petri nets: timed discrete-event dynamics with Petricab

## Problem and when to use it

Your system is not a static combination and not a memoryless rate matrix:
activities run in parallel, resources are shared (one repair crew, a spares
stock, a buffer), events wait on conditions, and delays are not exponential.
That is a **stochastic Petri net**, places hold tokens (the marking *is*
the state), transitions fire after random delays, simulated here by
Petricab. Background: [Petri net](https://en.wikipedia.org/wiki/Petri_net),
[Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method)
(Wikipedia). Tool: `cab-designer-petricab`; selection versus Markov chains
and fault trees is in the
[reliability guide](assessing-system-reliability.md).

## The model (Manual §§1.1–1.2)

- **Marking**: tokens per place at instant t, the full state.
- **Incidence**: upstream matrix (consumed) and downstream matrix
  (produced); state equation over firing vectors.
- **Stochastic modulation**: with `m` tokens upstream of a transition, the
  drawn delay is divided by `m`, mathematically exact for exponential
  (parallel components), an operational approximation of the minimum of
  `m` draws for Weibull/Triangular/CUMULD laws. State which regime your
  claim lives in.
- **Arc kinds**: normal (weighted), **inhibitor** (blocks at/above its
  guard threshold, capacities, quotas), **test/read** (checks marking
  without consuming, availability conditions).
- **Extensions**: guards/predicates (`M(Stock_Orbite) < 5`), priorities
  for conflicts, global variables updated by transition actions
  (`Cout_Total = Cout_Total + 120`), empirical 10-step CUMULD laws drawn
  by inverse-CDF interpolation.

Engine: compiled C++ (`PetriEngine.dll`, OpenMP multicore) with automatic
fallback to a pure-VBA solver if the DLL is absent (§1.3), a slow run is
not automatically a modelling error.

## Workbook map (Manual §2)

`Variables_Globales` (cost/counter register) · `Lois_Transitions` (law,
parameters, guard, action, priority per transition) ·
`Mode_Flux` ⇄ `Mode_Matrice` (arc list ⇄ incidence matrices; synchronise
explicitly) · `Generateur_Metier` (business templates) · `Resultats_MC`
(outputs) · `Trace_Simulation` (one-life log) · `Graph_View` (drawing).

## Workflow

1. **Configure**: language FR/EN/ES; `Example` pre-loads either the
   satellite constellation (CUMULD wear + launch logistics) or the
   repairable 1/2 system (explicit unticked choice, check which example
   you actually got), or size a blank matrix.
2. **Define transitions** on `Lois_Transitions`: law (`EXPONENTIAL`,
   `WEIBULL`, `DETERMINISTIC`, `NORMAL`, `UNIFORM`, `TRIANGULAR`,
   `CUMULD`), Param 1–3, guard, action, priority. CUMULD tables are
   10-step empirical laws defined in the law columns.
3. **Draw the net** in Flux (markings + arcs incl. INHIBITEUR/TEST) then
   `Flux -> Matrice`, or edit matrices then `Matrice -> Flux`.
4. **Scale patterns**: `Dupliquer K Plans` clones a plane/subsystem
   (`_P1, _P2, …` indexed places, transitions, guards), constellations
   and parallel lines, or start from a `Generateur_Metier` template and
   `Générer & Simuler` (Generate & Simulate).
5. **Read `Resultats_MC`**: mean availability `E[A]` over the horizon
   (asymptotic/operational, **not** point availability at `t`),
   confidence intervals at your chosen level, expected cumulative costs
   and event counters, mean markings/firings (bottlenecks), convergence
   graph vs replications. Verify behaviour on one `Trace_Simulation`
   trajectory; `Dessiner` renders `Graph_View` (blue places, grey
   transitions, red upstream/green downstream/violet inhibitor/dashed-blue
   test arcs).

Exit condition: `E[A]` + interval + horizon + replication basis, with the
bottleneck place named from mean markings.

## Documented generator patterns (Annexe B)

1. **k/n with shared repairer pool**, units OK/failed places, repairer
   tokens as the constraining resource; failure rate modulated by active
   tokens; availability = marking quota (`Nom_OK ≥ k`).
2. **Standby with spares stock & TAT loop**, active/standby/stock/failed/
   in-workshop places; deterministic reconfiguration at priority 2 gated
   by an inhibitor arc at quota; stock exchange priority 1.
3. **Production line**, machine states, capacitive inhibitor on the
   buffer store, test arc gating downstream assembly; deterministic
   cadences + exponential failures; downtime costed per time unit.
4. **Multi-plane constellation**, per-plane duplicated places, CUMULD
   wear, triangular launch delays, double guard (predicate + inhibitor)
   on grouped launches at the reorder threshold; global availability
   requires *every* plane at quota simultaneously.

## Pitfalls and abstention

- Quoting `E[A]` as availability at instant `t` (Manual §5.1 forbids the
  conflation explicitly).
- Non-exponential token-modulated delays are approximations (§1.1),
  exponential-exactness does not transfer.
- Deadlocks/conflicts: inspect guards, inhibitor/test arcs and priorities,
  then the first incoherent jump in `Trace_Simulation`, before changing laws.
- Petricab *evaluates*; it does not search. Optimising thresholds/stocks
  around it is a composition via [Cab Designer](https://cabinnovation.com/node/391) optimisation/external
  interface (see [Optimising across domains](optimising-across-domains.md)).

## Runbooks and examples for reference

- Runbook 4, Évaluation et optimisation de la capacité d'un moyen de production (MINIPLANT) [Evaluating and optimising the capacity of a production means (MINIPLANT)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%204.pdf
- Runbook 6, Étude d'un atelier flexible [Study of a flexible workshop]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%206_0.pdf
- Runbook 16, Stratégie de déploiement d'une constellation de satellites [Deployment strategy for a satellite constellation]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2016.pdf
- Runbook 32, Génération automatique de modèles de simulation récursive [Automatic generation of recursive simulation models]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2032.pdf
- Runbook 34, Exploitation d'une installation pétrolière (ARGENO V.2) [Operating an oil installation (ARGENO V.2)]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2034.pdf
- Runbook 84, Couplage de Cab Designer avec GRIF [Coupling Cab Designer with GRIF]:
  https://cabinnovation.com/sites/default/files/fichiers/TP%2084.pdf

## Concept references

Background reading (Wikipedia): [Petri net](https://en.wikipedia.org/wiki/Petri_net), [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method), [Markov chain](https://en.wikipedia.org/wiki/Markov_chain).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
