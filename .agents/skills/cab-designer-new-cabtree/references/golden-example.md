<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Golden Example: New Cabtree (fault tree)

> **Scope note:** Sanitised reference example grounded in CAB Designer manuals. Preserve upstream UI labels verbatim (including `[sic]` spellings where applicable). Values are the technical note's published worked case, rounded for readability.

## Input Prompt

"For our aircraft emergency-landing braking, quantify the probability of losing deceleration. The logic is: loss if the primary hydraulic line fails OR the backup line fails, inhibited by the spoiler not deploying. The pressure sensor `c` is shared between the lines. Which basic event dominates?"

## Routing Decision

- **Selected skill:** `cab-designer-new-cabtree`
- **Why this tool fits:** One feared Top Event, static Boolean combination of basic-event unavailabilities, repeated event `c`, and a NOT inhibitor: exact Shannon decomposition plus MOCUS cut sets is precisely this shape.
- **Rejected adjacent skills:**
  - `cab-designer-new-supercab`: Markov evaluation assumes constant rates and state dynamics over time; it does not extract minimal cut sets.
  - `cab-designer-petricab`: timed discrete-event simulation with resources/queues is not needed for a static mission probability.

## Preconditions & Assumptions

- **System boundary:** Emergency braking only: primary line `G1 = a*b*c`, backup line `G2 = G1 + 2(c,d,e)` (2-out-of-3 vote), inhibitor `~d` (spoiler not deployed). Taxi/runway effects excluded.
- **Data / parameter status:** Each basic event carries its documented distribution and parameters (note §3/§5.1); mission time `t` therefore stated per event.
- **Manual / version anchor:** New Cabtree manual §§1–5; English technical note NT-CAB-FTA-2026-007 §5 (worked case).

## Expected Output Artefact

`FaultTree_CutSets` summary after `Calculer` and `COUPES`, with importance ranking from the Pareto dashboard.

| Field / Column | Example Value | Notes |
| --- | --- | --- |
| `Top Event` | `TOP = (G1 + G2) * ~d` | Global Boolean expression on `FaultTree_Input`; check cell `OK` |
| `P(Top)` exact | `1.4272E-4` | Exact for repeated event `c`, not a rare-event sum |
| MCS #1 | `c · e · ~d` → `5.9546E-5` | Order 3, retained above the `10⁻¹²` cut-off |
| MCS #2 | `a · b · c · ~d` → `8.4438E-5` | Order 4 |
| Dominant event | `c` (sensor): Fussell-Vesely `100.00%`, Birnbaum `3.6140E-2` | Present in all retained cut sets: the corrective-action priority |

## Exit Condition Check

- [ ] System boundary and top/feared event (or worksheet scope) explicitly stated.
- [ ] Metric definitions and time horizon/state assumptions recorded.
- [ ] Residual risks and open verification items listed.
