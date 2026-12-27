"""Checks for the proposed evidence-backed module rules."""

import csv
import json
from pathlib import Path
from unittest import TestCase

from .membership import RULES, evaluate, examples


def board(short):
    table = Path("report/functional_blocks/harvest/catalogue/reconciliation/boards.csv")
    with table.open(encoding="utf8") as f:
        project = next(
            r["project_id"] for r in csv.DictReader(f) if r["short"] == short
        )
    return json.loads(
        (
            Path("parts") / project / "oomp_normalized/analysis/functional_blocks.yaml"
        ).read_bytes()
    )


class MembershipTests(TestCase):
    def test_two_vendors(self):
        for short in ("9cb623", "178a0c"):
            self.assertEqual(
                [m["qualifies"] for m in examples(board(short))], [True, False]
            )

    def test_indicator(self):
        light, mcu = examples(board("5fe10d"))
        self.assertTrue(mcu["qualifies"])
        self.assertFalse(light["qualifies"])
        self.assertEqual(
            [k for k, v in light["checks"].items() if not v], ["external_pixel_command"]
        )

    def test_missing_input(self):
        d = board("9cb623")
        for p in d["components"]["JP1"]["pins"]:
            if p["pin"] == "2":
                p["net"] = "broken"
        self.assertFalse(examples(d)[0]["qualifies"])

    def test_missing_or_extra_blocks(self):
        d = board("9cb623")
        blocks = {b["id"]: b for b in d["blocks"]}
        evidence = examples(d)[0]["checks"]
        for required in evidence:
            subset = {k: v for k, v in evidence.items() if k != required}
            self.assertFalse(evaluate(RULES[0], blocks, subset)["qualifies"])
        del blocks["B4"]
        self.assertTrue(evaluate(RULES[0], blocks, evidence)["qualifies"])
        blocks["extra"] = blocks["B2"]
        self.assertTrue(evaluate(RULES[0], blocks, evidence)["qualifies"])
        evidence["addressable_pixel"] = ["B2"]
        self.assertFalse(evaluate(RULES[0], blocks, evidence)["qualifies"])
