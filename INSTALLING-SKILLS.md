<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Installing these skills with `vercel-labs/skills`

This repository is consumed with [`vercel-labs/skills`](https://github.com/vercel-labs/skills)
(the `npx skills` CLI; requires Node.js >= 22.20). Skills live in
`.agents/skills/<name>/SKILL.md`, the standard agent-skill location the CLI
discovers natively.

## The two different meanings of "scope": read this first

1. **`metadata.scope` in this repository** (`tool` or `repo`) is this
   repository's own convention: `tool` skills drive a [CAB Designer](https://cabinnovation.com/node/391) Suite
   workflow; the `repo` skill (`skill-creator`) is only for contributors
   to *this* repository.
2. **Project vs global** is the CLI's install location: project (default,
   `./<agent>/skills/`, committed and shared with a team) versus global
   (`-g`, `~/<agent>/skills/`, available across your projects).

**Caveat:** `vercel-labs/skills` does not filter by custom `metadata.scope`
values. There is no `--scope tool` flag. Filtering is by skill name only
(`--skill` / `--exclude` / `--agent`), so to honour our `tool`/`repo`
distinction you must select or exclude by name, as in the examples below.
`metadata.internal` is the CLI's own hiding mechanism and is not used here.

## Install

List what is available:

```bash
npx skills add CabOpen/cab-designer-skills --list
```

One skill, into the current project, for one agent:

```bash
npx skills add CabOpen/cab-designer-skills --skill cab-designer-simulation -a opencode
```

All suite (`scope: tool`) skills, globally for your user account, exclude
the repo-scoped authoring skill by name:

```bash
npx skills add CabOpen/cab-designer-skills --skill '*' --exclude skill-creator -g -y
```

All skills including `skill-creator` (appropriate only inside a clone of
this repository, as a project install):

```bash
npx skills add CabOpen/cab-designer-skills --all
```

Pin a release tag or commit for reproducibility (skill names use the `@` form
with the source, or pin the source ref):

```bash
npx skills add CabOpen/cab-designer-skills@v1.0.0 --skill cab-designer-optimisation
npx skills add https://github.com/CabOpen/cab-designer-skills/tree/main/.agents/skills/cab-designer-simulation
```

Preview a skill without installing (prints the prompt; omit `--agent`):

```bash
npx skills use CabOpen/cab-designer-skills@cab-designer-simulation --agent opencode
```

## Project vs global guidance

| Situation | Recommended install |
| --- | --- |
| Daily CAB Designer work across many projects | Global (`-g`) suite skills, excluding `skill-creator` |
| A CAB Designer study shared with a team | Project install; commit `skills-lock.json` so teammates restore identically with `npx skills install` |
| Working on this repository itself | Project install of all skills, or just read `.agents/skills/` directly, the repo's own `AGENTS.md` already points at `skill-creator` |

Target agents with `-a` (for example `-a opencode -a claude-code`); the CLI
supports OpenCode, Claude Code, Codex, Cursor and others. Use `--copy` where
symlinks are unavailable.

## Update, check, remove

```bash
npx skills check # report outdated/modified local installs
npx skills update # update project skills (-g for global)
npx skills update cab-designer-simulation # update one skill
npx skills install # restore from skills-lock.json
npx skills remove cab-designer-simulation # remove one installed skill
npx skills list # show installed skills and lock status
```

Updates follow the source ref recorded in `skills-lock.json` (tag or commit);
pinning (above) is how you prevent an update from moving a study to a newer
skill revision mid-project. Local edits to an installed copy show as
`modified` in `npx skills check`, treat that as a signal to contribute the
change upstream rather than to keep a divergent local copy.

## Troubleshooting

- **Skill not found:** run with `--list`; names are the directory names under
  `.agents/skills/` and must match the frontmatter `name` exactly. Quoted names with
  spaces are not expected here (all names are lowercase hyphenated).
- **`skill-creator` installed globally by mistake:** remove it
  (`npx skills remove skill-creator -g`) and reinstall the suite with
  `--exclude skill-creator`. The CLI will not do this filtering for you.
- **Private repository:** the CLI uses your configured Git authentication
  (Git credentials, `gh`, then SSH); `GITHUB_TOKEN`/`GH_TOKEN` are used only
  for anonymous-API fallbacks.
- **Telemetry:** set `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to opt out of
  `skills` usage telemetry and security-audit requests.
- **Harness does not load skills:** read the `SKILL.md` files directly; the
  repository is harness-agnostic by design (see `AGENTS.md`).
