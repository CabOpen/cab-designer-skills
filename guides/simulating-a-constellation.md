<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Simulating a constellation: deployment, replenishment and availability

## Problem and when to use it

You must size a satellite constellation, satellites per launcher, launch
delays, spares and replenishment, subject to a service-availability target
over a long mission, across several orbital planes. The sources document two
routes to the same decision. Choose by where the orbital/Mission simulation
already lives:

| Route | When | Tool skill |
| --- | --- | --- |
| A. External Monte Carlo (GRIF/MOCA-RP style) | The stochastic mission simulation already exists in an external Windows program | `cab-designer-external-interface`, then `cab-designer-optimisation` |
| B. Native token simulation (Petricab) | No external simulator; you model wear, failures, spares stock and launches as a stochastic Petri net | `cab-designer-petricab` |

## Route A: Drive GRIF/MOCA-RP from Cab Designer

This is the manual's worked example (User Manual EN §5.3, p. 19): deployment
and renewal of a constellation on **6 orbital planes**, minimising satellite
consumption while guaranteeing service availability **> 85 %**, with at
least **21 operational satellites per plane**, mission duration **131,400 h**.

1. Declare the workbook controllable: *Tools → External interfaces* creates
   `External_Interface = True` so optimisation/simulation can drive it to
   evaluate solutions (§5.3).
2. Expose the evaluation result in a parameter named **`Result_value`**
   (required when the external application performs the Monte Carlo itself,
   e.g. GRIF/Moca RP, §5.3). Also expose what the optimiser needs as
   constraints, in the example, `Result_standard_deviation` and an
   availability percentage cell appear in `RESULT` alongside the criterion.
3. Build the interface columns (`Write`/`Launch`/`LaunchWait`/`Wait`/`Read`/
   `Calculation`, numbered order) that refresh the workbook, run the external
   simulation, and read results into `Result_value`.
4. Optimise with `DATA` exactly as the example shapes it: integer satellites
   per Ariane-class launcher, integer per Vega-class launcher, real Vega
   launch delay; criterion `Min` on `Result_value` (negated consumption);
   availability constraint (≥ 85 %); penalty/boundary handling per the
   optimisation skill. The example's extracted table shows ranges
   22–32 / 1–7 / 1488–10000 and a penalty factor line, treat those numbers
   as the example's, not as defaults.
5. Read back: satellites launched, available time, mission duration,
   availability (example: 0.8576…), and the retained `Init/End` values.

Exit condition: a launcher/delay policy with the external simulator's own
availability estimate at that policy, and the number of external Monte Carlo
runs per assessment stated (the example header shows one; copy your run's).

## Route B: Native multi-plane Petri net (Petricab)

Use when the constellation logic, wear-out, spares on orbit, grouped launches
at a reorder threshold, is modelled directly as tokens (Petricab Manual
§3 step 1 Example; Annexe B.4):

1. Start from the `Example` constellation (3 places, non-Markovian CUMULD
   wear, launch logistics) or model one plane: places `Sat_Actifs_Pk`
   (operational), `Sat_KO_Pk` (failed), `Stock_Orbite_Pk` (spares) per
   plane `k`; transitions `T_Panne_Sat_Pk` (CUMULD 10-step empirical wear),
   `T_Tir_Lanceur_Pk` (triangular launch-planning delay), `T_Mise_A_Poste_Pk`
   (deterministic transfer).
2. Scale to all planes with the violet `Dupliquer K Plans` button (indexed
   places/transitions `_P1, _P2, …`, guards regenerated, §3 step 4).
3. Encode the launch policy twice, as documented: an inhibitor arc on the
   launch transition plus the predicate guard `M(Stock_Orbite_Pk) < Seuil`
   (priority 2), so grouped launches fire only below the reorder threshold.
4. Track counters as global variables (`Nb_Pannes_Total`, `Nb_Tirs_Total`,
   `Cout_Total`) via transition actions on `Lois_Transitions`.
5. Run Monte Carlo and read `Resultats_MC`: mean availability `E[A]` over
   the horizon with confidence interval, expected costs, mean markings and
   firings, convergence graph. Global criterion (Annexe B.4): **every**
   plane must simultaneously satisfy its quota, check per-plane markings
   in `Trace_Simulation`/mean markings, not only the global `E[A]`.
   Alternatively use `Generateur_Metier` templates and `Générer & Simuler` (Generate & Simulate).

Exit condition: per-plane quota satisfaction and global `E[A]` with its
confidence interval and replication count, over the stated horizon.

## Pitfalls and abstention

- Route A: external runs are the cost driver. No run-time or sampling
  guidance for the external Monte Carlo is documented,
  TODO / Unverified in source; do not fabricate simulation counts.
- Route B: `E[A]` is mean availability over the whole horizon, **not**
  availability at instant `t` (Petricab §5.1). Non-exponential delay
  modulated by token count is a documented approximation (§1.1).
- Either route: an availability *percentage* from one evaluation is an
  estimate. State the estimator (external Monte Carlo, Petri `E[A]`) and
  its basis every time you quote a number like the example's 85 %.
- Optimising launch policy *inside* Route B (searching thresholds) is a
  composition: Petricab evaluates; the search loop would be [Cab Designer](https://cabinnovation.com/node/391)
  optimisation around it, only via the documented external-interface
  patterns, not by scripting assumptions.

## Concept references

Background reading (Wikipedia): [Monte Carlo method](https://en.wikipedia.org/wiki/Monte_Carlo_method), [Petri net](https://en.wikipedia.org/wiki/Petri_net), [Markov chain](https://en.wikipedia.org/wiki/Markov_chain).

CAB tools pages: [Engineering tools](https://www.cabinnovation.com/ingenierie/outils), [Software downloads](https://cabinnovation.com/logiciels/telechargement_logiciels.html), [CAB Innovation shop](https://www.cabinnovation.com/shop/).
