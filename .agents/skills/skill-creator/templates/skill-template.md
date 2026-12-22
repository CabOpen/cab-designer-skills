---
name: cab-designer-example
description: <what it does and the trigger phrases users would say>. Use when <documented situation>. Do not use for <adjacent tool/workflow>; use <other-skill> instead.
metadata:
  scope: tool
  references: >-
    [User Manual EN §x.y](https://cabinnovation.com/node/391) and
    [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/.agents/TOOL-ROUTING.md).
---

# <Title>

<One short paragraph of rationale for a human reader: what problem this
skill solves, the underlying concept in plain language, and why the
workflow below is shaped the way it is. Cite the manual section here.>

## When to use / when not to use

- **Use when:** <documented situation, with manual citation>.
- **Do not use when:** <adjacent situations and the skill that owns them>.

## Preconditions

<What must exist first, e.g. Designer.xlam open in Excel (User Manual EN §1.3).>

## Core workflow

1. <Step with exact menu/table/defined-name wording and citation.>
2. <…>
3. Exit condition: <observable artefact the landscape must show>.

## Inputs and outputs

| Direction | Artefact | Notes |
| --- | --- | --- |
| In | `<exact name>` | <documented meaning> |
| Out | `<exact name>` | <documented meaning> |

## Failure modes and abstention

- <Symptom> → <documented remedy or operator check>.
- Anything not covered above: state `TODO / Unverified in source` and name
  the manual section/slide to confirm. Do not improvise.

## References

- [references/example.md](../references/example.md) (link real files only)
