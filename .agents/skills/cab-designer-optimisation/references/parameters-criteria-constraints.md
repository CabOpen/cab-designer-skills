<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Parameters, criterion and constraints (User Manual EN §2.2, pp. 6–8)

## The `DATA` table

Created by "Parameters" in the Optimisation menu, in the active sheet.
Row 1: parameter name. Row 2: type. Following columns: variation range or
values *k* and *n*. Fifth column optionally: initial value (p. 6).
Eight types via drop-down (p. 7):

| Type | Documented meaning |
| --- | --- |
| Real | between min and max values |
| Integer | between min and max values |
| Binary | 0 or 1 |
| Alphanumeric | one value among *k* (1 to 9) |
| Permutation | values 1..*k* differently ordered |
| Combination | *k* values chosen from *n* (1 to 9) without repetition |
| Repetition | *k* values chosen from *n* with possible repetition |
| Arrangement | *k* values chosen from *n*, ordered, without repetition |

§1.1 (p. 4) summarises the same families as "real, integer, binary,
alphanumeric, permutation, combination with or without repetition and
arrangement". An alphanumeric variable can name a class and look up a
catalogue of properties in a database (§2.1, p. 6). TODO / Unverified in
source: any maximum number of parameters (presentation slide 13 says
"< 100 spreadsheet parameters"; the manual is silent).

## The `RESULT` table and `Objective` cell

"Criteria and Constraints" creates `RESULT`: a calculation result to be
maximised or minimised (drop-down), plus any number of inequality
constraints between two cells (p. 7). The performance function is then
entered in the `Objective` cell, as in the manual's example (p. 8; line
break added):

```excel
=IF(F4="Max";1;-1)*E4+F11*IF(D11="Penality";-SUM(MAX(0;F7-D7);MAX(0;F9-D9));SUM(IF(D7>F7;LOG(D7-F7);-10^9);IF(D9>F9;LOG(D9-F9);-10^9)))
```

Notes for transcription:

- `Penality` is the manual's spelling inside the formula (prose: "penalty",
  p. 8). Preserve it; renaming the drop-down value without the CAB-provided
  workbook is TODO / Unverified in source.
- The drop-down chooses temporary violation authorised (penalty method) or
  prohibited (barrier/interior point method) (p. 8).

## Penalty and barrier mathematics (p. 8, as printed)

The factor ranges "0 to 1015" as printed, evidently 10¹⁵, but
TODO / Unverified in source: confirm the intended bound before relying on
the top of the range.

Penalty method:

```text
Violation = Σ min(0, Value − Threshold) over constraints
Performance = if(Maximum, 1, −1) × Criterion
              + Factor × Violation × Loop number / Optimisation loop number
```

Interior point method:

```text
Barrier function = Σ if(Value > Threshold, Log(Value − Threshold), −10^9)
Performance = if(Maximum, 1, −1) × Criterion + Factor × Barrier function
```

The manual's formulas are reproduced in structure only; the printed
summation/notation is degraded in extraction. For any production formula,
transcribe from the manual page (p. 8) or the provided example workbooks
("Examples" command, General menu, p. 9), not from this summary alone.
