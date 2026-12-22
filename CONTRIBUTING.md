<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Contributing

Thanks for improving the [CAB Designer](https://cabinnovation.com/node/391) Suite skills. Two documents govern
contributions, this file is only a signpost to them:

- **[AGENTS.md](AGENTS.md)**, how this repository is used to drive the CAB
  Designer Suite (prerequisites, tool selection, the standard agent loop,
  grounding rules and driving limits). Binding for suite work.
- **[`.agents/skills/skill-creator/SKILL.md`](.agents/skills/skill-creator/SKILL.md)**
  (`scope: repo`), normative for authoring: frontmatter pattern, required
  sections, references layout, templates, validation checklist, lint and
  change fragments. Follow it before creating or editing any skill, guide
  or document.

In short: write prose in British English (upstream identifiers verbatim),
ground every behaviour claim in the CAB documentation with
`TODO / Unverified in source` where it is silent, run
`python scripts/lint_skills.py`, and add one numbered CDS fragment
(`changes/NNNN.<type>`, content `:emoji: [Subject] description`) per
meaningful user-visible change. See [DEVELOPMENT.md](DEVELOPMENT.md) for the
repository machinery (CDS configuration, guide rendering, CI flows).
