"""Check control balance, distinct wording, action reversal and executed policy labels."""

import unittest
from collections import Counter

from routing import FORMS, SEEDS, decode, questions, split


class PaymentRouting(unittest.TestCase):
    def test_full_cross(self):
        seen = set()
        for part, seeds in SEEDS.items():
            if part != "train":
                self.assertTrue(set(FORMS["train"]).isdisjoint(FORMS[part]))
            invoices = [r for seed in seeds for r in split(part, seed, 480 if part == "train" else 24)]
            tasks = questions(invoices)
            self.assertEqual(len(tasks), len(invoices))
            self.assertEqual(len({r["id"] for r in invoices}), len(invoices))
            self.assertFalse(seen.intersection(r["id"] for r in tasks))
            seen.update(r["id"] for r in tasks)
            self.assertEqual(Counter(r["answer"] for r in tasks), dict.fromkeys("ABCD", len(tasks) // 4))
            outcomes = decode(invoices, [dict(r, predicted=r["answer"]) for r in tasks])
            self.assertTrue(all(r["predicted"] == r["expected"] for r in outcomes))
            for i in range(0, len(invoices), 6):
                first, second = invoices[i : i + 3], invoices[i + 3 : i + 6]
                self.assertLess(first[0]["drop"], first[0]["limit"])
                self.assertEqual(first[1]["drop"], first[1]["limit"])
                self.assertGreater(first[2]["drop"], first[2]["limit"])
                for a, b in zip(first, second, strict=True):
                    self.assertEqual(a["before"] - a["after"], a["drop"])
                    self.assertEqual((a["before"], a["after"]), (b["before"], b["after"]))
                    self.assertEqual(sorted(a["clause"]), sorted(b["clause"]))
                    self.assertNotEqual(a["answer"], b["answer"])

    def test_missing_output(self):
        rows = split("dev", SEEDS["dev"][0], 1)
        with self.assertRaises(ValueError):
            decode(rows, [])
