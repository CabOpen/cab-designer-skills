<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Interface actions and documented patterns (User Manual EN §5.3–5.4, pp. 18–20)

## Action vocabulary (closed list, p. 18)

Processed sequentially, one column per action, in column-number order:

| Action (row 1) | Row 2 meaning | Payload lines |
| --- | --- | --- |
| `Write` | file path (+ directory) | copied line by line into the text file |
| `Read` | file path (+ directory) | receive data from the text file, line by line |
| `Launch` | file path (+ directory), e.g. a `.bat` |, |
| `LaunchWait` | file path (+ directory) | launches and waits until the application finishes |
| `Wait` | waiting time in seconds |, |
| `Calculation` | `Active` (active worksheet) or `All` (entire workbook) |, |

Defined names created by the documented commands: `External_Application = 1`
("External application", p. 18); `External_Interface = True` ("External
interfaces", p. 19); `Optimisation_Simulation_Coupling = 1` (§5.4, p. 20,
"particularly used with interface files for external applications").

## Xfoil column layout (pp. 18–19, condensed)

Columns in order: `Calculation` (`All`) → `Write` `C:\xfoil\Profil.dat` →
`Write` `C:\xfoil\commands.bat` → `Write` `C:\xfoil\xfoil.bat` → `Write`
`C:\xfoil\result.txt` → `Launch` `C:\xfoil\xfoil.bat` → `Wait` `5` → `Read`
`C:\xfoil\result.txt` → `Calculation` (`All`). The profile data rows
(`1 0.0004624…`, `0.95 …`, … `0.025 …`) are written to `Profil.dat`; the
batch file loads the profile, deletes any stale `result.txt`, and runs
`C:\xfoil\xfoil.exe` (XFOIL Version 6.99 in the example output). Goal:
minimise drag coefficient CD at lift coefficient CL = 0.5, Reynolds number
80,000, incidence 0–10° in 0.5° steps, from Naca 0010 by varying relative
thickness and curvature. The `Wait` of 5 in the example is an example value,
prefer `LaunchWait` semantics unless the example workbook requires `Wait`.

## GRIF / `Result_value` pattern (p. 19)

For an external application performing its own Monte Carlo simulations
(GRIF/Moca RP): declare the workbook an external interface
(`External_Interface = True`); the evaluation result is given to a parameter
named `Result_value`. The satellite-constellation example then optimises
integer `Emport_Ariane` (22–32), integer `Emport_Vega` (1–7) and real
`Delais_Lancement_Vega` (1488–10000) to minimise satellites consumed while
keeping availability ≥ 85 % (≥ 85.77 % in the extracted table) with at
least 21 operational satellites per orbital plane over 131,400 h.

## Undocumented: abstain

Error handling, non-zero exit behaviour, timeouts beyond `Wait`/`LaunchWait`,
file encoding/line endings, quoting of paths with spaces, and concurrent
evaluations: TODO / Unverified in source (§5.3 gives no rules). Confirm from
the provided Examples or CAB Innovation before asserting any of these.
