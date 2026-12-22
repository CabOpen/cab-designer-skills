<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Sheets, laws and generators (Petricab Manual FR §§2–5, annexes)

## Workbook sheets (§2)

| Sheet | Role |
| --- | --- |
| `Variables_Globales` | economic variables and system counters (cumulative costs, firings, failures) |
| `Lois_Transitions` | per-transition stochastic law, guard, actions on variables, empirical-distribution library |
| `Mode_Flux` | relational graph form (Origine → Destination, arc type, weight) |
| `Mode_Matrice` | algebraic matrix form (upstream/downstream/incidence matrices) |
| `Generateur_Metier` | rapid-modelling hub for standard engineering cases |
| `Resultats_MC` | Monte Carlo dashboard, confidence intervals, convergence graph |
| `Trace_Simulation` | step-by-step log of one trajectory |
| `Graph_View` | schematic rendering via Excel shapes |

## Transition laws (§3 step 2)

`EXPONENTIAL`, `WEIBULL`, `DETERMINISTIC`, `NORMAL`, `UNIFORM`,
`TRIANGULAR`, `CUMULD` (empirical, 10 steps, linear interpolation on the
inverse CDF). Columns: `Transition ID`, `Type Loi`, `Param 1` (main
parameter / CUMULD table name), `Param 2`, `Param 3` (e.g. triangular mode),
`Garde / Prédicat` (Guard / Predicate), `Action / Effet` (Action / Effect), `Priorité` (Priority) (positive integer).
Advanced predicates/guards, global state variables and executable actions
with integrated economic calculation are documented features (§1.3).

## Business generators (annexe B, condensed)

1. **k-out-of-n with shared repairer pool**, `Nom_OK`, `Nom_EnPanne`,
   `Reparateurs_Dispos`; exponential failure (rate modulated by active
   tokens) and repair priority 1; availability = `M(Nom_OK) ≥ k`.
2. **k/n standby with spares stock**, active/standby/stock/failed/in‑TAT
   places; deterministic reconfiguration and stock exchange (priority 1),
   exponential failure and workshop return; inhibitor arc enforces the
   nominal quota.
3. **Production line with regulated buffer**, upstream/downstream machine
   states, buffer store with capacitive inhibitor arc, test (read) arc to
   downstream assembly; deterministic machining cadences, exponential
   failures/repairs; counters `Pieces_Produites`, `Cout_Indisponibilite`.
4. **Multi-plane satellite constellation**, per-plane `Sat_Actifs_Pk`,
   `Sat_KO_Pk`, `Stock_Orbite_Pk`; CUMULD wear, triangular launch delay,
   deterministic posting; double guard (algebraic predicate
   `M(Stock_Orbite_Pk) < Seuil` priority 2 + inhibitor arc); global
   availability requires every plane to satisfy its quota.

## Worked annex A: repairable 1/2 system (§§5, Annexe A)

Two identical active units, one required, one shared repairer: 3 places
(working units, failed units, repairer available with 1 initial token),
2 transitions (failure, repair end), initial marking with both units working
and repairer free. The documented incidence matrices and state equation
show that after one failure firing the system remains operational
(redundancy), the failed unit is deposited, and the repairer is immediately
available. Symbols/values that are equation objects in the extraction are
TODO / Unverified in source, read them from the manual tables.
