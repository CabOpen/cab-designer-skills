#!/usr/bin/env python3
#
# Copyright (C) 2026-2027 CAB Innovation or its affiliates and Contributors. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
"""Compact routing evaluation runner for the dependability skills.

Each line of ``routing-evals.jsonl`` is one case: a realistic prompt, the
skill a router should select first (``expected_skill``) and the skills it
must not select (``forbidden_skills``). Scoring is deterministic at the
first-selected-skill level, with a secondary forbidden-skill check:
a case passes only if the selected skill equals ``expected_skill`` and
is not in ``forbidden_skills``.

HOW IT WORKS, IN ONE PARAGRAPH
-------------------------------
A *router* is whatever reads a user prompt and picks the FIRST skill to
run (in practice your agent harness matching the prompt against each
``SKILL.md`` ``description:``). This runner never calls an LLM itself.
You supply the router as a Python callable, ``module:function``, taking
a prompt string and returning a skill name. The runner feeds it every
case prompt, canonicalises short ids (``failcab`` ->
``cab-designer-new-failcab``), and prints PASS/FAIL per case.

THE THREE MODES
---------------
1. NO SELECTOR (default): ``python evals/run_routing_evals.py``
   Validates the case file (JSON, unique ids, known skill names,
   expected never forbidden) and then STOPS with exit code 2, scoring
   nothing. Exit 2 is deliberate: with no router there is nothing to
   score, and a silent pass would be meaningless.

2. SELF-TEST: ``python evals/run_routing_evals.py --self-test``
   Scores a tiny built-in KEYWORD matcher defined in this file
   (``_self_test_selector``). This tests the HARNESS ITSELF (file
   parsing, scoring logic, report format), not any real agent. It is a
   smoke test: if it fails, the measuring instrument is broken; if it
   passes, you have learned nothing about any LLM. Values: must print
   ``15/15 passed`` and exit 0 on the shipped cases.

3. REAL TEST (live router): 
   ``python evals/run_routing_evals.py --selector your_module:your_function``
   or, under pytest,
   ``ROUTING_SELECTOR=your_module:your_function python -m pytest evals/ -q``
   Your function receives each case prompt and must return the name of
   the FIRST skill that should run (canonical directory name, or one of
   the short ids in ``SKILL_ALIASES``). Only this mode measures a real
   router. Typical implementations:
     a. Call your harness/LLM with the skill catalogue and the prompt,
        take its first answer, return it (see ``llm_prompt()`` and
        ``build_selector_from_answers`` below for the paste-in version).
     b. Wrap an existing router (e.g. an OpenCode skill matcher) and
        return its top pick.

HOW TO TEST TWO LLMS AND COMPARE THEM
-------------------------------------
1. For each LLM, paste the prompt printed by ``llm_prompt()`` (or use
   ``python -c "from evals.run_routing_evals import llm_prompt; print(llm_prompt())"``).
   It lists every skill with its one-line purpose and the 15 case
   prompts numbered, and demands JSON only:
   ``{"fc-01": "cab-designer-new-failcab", ...}``.
2. Save each model's reply to a file, e.g. ``answers-model-a.json``.
3. Score a file (no Python code needed):
   ``python evals/run_routing_evals.py --answers answers-model-a.json``
   Repeat for model B. Compare the per-case PASS/FAIL lines and the
   totals; a FAIL line names the boundary to sharpen in that skill's
   ``description:``.

The live router is harness-specific (OpenCode, Claude, ...), so the
selector is injected, never hard-coded here. ``--self-test`` scores the
built-in deterministic keyword selector in this file so the harness
itself can be verified end to end without a live agent.
"""

from __future__ import annotations

import argparse
import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals" / "routing-evals.jsonl"
SKILLS_DIR = ROOT / ".agents" / "skills"

# Short ids used in the case file map onto directory names.
SKILL_ALIASES = {
    "failcab": "cab-designer-new-failcab",
    "cabtree": "cab-designer-new-cabtree",
    "supercab": "cab-designer-new-supercab",
    "petricab": "cab-designer-petricab",
    "cabmodel": "cab-designer-cabmodel",
    "dependability": "cab-designer-dependability",
}


def canonical(skill: str) -> str:
    return SKILL_ALIASES.get(skill, skill)


def load_cases(path: Path = EVALS) -> list[dict]:
    cases = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            cases.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{number}: invalid JSON: {exc}") from exc
    return cases


def validate_cases(cases: list[dict]) -> list[str]:
    failures: list[str] = []
    known = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    seen_ids: set[str] = set()
    for case in cases:
        cid = case.get("id", "<missing id>")
        if cid in seen_ids:
            failures.append(f"{cid}: duplicate case id")
        seen_ids.add(cid)
        for key in ("id", "prompt", "expected_skill", "forbidden_skills", "boundary"):
            if key not in case:
                failures.append(f"{cid}: missing key {key!r}")
        expected = canonical(case.get("expected_skill", ""))
        if expected not in known:
            failures.append(f"{cid}: unknown expected_skill {case.get('expected_skill')!r}")
        forbidden = {canonical(s) for s in case.get("forbidden_skills", [])}
        for skill in sorted(forbidden):
            if skill not in known:
                failures.append(f"{cid}: unknown forbidden skill {skill!r}")
        if expected in forbidden:
            failures.append(f"{cid}: expected_skill is also forbidden")
    return failures


# --- Built-in deterministic selector (self-test only) ---------------------

_RULES = [
    ("cab-designer-new-failcab", ("fmeca", "preliminary risk", "failure modes", "severity", "worksheet", "criticality", "detection rating", "failcab", "apr")),
    ("cab-designer-new-cabtree", ("minimal cut", "top event", "top-event", "feared-event", "feared event", "static probability", "boolean", "common-cause", "common cause")),
    ("cab-designer-new-supercab", ("steady-state", "steady state", "constant repair", "constant failure", "exponential duration", "mean time to restoration", "transient unavailability", "spare-part", "spare part", "repairable system")),
    ("cab-designer-petricab", ("shared", "day shift", "synchronis", "batch staging", "wear-out", "queue blocking", "cannibalis", "maintenance bay", "token")),
    ("cab-designer-dependability", ("pick the right model", "dependability assessment", "document boundaries", "which model", "choose the tool")),
]

_NEGATIONS = {
    "not a fault tree": "cab-designer-new-supercab",
    "not a": None,
}


def _self_test_selector(prompt: str) -> str:
    text = prompt.lower()
    if "not a fault tree" in text:
        return "cab-designer-new-supercab"
    if "ignore maintenance crews" in text or "static feared-event" in text:
        return "cab-designer-new-cabtree"
    best_skill, best_score = "", 0
    for skill, keywords in _RULES:
        score = sum(1 for kw in keywords if kw in text)
        if score > best_score:
            best_skill, best_score = skill, score
    return best_skill


# --- Scoring ----------------------------------------------------------------

def score(selector, cases: list[dict]) -> tuple[int, list[str]]:
    """Return (failures count, report lines). Selector: prompt -> skill name."""
    report: list[str] = []
    failures = 0
    for case in cases:
        selected = canonical(str(selector(case["prompt"])))
        expected = canonical(case["expected_skill"])
        forbidden = {canonical(s) for s in case.get("forbidden_skills", [])}
        ok = selected == expected and selected not in forbidden
        if not ok:
            failures += 1
        report.append(
            f"{'PASS' if ok else 'FAIL'} {case['id']:8} expected={expected} "
            f"selected={selected or '<none>'} boundary={case.get('boundary', '')}"
        )
    return failures, report


def llm_prompt(cases: list[dict] | None = None) -> str:
    """The exact prompt to paste into any LLM for a REAL routing test.

    It hands the model the skill catalogue (name + one-line purpose, taken
    from each SKILL.md description) and the 15 case prompts, and demands
    JSON only, so the reply can be saved and scored with ``--answers``.
    """
    if cases is None:
        cases = load_cases()
    lines = [
        "You are a skill router for the CAB Designer Suite. For each numbered",
        "user prompt below, reply with the name of the ONE skill that should",
        "run FIRST. Use only the skill names listed. Reply with JSON only",
        "(one entry per case id, no explanation), for example:",
        '{"<case-id>": "<skill-name>"}',
        "",
        "Skills:",
    ]
    catalogue = {
        "cab-designer-new-failcab": "APR/FMECA worksheets (inductive failure-mode tables with criticality)",
        "cab-designer-new-cabtree": "fault trees (static Boolean probability, minimal cut sets, importance)",
        "cab-designer-new-supercab": "Markov chains (constant-rate repairable systems, availability/MTTF)",
        "cab-designer-petricab": "stochastic Petri nets (timed, resource/queue dynamics, non-exponential delays)",
        "cab-designer-cabmodel": "fitting reliability/degradation laws to test or field data",
        "cab-designer-dependability": "umbrella router: frames a whole dependability study and picks a method",
        "cab-designer-optimisation": "deterministic optimisation of a spreadsheet criterion",
        "cab-designer-simulation": "Monte Carlo distribution of one configuration",
        "cab-designer-external-interface": "driving external Windows solvers (XFOIL, GRIF, ...) from Excel",
    }
    for name, purpose in catalogue.items():
        lines.append(f"- {name}: {purpose}")
    lines += ["", "Prompts:"]
    for case in cases:
        lines.append(f'{case["id"]}: "{case["prompt"]}"')
    lines += [
        "",
        "Save your answers as JSON to evals/answers/<model-id>.json",
        "(replace <model-id> with your own model identifier, lowercase,",
        "hyphen-separated, no spaces), then reply with only the path you saved.",
    ]
    return "\n".join(lines)


def build_selector_from_answers(path: Path, cases: list[dict]):
    """Return a selector backed by an LLM answers file {case_id: skill}."""
    try:
        answers = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read answers file {path}: {exc}") from exc
    if not isinstance(answers, dict):
        raise ValueError(f"{path}: answers must be a JSON object {{case_id: skill_name}}")
    by_prompt = {case["prompt"]: case["id"] for case in cases}

    def _from_answers(prompt: str) -> str:
        case_id = by_prompt.get(prompt)
        if case_id is None:
            raise KeyError(f"prompt not in case file: {prompt[:60]!r}")
        if case_id not in answers:
            raise KeyError(f"no answer for case {case_id} in {path}")
        return str(answers[case_id])

    return _from_answers


def resolve_selector(spec: str):
    module_name, _, func_name = spec.partition(":")
    if not module_name or not func_name:
        raise ValueError("--selector must be module:function")
    fn = getattr(importlib.import_module(module_name), func_name)
    return fn


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--evals", type=Path, default=EVALS)
    parser.add_argument("--selector", help="REAL TEST: module:function returning the first-selected skill for a prompt")
    parser.add_argument("--answers", type=Path, help="REAL TEST: JSON file {case_id: skill_name} from an LLM (see llm_prompt()); scored without code")
    parser.add_argument("--print-prompt", action="store_true", help="print the paste-in prompt for an LLM and exit")
    parser.add_argument("--self-test", action="store_true", help="SMOKE TEST ONLY: score the built-in keyword matcher, not a real agent")
    args = parser.parse_args(argv)

    cases = load_cases(args.evals)
    failures = validate_cases(cases)
    if failures:
        print("routing-evals: case file invalid:")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"routing-evals: {len(cases)} cases valid")

    if args.print_prompt:
        print(llm_prompt(cases))
        return 0

    if args.self_test:
        selector = _self_test_selector
    elif args.answers:
        selector = build_selector_from_answers(args.answers, cases)
    elif args.selector:
        selector = resolve_selector(args.selector)
    else:
        print("routing-evals: no selector supplied.")
        print("  REAL TEST:   --answers <llm-answers.json>  (see --print-prompt)")
        print("  REAL TEST:   --selector module:function")
        print("  SMOKE TEST:  --self-test  (built-in keyword matcher, not a real agent)")
        return 2

    failed, report = score(selector, cases)
    for line in report:
        print(line)
    print(f"routing-evals: {len(cases) - failed}/{len(cases)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
