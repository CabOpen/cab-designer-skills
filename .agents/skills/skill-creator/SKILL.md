---
name: skill-creator
description: Author, validate and add a new agent skill to the cab-designer-skills repository (scope repo), frontmatter pattern, grounding in the CAB Designer manuals, required sections, references layout, British English lint and CDS news fragments. Use when creating or editing any SKILL.md in this repository, splitting a skill, or reviewing a skill contribution. Do not use for driving Cab Designer itself; use the scope tool skills for that.
metadata:
  scope: repo
  references: >-
    [AGENTS.md](https://github.com/CabOpen/cab-designer-skills/blob/main/AGENTS.md),
    [CAB Designer product page](https://cabinnovation.com/node/391) and
    [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
---

# Author a skill for this repository

This is the repository-scoped meta-skill (`scope: repo`). It explains *how to
author* skills here; it deliberately contains no [CAB Designer](https://cabinnovation.com/node/391) behaviour,
suite knowledge belongs in the `scope: tool` skills and their `references/`,
so it is never duplicated in two places.

## When to use / when not to use

- **Use** when: creating a skill, editing an existing `SKILL.md` or its
  `references/`, deciding a skill boundary, or reviewing a contribution.
- **Not** when: the task is to drive Cab Designer optimisations, simulations,
  coupling or external interfaces, route those with
  [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md) to a `scope: tool` skill.
- **Not** for general Agent Skills authoring outside this repository: the
  grounding, lint and versioning rules below are specific to this catalogue.

## Frontmatter

Every `SKILL.md` starts with YAML frontmatter:

```markdown
---
name: cab-designer-example
description: <one paragraph: what it does, trigger phrases copied from user wording, and what it is not for>
metadata:
  scope: tool
  references: >-
    [User Manual EN §2](https://cabinnovation.com/node/391) and
    [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
---
```

- `name`, lowercase, hyphenated, identical to the directory name.
- `description`, the routing surface: include the phrases a user would
  actually say, plus an explicit "Do not use for …" clause naming adjacent
  tools. This sentence is what harnesses match against.
- `metadata.scope`, `tool` for CAB Designer Suite skills, `repo` only for
  this skill. Note: `vercel-labs/skills` ignores this value when installing;
  see [INSTALLING-SKILLS.md](https://github.com/CabOpen/cab-designer-skills/blob/main/INSTALLING-SKILLS.md).
- `metadata.references`, folded YAML list of the grounding documents.

## Required structure

1. Title, then **When to use / When NOT to use** with disambiguation against
   every adjacent CAB Designer tool.
2. **Preconditions**, what must exist (e.g. `Designer.xlam` open in Excel)
   before step 1, citing the manual.
3. **Core workflows**, numbered, agent-executable steps ending in expected
   artefacts / exit conditions. Say who performs GUI steps (operator vs
   agent-prepared workbook), see [AGENTS.md](https://github.com/CabOpen/cab-designer-skills/blob/main/AGENTS.md).
4. **Inputs and outputs**, named tables, defined names and cells by their
   exact upstream names.
5. **Failure modes and abstention**, what to do when a run stalls, a name is
   missing, or the manual is silent; the exact `TODO / Unverified in source`
   wording and the document/section to confirm.
6. **References**, pointers to `references/` files, not pasted manual text.

Use [templates/skill-template.md](templates/skill-template.md) as the good
starting point and [references/authoring-checklist.md](references/authoring-checklist.md)
before submitting.

## Write for humans as well as agents

A skill is read twice: once by an agent executing it, and once by a human
trying to understand the method well enough to trust, adapt or learn from
it. Write for both, in the same text:

- **Give the rationale, not only the steps.** Before each workflow (and
  for each non-obvious step), say in a sentence or two *why* it is done
  that way: what concept it applies, what goes wrong if it is skipped or
  reordered, and how the result will be recognised. An agent needs the
  exit condition; a human needs the reason.
- **Reference the source at the claim.** Cite the manual section/page,
  runbook, slide or concept article where the behaviour is asserted, in
  line, not only in frontmatter, so a human reader can follow the
  reference, verify the claim, and learn the underlying concept, and an
  agent can abstain precisely where the citation runs out.
- **Keep it readable.** Full sentences and short paragraphs; headings that
  mirror the reader's tasks; acronyms expanded at first use (FMECA,
  MTTF, …); tables for inputs/outputs and comparisons; concrete worked
  values only where the source gives them. Avoid telegram style,
  unexplained jargon and unexplained tolerance for ambiguity: if a term
  matters, define it once where it first bites.
- **Stay machine-actionable underneath.** Rationale supplements, never
  replaces, the agent contract: exact upstream names verbatim, numbered
  steps, settings stated explicitly, exit conditions observable. A human
  paragraph must never hide a required setting or soften a constraint.
- **Punctuation:** do not use em dashes. Use commas or full sentences
  instead (the linter enforces this).

## Grounding rules for new content

- Sole source of truth: [CAB Designer product page](https://cabinnovation.com/node/391).
  Every behaviour claim needs a citation (`User Manual EN §x.y (p. n)` or
  `Presentation V.2, slide n`).
- Preserve upstream labels, defined names, file extensions and formula
  spellings verbatim, even US spellings (`Optimization`, `Penality` [sic]).
- Gaps become `TODO / Unverified in source` plus the exact section/slide to
  confirm, and an entry in
  [KNOWN_ISSUES.md](https://github.com/CabOpen/cab-designer-skills/blob/main/KNOWN_ISSUES.md). Never
  synthesise a CLI flag, menu, law parameter or API from general knowledge.
- Conflicts between sources are recorded with both readings; the manuals take
  precedence over the (machine-translated) presentation.
- British English prose (*optimisation*, *behaviour*, *catalogue*,
  *organisation*, *licence* noun); code and identifiers exempt.

## References layout

Put extracted detail in `.agents/skills/<name>/references/<topic>.md` (parameter
tables, law lists, worked examples, failure modes) and link to it; keep
`SKILL.md` itself short enough to load as instructions. Links *within* the
skill stay relative (`references/…`); links to anything outside the skill
folder (repository docs, guides, `AGENTS.md`) must be absolute GitHub blob
URLs, `https://github.com/CabOpen/cab-designer-skills/blob/main/<path>`,
never `../../../…`, so skills keep working when installed into other
projects. Do not copy whole manual chapters inline, and never commit raw
source PDFs (see the licence note on the
[CAB Designer product page](https://cabinnovation.com/node/391)).

## Validate and version

1. Run `python scripts/lint_skills.py`, frontmatter/schema, `scope` values,
   required sections, relative links, British-English prose outside code.
2. Update [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md) and the README
   catalogue if boundaries changed.
3. Add **one numbered CDS change fragment per meaningful, generic change**
   under `changes/`, following the format below. Fold intermediate steps
   (renames, terminology sweeps, per-guide additions) into the generic
   fragment for the change they belong to, rather than fragmenting every
   edit; never reuse an existing fragment's number for a new change.

### Change fragment format

- **Name:** `NNNN.<type>` under `changes/`, where `NNNN` is the next
  unused four-digit sequence number (zero-padded, never reused) and
  `<type>` is the Towncrier/CDS type that drives versioning: `major`,
  `feature`, `bugfix`, `doc`, `removal` or `misc`.
- **Content:** a single line, `:emoji: [Subject] description`, where the
  emoji shortcode must match the type: `major` → `:boom:`,
  `feature` → `:sparkles:`, `bugfix` → `:bug:`, `doc` → `:memo:`,
  `removal` → `:wastebasket:`, `misc` → `:gear:`. The subject is one
  short bracketed area label (for example `[Skills]`, `[Guides]`,
  `[Automation]`, `[Terminology]`), followed by a description of the
  user-visible effect in British English. Example:
  `:sparkles: [Guides] Add a use-case guide for stress testing`.
- `scripts/lint_skills.py` enforces name, emoji and content format, so a
  fragment produced by `cd-create-news-file` or auto-generated for a
  Dependabot update must be renamed and rewritten to this format before
  merge (if `cd-create-news-file` is used to draft content, renumber and
  reformat its output as above).

References: [AGENTS.md](https://github.com/CabOpen/cab-designer-skills/blob/main/AGENTS.md),
[CAB Designer product page](https://cabinnovation.com/node/391) and
[TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).
