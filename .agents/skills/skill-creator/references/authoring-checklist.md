<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Skill authoring checklist

Run through this list (mirrored in `scripts/lint_skills.py` where automatable)
before submitting a new or edited skill.

## Grounding

- [ ] Every behaviour claim cites `User Manual EN §x.y (p. n)`, the French
      manual equivalently, or `Presentation V.2, slide n`.
- [ ] No CLI flag, menu, law parameter, file format or API appears that is
      absent from [[CAB Designer](https://cabinnovation.com/node/391) product page](https://cabinnovation.com/node/391).
- [ ] Gaps are `TODO / Unverified in source` with the exact section/slide to
      confirm, and logged in
      [KNOWN_ISSUES.md](https://github.com/CabOpen/cab-designer-skills/blob/main/KNOWN_ISSUES.md).
- [ ] Source conflicts record both readings; manuals outrank the
      machine-translated presentation.
- [ ] Upstream spellings preserved verbatim (`Optimization`, `Penality`
      [sic], `Fischer`/`Fisher_matrix`, `Init/End`, `.xlam`, `.bat`).

## Structure

- [ ] Frontmatter: `name` matches the directory; `description` has trigger
      phrases and a "Do not use for …" clause; `metadata.scope` is `tool`
      (or `repo` for skill-creator only); `metadata.references` present.
- [ ] Sections: When to use / when not to use (with disambiguation),
      Preconditions, Core workflow (ending in exit conditions), Inputs and
      outputs, Failure modes and abstention, References.
- [ ] Detail lives in `references/`, linked, not pasted into `SKILL.md`.
- [ ] Human-readable as well as agent-actionable: rationale given for each
      workflow/step (why, and what goes wrong otherwise), sources cited in
      line at the claim, acronyms expanded at first use, full sentences.
      Exact names, numbered steps and exit conditions are not softened by
      the explanatory prose.
- [ ] Routing docs updated if boundaries changed:
      [README.md](https://github.com/CabOpen/cab-designer-skills/blob/main/README.md) catalogue and
      [TOOL-ROUTING.md](https://github.com/CabOpen/cab-designer-skills/blob/main/TOOL-ROUTING.md).

## Language and hygiene

- [ ] British English prose (*optimisation*, *behaviour*, *catalogue*,
      *licence* as noun, *authorise*, *customise*, *summarise*); identifiers
      and quoted upstream labels exempt.
- [ ] Relative links resolve; no absolute `C:\` paths in committed docs.
- [ ] No raw source PDFs or extracted text committed (see MANIFEST licence
      note) and no unrelated files added.

## Validation and versioning

- [ ] Routing evaluation cases in `evals/routing-evals.jsonl` added or
      updated for every boundary change (one clean-fit and one
      boundary-trap case per affected boundary, unique `id`, expected
      skill never forbidden); `python evals/run_routing_evals.py
      --self-test` and `python -m pytest evals/ -q` pass.
- [ ] `python scripts/lint_skills.py` passes (or failures are reported).
- [ ] One numbered CDS change fragment per distinct change added under
      `changes/` in the `NNNN.<type>` format with
      `:emoji: [Subject] description` content (emoji shortcode matching
      the type), written in British English; never bundle unrelated
      changes into one fragment, never reuse or overwrite a fragment,
      numbers never reused.
- [ ] Report states which checks could not be run, per AGENTS.md.
