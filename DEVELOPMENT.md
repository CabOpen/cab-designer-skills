<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
# Development

Repository machinery for maintainers. For *using* the skills to drive CAB
Designer, see [AGENTS.md](AGENTS.md); for *authoring* skills, the
repo-scoped skill
[`.agents/skills/skill-creator/SKILL.md`](.agents/skills/skill-creator/SKILL.md)
is normative (see also [CONTRIBUTING.md](CONTRIBUTING.md)).

## Layout

| Path | Contents / status |
| --- | --- |
| `.agents/skills/<name>/` | Authored skills (`SKILL.md` + `references/`); the standard agent-skill location, tracked in git |
| `guides/` | Authored use-case/how-to Markdown sources, CDS-rendered |
| `docs/` | **Generated** GitHub Pages output (HTML + `llms.txt`/`sitemap.xml`). Tracked, but never hand-edited: `cd-generate-docs` clears and recreates it |
| `*.md` (root) | `README.md`, `AGENTS.md`, `CHANGELOG.md` (generated from `changes/`), `CONTRIBUTING.md`, `DEVELOPMENT.md`, `INSTALLING-SKILLS.md`, `TOOL-ROUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `KNOWN_ISSUES.md` |
| `changes/` | Numbered CDS news fragments (`NNNN.feature`, `NNNN.doc`, …; content `:emoji: [Subject] description`) + `.keep` |
| `scripts/lint_skills.py` | Frontmatter/scope/sections/link/British-English lint |
| `.github/` | CI workflows + Dependabot configuration |
| `pyproject.toml` | CDS `[ProjectConfig]`, AutoVersion and Towncrier configuration |
| `version.properties` | Version file updated by CDS AutoVersion |
| `.secrets.baseline` | Reviewed detect-secrets registry |

Raw CAB documents (manuals, presentations, runbook PDFs and their
text extractions) are copyright CAB Innovation and are kept
maintainer-local only, outside the tracked tree (see `.gitignore`), as is
the maintainer-local extraction summary that records provenance and open
questions for audit. User-facing limitations and source conflicts are
published in [KNOWN_ISSUES.md](KNOWN_ISSUES.md).

## CDS configuration in brief

[continuous-delivery-scripts](https://github.com/ARMmbed/continuous-delivery-scripts)
drives versioning and releases from `[ProjectConfig]` in `pyproject.toml`:

- `PROGRAMMING_LANGUAGE = "CI"`, versioning, changelog and Git tags
  only; no package is built or published. The CI plugin (unlike `basic`)
  also supports licence headers via `cd-license-files`, using
  `ORGANISATION`/`COPYRIGHT_START_DATE` from `[ProjectConfig]`; CI runs it
  on every PR/release and fails on stale headers. Note: the tool inserts
  its header above `SKILL.md` frontmatter too, which would break skill
  parsing, the workflows therefore restore `SKILL.md` files (and the
  skill template) immediately after running it, and those files are
  covered by the repository `LICENSE` instead. Run it locally the same
  way if you ever need to refresh headers.
- `NEWS_DIR = "changes/"`, Towncrier `directory = "changes"`,
  AutoVersion triggers on `changes/*.major|feature|bugfix`, targets
  `version.properties` (`Version`/`MajorVersion`/`MinorVersion`/`PatchVersion`).
- Bot identity for CDS commits: `BOT_USERNAME = "supercabot"`,
  `BOT_EMAIL = "contact@cabinnovation.com"` (also set as the local and CI
  git identity).
- Dependency-update fragments: `AUTOGENERATE_NEWS_FILE_ON_DEPENDENCY_UPDATE`
  with `DEPENDENCY_UPDATE_BRANCH_PATTERN` (Dependabot branches),
  message `"Dependency upgrade: {message}"`, type `bugfix`.
- Guides: `DOCUMENTATION_GUIDES_DIR = "guides"`,
  `DOCUMENTATION_GUIDES_OUTPUT_FOLDER = "guides"`, with
  `DOCUMENTATION_DEFAULT_OUTPUT_PATH`/`..._PRODUCTION_OUTPUT_PATH = "docs"`
  and `DOCUMENTATION_SITE_URL = "https://cabopen.github.io/cab-designer-skills/"`.

Validate with `cd-check-project-config` (prints “Project configuration is
valid.”) and preview a version with
`cd-determine-version --release-type release`.

## Rendering the guides (GitHub Pages)

The guides are Markdown sources in `guides/`, rendered to HTML by
`cd-generate-docs` (continuous-delivery-scripts) using the
`[ProjectConfig]` guide settings in `pyproject.toml`
(`DOCUMENTATION_GUIDES_DIR`, `DOCUMENTATION_GUIDES_OUTPUT_FOLDER`). The
selected plugin produces no API pages, guides only, which suits this
documentation/skills repository. Guide-to-guide links are rewritten to the
rendered `.html` pages; links to skills and top-level Markdown are
repository links meant for browsing the repository. CI (`lint.yml`)
re-renders the guides as a smoke check.

```bash
pip install continuous-delivery-scripts
cd-check-project-config
cd-generate-docs --output_directory docs
```

This clears `docs/` and re-renders `guides/*.md` to HTML (plus
`llms.txt`, `llms-full.txt`, `sitemap.xml`, `robots.txt` because a site URL
is configured). Commit the regenerated `docs/` with guide changes. To
publish, enable GitHub Pages from the `main` branch, `/docs` folder, in
repository Settings > Pages. A throwaway preview can be rendered to any
other directory (e.g. `local_docs/`, git-ignored) the same way.

## Linting and checks

```bash
python scripts/lint_skills.py # frontmatter, scope, sections, links, British English
cd-detect-secrets --registry-file .secrets.baseline
cd-assert-news --local # current checkout only; CI uses --current-branch
```

## CI flows (`.github/workflows/`)

| Workflow | Trigger | What it does |
| --- | --- | --- |
| `lint.yml` | push, PR | CDS config check, skill lint, licence-header check (`cd-license-files`), CDS guides render smoke check into `docs/` |
| `assert-news.yml` | PR | `cd-assert-news` with write permissions; auto-generates and pushes a Dependabot fragment when missing (commits as supercabot) |
| `detect-secrets.yml` | PR, push to main | `cd-detect-secrets` against `.secrets.baseline` |
| `dependabot-label.yml` | PR opened/reopened by Dependabot | Creates the `dependabot` label if absent and applies it |
| `dependabot-auto-merge.yml` | PR by Dependabot | Enables auto-merge (squash); merges when required checks pass |
| `release.yml` | manual dispatch | Lint, version preview, `cd-tag-and-release` (basic plugin: tags + changelog, no package publishing) |

Required repository settings: workflow permissions “Read and write” (or a
`RELEASE_TOKEN` secret with contents/pull-request write), *Allow
auto-merge* enabled, and branch protection requiring the Lint, Assert news
and Detect secrets checks. Dependabot itself is configured in
`.github/dependabot.yml` (weekly grouped `github-actions` updates).

## Releases

Record each meaningful, generic change as one fragment under
`changes/`, and fold intermediate steps (renames, terminology sweeps,
single-guide additions) into the generic fragment they belong to rather
than fragmenting every edit. Manually authored fragments use a numbered
name; validation is delegated to the CDS `cd-assert-news` logic
(`validate_news_file` in `lint_skills.py`), which requires a
`<digits>.<type>` name and a non-empty single-line content.

- **Name:** manually authored fragments use `NNNN.<type>`, the next
  unused four-digit sequence number (zero-padded, never reused) plus the
  Towncrier/CDS type (`major`, `feature`, `bugfix`, `doc`, `removal`,
  `misc`) that drives versioning. CDS auto-generated fragments use a
  timestamp name and are accepted as generated.
- **Content:** one line. The convention for manually authored fragments
  is `:emoji: [Subject] description`, with the emoji shortcode matching
  the type (`major` → `:boom:`, `feature` → `:sparkles:`,
  `bugfix` → `:bug:`, `doc` → `:memo:`, `removal` → `:wastebasket:`,
  `misc` → `:gear:`), a short bracketed subject (`[Skills]`, `[Guides]`,
  `[Automation]`, `[Terminology]`, …) and a British English description
  of the user-visible effect, for example
  `:sparkles: [Skills] Add the CAB Designer agent skill catalogue`.

Do not rename or reformat a CDS-generated fragment solely to satisfy a
local name pattern; `lint_skills.py` applies the CDS rules.
Preview the version with `cd-determine-version --release-type release`,
then dispatch the Release workflow. CDS generates the changelog entry in
`CHANGELOG.md`, bumps `version.properties` and tags `v<version>`.
