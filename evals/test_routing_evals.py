#!/usr/bin/env python3
#
# Copyright (C) 2026-2027 CAB Innovation or its affiliates and Contributors. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
"""Pytest suite for the compact routing evaluation cases.

Run: ``python -m pytest evals/ -q`` (no selector configured: validates the
case file and the self-test selector only).

Scoring a live router: set ``ROUTING_SELECTOR=module:function`` (a callable
taking a prompt and returning the first-selected skill name); each case
then asserts, via unittest helpers, that the selected skill equals the
expected skill and is not among the forbidden skills.
"""

from __future__ import annotations

import os
import unittest
from pathlib import Path

import pytest

from run_routing_evals import (
    _self_test_selector,
    canonical,
    load_cases,
    resolve_selector,
    validate_cases,
)

CASES = load_cases()
_SELECTOR_SPEC = os.environ.get("ROUTING_SELECTOR", "")


def _live_selector(prompt: str) -> str:
    return resolve_selector(_SELECTOR_SPEC)(prompt)


class TestCaseFile(unittest.TestCase):
    def test_cases_present(self) -> None:
        self.assertTrue(CASES, "routing-evals.jsonl must contain cases")

    def test_cases_valid(self) -> None:
        failures = validate_cases(CASES)
        self.assertEqual(failures, [], "case file must validate:\n" + "\n".join(failures))

    def test_ids_unique(self) -> None:
        ids = [case["id"] for case in CASES]
        self.assertEqual(len(ids), len(set(ids)), "case ids must be unique")

    def test_expected_skill_never_forbidden(self) -> None:
        for case in CASES:
            with self.subTest(case=case["id"]):
                self.assertNotIn(
                    canonical(case["expected_skill"]),
                    {canonical(s) for s in case["forbidden_skills"]},
                )


@pytest.mark.skipif(not _SELECTOR_SPEC, reason="ROUTING_SELECTOR not set (schema/self-test only)")
class TestLiveRouting(unittest.TestCase):
    def test_first_selected_skill(self) -> None:
        for case in CASES:
            with self.subTest(case=case["id"]):
                selected = canonical(str(_live_selector(case["prompt"])))
                self.assertEqual(selected, canonical(case["expected_skill"]))
                self.assertNotIn(selected, {canonical(s) for s in case["forbidden_skills"]})


class TestSelfTestSelector(unittest.TestCase):
    """The built-in deterministic selector must route every golden case."""

    def test_self_test_selector_routes_all_cases(self) -> None:
        for case in CASES:
            with self.subTest(case=case["id"]):
                selected = canonical(_self_test_selector(case["prompt"]))
                self.assertEqual(selected, canonical(case["expected_skill"]))
                self.assertNotIn(selected, {canonical(s) for s in case["forbidden_skills"]})
