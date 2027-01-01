---
name: cab-designer-external-interface
description: Drive external Windows calculation software (for example GRIF suite or Xfoil) from Cab Designer via the sequential Write/Read/Launch/LaunchWait/Wait/Calculation interface columns, .txt/.dat/.bat files, External_Application and External_Interface defined names, and Result_value. Use for "couple this external program to the optimisation/simulation", "run GRIF/Xfoil inside Cab Designer", or "the calculation is not in Excel". Do not use when the calculation already lives in the workbook (use cab-designer-optimisation or cab-designer-simulation), and do not invent other file actions, timeouts or error handling - none are documented.
metadata:
  scope: tool
  references: >-
    [User Manual EN §5.3-5.4 (pp. 18-20)](https://cabinnovation.com/node/391) and
    [references/interface-actions.md](references/interface-actions.md).
---

# Cab Designer external-application interface

"Tools" (General menu) → "External application" creates a control interface
for applications running under Windows, running them during an optimisation
or simulation and retrieving their results (§5.3, p. 18). Documented examples
are the GRIF software suite (Total) and the free Xfoil software (p. 18).

## When to use / when not to use

- **Use when:** the evaluated calculation is external to Excel and must be
  executed per evaluation, exchanging data through text/batch files
  (§5.3, p. 18).
- **Do not use when:** the workbook formulas already compute the criterion,
  plain optimisation/simulation. Do not use it for generic OS automation,
  scripting or file management: the documented action vocabulary is closed
  (below), and anything outside it is TODO / Unverified in source.

## Preconditions

- Excel with `Designer.xlam` open (§1.3); the external program installed and
  runnable from its documented location (the Xfoil example first saves
  `xfoil.exe`, `pplot.exe`, `pxplot.exe` in `C:\xfoil`, p. 19).
- Decide the outer loop first (optimisation, simulation, or coupling per
  [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md)): the interface is
  executed *by* an evaluation, it does not search by itself.

## Core workflow

1. **Declare the interface.** "External application" (Tools) creates the name
   `External_Application = 1` in the calculation file (§5.3, p. 18).
2. **Lay out action columns.** Each action is one column of an interface
   file, processed sequentially in column-number order. Row 1: action type,
   `Write`, `Read`, `Launch`, `Wait` or `Calculation` (plus `LaunchWait`,
   "launch an external application and wait until it finishes", p. 18).
   Row 2: the file path with directory, or, for `Wait`, the waiting time in
   seconds; for `Calculation`, the domain `Active` (active worksheet) or
   `All` (entire workbook) (p. 18). Colon-separated paths are *not*
   documented; manual examples use backslash paths such as `C:\xfoil\result.txt`
   (p. 18), preserve verbatim quoting rules from the example workbooks,
   TODO / Unverified in source where the manual is silent.
3. **Fill payload lines.** For `Write`, following lines are copied line by
   line from the first line of the text file being produced; for `Read`,
   they receive data from the text file line by line (§5.3, p. 18, the
   manual sentence is truncated in print; consult the Xfoil example before
   prescribing cell-to-line mapping).
4. **Wire results back.** The external result must land where the outer loop
   reads it: a normal `RESULT` criterion cell, or, when the external
   application itself performs Monte Carlo simulations (e.g.
   GRIF/Moca RP), a parameter named `Result_value` (§5.3, p. 19).
5. **External-interface workbooks.** "External interfaces" (Tools) declares a
   workbook controllable by optimisation/simulation tools by creating
   `External_Interface = True`, so it can be driven to evaluate solutions
   (p. 19). For simulation-file semantics on interface files, see §5.4
   (`Optimisation_Simulation_Coupling = 1`, p. 20) via the coupling skill.
6. **Run the outer loop** (optimisation §2.3 / simulation §3.4 / coupling §4).
   Exit condition: each evaluation has executed every column in order and
   the criterion/constraints read the returned values, e.g. the Xfoil study
   minimises CD at CL = 0.5 while varying relative thickness and curvature
   from Naca 0010 (pp. 18–19), and the GRIF/MOCA-RP constellation study
   reports availability above 85 % (p. 19).

## Inputs and outputs

| Direction | Artefact | Meaning (manual) |
| --- | --- | --- |
| In | action columns: type row, path/time/domain row, payload lines | §5.3, p. 18 |
| In | `.txt`, `.dat`, `.bat` files written/launched | §5.3, p. 18 |
| Meta | `External_Application = 1`; `External_Interface = True`; `Optimisation_Simulation_Coupling = 1` (§5.4) | pp. 18–20 |
| Out | files read back line by line; `Result_value` for external Monte Carlo | pp. 18–19 |

## Failure modes and abstention

- External program fails, files are missing, or timing races occur: the
  manual documents no error handling, exit-code checks or timeouts other
  than explicit `Wait` seconds / `LaunchWait`, TODO / Unverified in source.
  Use `LaunchWait` (not `Launch` + guessed `Wait`) when the next column
  needs the program's output, per p. 18's definition.
- Encoding, line-ending and path-quoting rules for `.txt`/`.dat`/`.bat`
  payloads are undocumented, copy the provided Examples' conventions
  ("Examples" command, General menu) and flag deviations.
- Never substitute shell scripting, COM automation or a [Cab Designer](https://cabinnovation.com/node/391) CLI:
  none is documented as the interface mechanism (§5.3 is the documented one).

## References
- [references/golden-example.md](references/golden-example.md), one sanitised XFOIL/AVL wing example from the MDO Interface Kit, with routing rationale and exit-condition artefact.

- [references/interface-actions.md](references/interface-actions.md), action
  vocabulary, Xfoil column layout, GRIF/`Result_value` pattern.
- [references/multi-domain-chaining.md](references/multi-domain-chaining.md), MDO chaining per NT-CAB-EXT-2026-006: `Delete`/`LaunchScript` primitives, sequential cycle, four golden rules, Qprop/XFOIL+AVL/GRIF/Hector architectures.
- Routing: [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
