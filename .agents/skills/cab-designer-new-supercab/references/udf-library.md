<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# UDF library, sheets and worked example (New Supercab Manual FR §§2–5, annex)

## UDF signatures (§4, transitional symbols completed from the manual text)

| Function | Parameters | Documented purpose |
| --- | --- | --- |
| `=Markov(MAT, [INIT], [ETAT], [T])` | transition matrix; initial vector; success vector (1/0); time | availability at `T`, stationary availability if `T` omitted, or `"MTTF"`, `"MTBF"`, `"MUT"`, `"MDT"` metrics |
| `=MarkovBooleen(expr, Noms, LNom, [LRed], [CondActive], [T])` | Boolean equation; names range; rates; standby rates; OFF condition; time | full logical Markov system with dynamic active/standby switching |
| `=Redondance(m, N, LOn, [LOff], [Trec], [Mu], [T], [Repairer])` | required `m`, total `N`, active rate, standby rate, reconfiguration time, repair rate, time, repairer mode | repairable k/m redundancy with reconfiguration (unique repairer `Rep=1` or dedicated `Rep=2`) |
| `=RedondanceComplete(m, N, S, LOn, [LOff], [Mu], [Trec], [TAT], [T], [Repairer])` | as above plus spares stock `S` and turnaround `TAT` | industrial redundancy with local stock, on-site repair and logistics loop |
| `=EvaluerSystemeGlobal(expr, Noms, Valeurs)` | system equation; ID range; availability range | global reliability from the logic tree and subsystem availabilities |

## Workbook organisation (§2)

- Active calculation sheet: input zone, vectors, subsystem tables, time
  series, integrated curve.
- `Architecture_Graphique`: vector rendering, global logic tree and modular
  reliability block diagrams (BDF) with parameters.

## Solvers and indicators (§1.2)

Transient exact: scaling `2^k`, polynomial exponentiation of order 20–25,
repeated squaring. Stationary: `πQ = 0` system by last-column substitution
and Gauss-Jordan inversion. MTTF from the fundamental matrix of working
states; MTBF/MUT/MDT from asymptotic failure-boundary crossing frequency.

## Worked annex: hydraulic generation (§3.3/Annexe, as documented)

Success equation `a * (b + c)` at mission `T = 1000 h`: `a` main pumping,
active repairable redundancy table → 0.998004; `b` backup pumping, standby
redundancy table → 0.996512; `c` distribution circuit, internal logical
structure `c1*(c2+c3)` → 0.994210; global system 0.997985. Rate parameters
for the annex rows are equation objects in the extraction,
TODO / Unverified in source: read them from the manual/annex table rather
than reconstructing them.
