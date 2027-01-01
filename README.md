<!--
Copyright (C) 2026 CAB Innovation or its affiliates and Contributors. All rights reserved.
SPDX-License-Identifier: Apache-2.0
-->
[![Guides](https://img.shields.io/badge/docs-GitHub%20Pages-blue?logo=github)](https://cabopen.github.io/cab-designer-skills/)
[![CAB Designer Suite](https://img.shields.io/badge/docs-CAB%20Designer%20Suite-brightgreen)](https://cabinnovation.com/node/391)

# CAB Designer Suite: agent skills

**[CAB Designer](https://cabinnovation.com/node/391)** is a powerful
optimisation, simulation and dependability suite that lives inside
Microsoft Excel. It is also, by design, a *human-driven* tool: you open a
workbook, fill in tables, press menu buttons, and read the answers. That is
wonderful for an engineer at a keyboard, and awkward for a coding agent,
which needs precise, step-by-step instructions it can follow and verify.

That gap is what this repository fills.

## Why this repository exists

The suite's operational knowledge, which menu, which table, which defined
name, in which order, and with which settings, was previously confined to
manuals, presentations and runbooks. Without a faithful encoding of
that knowledge, an agent asked to optimise a wing or simulate a
constellation would be obliged to improvise, and unqualified improvisation
has no place in safety- or mission-critical engineering.

So we turned the official CAB documentation into **agent skills**: small,
focused instruction packs that teach a harness-agnostic agent how to
prepare a workbook, drive each documented workflow, and interpret the
results, and, just as importantly, where the documentation stops. Every
skill is grounded solely in the sources above; where a manual is silent,
the skill says `TODO / Unverified in source` and names the exact section
to confirm, rather than inventing a menu, a flag or a formula.

The skills are also deliberately *honest about the boundary* between agent
and operator. Cab Designer has no documented headless or command-line
mode: the agent prepares and checks the workbook structure, issues exact
run instructions, and interprets what the operator brings back. That loop
(prepare, run, interpret, iterate) is described in
[AGENTS.md](AGENTS.md) and used consistently in every guide.

The practical goal throughout is speed to a working model. Setting up a
project spreadsheet in this suite means getting many small things right at
once: the correct tables, defined names, formulas, solver settings and
output cells, in the correct order. Done by hand from manuals alone, that
setup is slow and error-prone, and it is where new users most often stall.
These skills exist to remove that friction: an agent following them can
assemble a correct, runnable project workbook quickly and easily, so the
user's time goes into the engineering decisions (what to optimise, under
which constraints and uncertainties) rather than into tool mechanics.

## What Cab Designer gives you

Cab Designer is distributed as Excel packages from the
[downloads page](https://cabinnovation.com/logiciels/download.html):
the **V3 complete suite** (the `Designer.xlam` add-in), which integrates the dependability
modules listed below, New Cabtree, New Supercab, Petricab and Cabmodel;
a **preliminary V4** that additionally integrates New Failcab natively
(those five core skills were grounded in the V2 manual and updated with
V3 deltas, see [KNOWN_ISSUES.md](KNOWN_ISSUES.md)); and each
module standalone. Licence keys are sent by e-mail separately, downloads may arrive extensionless or blocked (rename to `.zip`, then unzip), the standalone dependability modules ship as secured `.xlam` add-ins or workbooks per their technical notes (the downloads page badges say `.xlsm`; where they differ, the technical notes prevail, see [KNOWN_ISSUES.md](KNOWN_ISSUES.md)), and macro
files must be unblocked before use. A licence (several editions are
offered) can be bought from CAB Innovation's
[shop](https://www.cabinnovation.com/shop/), this repository contains no
CAB Designer software and cannot grant a licence.

At its core (the V2/V3 optimisation engine) the suite provides:

- **Hybrid optimisation**, genetic algorithms (global) combined with
  simplex / Nelder–Mead (local), over real, integer, binary, alphanumeric,
  permutation, combination and arrangement variables, with penalty or
  interior-point constraint handling, and maximum-likelihood adjustment of
  probabilistic models with a Fischer matrix for Wald confidence intervals.
- **Monte Carlo simulation**, twenty named probability laws (seventeen in
  the V3 manual, see [KNOWN_ISSUES.md](KNOWN_ISSUES.md)), with mean,
  standard-deviation, quantile and threshold-exceedance outputs.
- **Coupling** of optimisation to simulation results (a mean, a quantile
  Qα, a loss probability), including the rough-then-fine screening that
  makes stochastic optimisation affordable.
- **An external-application interface**, sequential `Write` / `Read` /
  `Launch` / `LaunchWait` / `Wait` / `Calculation` actions that drive
  Windows software (the documented examples are the GRIF suite and Xfoil)
  via text and batch files, turning Excel into a multidisciplinary
  optimisation hub.

Around that core sits the dependability family: fault trees (New Cabtree),
Markov chains (New Supercab), stochastic Petri nets (Petricab),
reliability-law fitting and degradation modelling (Cabmodel), and
APR/FMECA worksheets (New Failcab). The umbrella skill
`cab-designer-dependability` routes between them.

## The skills

Skills live in [`.agents/skills/`](.agents/skills/), the standard
agent-skill location, and fall into three groups. **Core** skills drive
the optimisation/simulation engine; **dependability** skills cover the
safety and reliability modules (and the umbrella that routes between
them); and one **repo-scoped** skill teaches contributors how to extend
this catalogue itself.

| Skill | Scope | Use it for | Security |
| --- | --- | --- | --- |
| [cab-designer-optimisation](.agents/skills/cab-designer-optimisation/SKILL.md) | `tool` | Maximise/minimise a criterion under constraints; maximum-likelihood adjustment | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-optimisation/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-optimisation) |
| [cab-designer-simulation](.agents/skills/cab-designer-simulation/SKILL.md) | `tool` | Monte Carlo distributions of calculation results | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-simulation/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-simulation) |
| [cab-designer-optimisation-simulation-coupling](.agents/skills/cab-designer-optimisation-simulation-coupling/SKILL.md) | `tool` | Optimise a simulation result directly | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-optimisation-simulation-coupling/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-optimisation-simulation-coupling) |
| [cab-designer-external-interface](.agents/skills/cab-designer-external-interface/SKILL.md) | `tool` | Couple Windows calculation software via files and batch launch, the MDO chaining mechanism | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-external-interface/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-external-interface) |
| [cab-designer-assessment-and-curves](.agents/skills/cab-designer-assessment-and-curves/SKILL.md) | `tool` | Evaluate one configuration; plot 2D/3D performance curves | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-assessment-and-curves/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-assessment-and-curves) |
| [cab-designer-design-of-experiments](.agents/skills/cab-designer-design-of-experiments/SKILL.md) | `tool` | Experiment-plan optimisation: D-optimal/mixture designs, sensitivity sequences, response-surface fitting | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-design-of-experiments/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-design-of-experiments) |
| [cab-designer-dependability](.agents/skills/cab-designer-dependability/SKILL.md) | `tool` | Umbrella dependability framing: identify → quantify → cross-check → act across the methods below | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-dependability/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-dependability) |
| [cab-designer-new-failcab](.agents/skills/cab-designer-new-failcab/SKILL.md) | `tool` | APR (5 guide words) and FMECA/FMEA (CEI 812, MIL-STD-1629A, Automobile IPR), Fault database enrichment, AND/OR filtering | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-new-failcab/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-new-failcab) |
| [cab-designer-new-cabtree](.agents/skills/cab-designer-new-cabtree/SKILL.md) | `tool` | Fault trees (CEI 61025): Top Event, MOCUS minimal cut sets, Birnbaum/Fussell-Vesely | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-new-cabtree/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-new-cabtree) |
| [cab-designer-new-supercab](.agents/skills/cab-designer-new-supercab/SKILL.md) | `tool` | Markov chains and architectures: transient/stationary solvers, redundancy UDFs | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-new-supercab/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-new-supercab) |
| [cab-designer-petricab](.agents/skills/cab-designer-petricab/SKILL.md) | `tool` | Stochastic Petri nets: timed discrete-event simulation, mean availability, generators | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-petricab/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-petricab) |
| [cab-designer-cabmodel](.agents/skills/cab-designer-cabmodel/SKILL.md) | `tool` | Fit reliability/degradation laws to ALT/REX data (MLE, acceleration laws, AIC/BIC, Fisher CIs); neural metamodels | [![Security: A — Skills Directory](https://www.skillsdirectory.com/api/skills/cabopen-cab-designer-cabmodel/badge)](https://www.skillsdirectory.com/skills/cabopen-cab-designer-cabmodel) |
| [skill-creator](.agents/skills/skill-creator/SKILL.md) | `repo` | Authoring and validating new skills in this repository (contributors only) |  |

Which tool when, and, just as importantly, when *not*, is decided in
[TOOL-ROUTING.md](TOOL-ROUTING.md). The umbrella dependability skill is the
place to start when the question is a whole study rather than a single
calculation.

## Learn by design case: the guides

Skills say *how each tool works*; the
[guides](guides/index.md) show *how real design problems decompose*. Each
guide takes one recognisable case, designing a drone, simulating a
satellite constellation, planning a solar plant or a wind farm or next
year's market garden, stress-testing a system, fitting reliability data,
designing an experiment plan, assessing dependability, chaining discipline
solvers (MDO), modelling degradation, fault trees, Markov processes,
Petri nets, Monte Carlo estimation, and walks through which tools to use,
in what order, what to expect at each step, and where the sources run out.
Every guide links the CAB runbooks and examples it is grounded in, plus
background reading on the underlying concepts.

If you are new to the suite, read the guide closest to your problem before
opening a skill in the abstract: the sequencing is the lesson.

## Quick start

You need Node.js ≥ 22.20 (for `vercel-labs/skills`). Preview what this
repository offers, then install just the skill you need into your project:

```bash
npx skills add CabOpen/cab-designer-skills --list
npx skills add CabOpen/cab-designer-skills --skill cab-designer-simulation -a opencode
```

Or install every suite skill, user-wide, excluding the repo-only authoring
skill:

```bash
npx skills add CabOpen/cab-designer-skills --skill '*' --exclude skill-creator -g -y
```

One caveat worth knowing up front: the installer does **not** filter on
this repository's `metadata.scope` values (`tool` / `repo`), select or
exclude skills by name, as above. Full instructions, project-vs-global
semantics, updates, pinning and troubleshooting are in
[INSTALLING-SKILLS.md](INSTALLING-SKILLS.md).

## How this repository is put together

- **[AGENTS.md](AGENTS.md)**, for agents: what this repository is for,
  prerequisites on the operator's machine, how to choose and run a skill,
  the grounding rules, and the limits of what an agent can drive.
- **Top-level Markdown**, [TOOL-ROUTING.md](TOOL-ROUTING.md) (which tool
  when), [INSTALLING-SKILLS.md](INSTALLING-SKILLS.md),
  [CONTRIBUTING.md](CONTRIBUTING.md), [DEVELOPMENT.md](DEVELOPMENT.md)
  (repository machinery: CDS releases, guide rendering, CI),
  [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md) and
  [KNOWN_ISSUES.md](KNOWN_ISSUES.md) (where the sources conflict or run out).
- **[`.agents/skills/`](.agents/skills/)**, one directory per skill;
  `SKILL.md` plus `references/`.
- **`guides/`**, the use-case guides described above, rendered to
  `docs/` for GitHub Pages.
- **`scripts/lint_skills.py`**, **`changes/`**, **`pyproject.toml`** and
  **`.github/workflows/`**, validation, numbered change fragments
  (`changes/NNNN.<type>`), and versioning/releases via
  [continuous-delivery-scripts](https://github.com/ARMmbed/continuous-delivery-scripts).

Provenance deserves one explicit sentence: the CAB manuals and
presentations behind these skills are © CAB Innovation and are **not**
redistributed here, maintainers keep working copies locally only. The
public source of truth is the
[CAB Designer product page](https://cabinnovation.com/node/391) and the
[downloads page](https://cabinnovation.com/logiciels/download.html).

## Contributing

Start with [AGENTS.md](AGENTS.md) for using the suite and the
`skill-creator` skill for authoring; run `python scripts/lint_skills.py`,
and add one numbered change fragment (`changes/NNNN.<type>`) per
meaningful change. Write
prose in British English; preserve upstream identifiers verbatim. The
practical details live in [CONTRIBUTING.md](CONTRIBUTING.md) and
[DEVELOPMENT.md](DEVELOPMENT.md).

## Licence

Code and documentation in this repository: Apache-2.0 (see
[LICENSE](LICENSE)). CAB Designer, its manuals and presentations remain
© CAB Innovation; this repository redistributes none of them.
