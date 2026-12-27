"""Tests every rule using the examples written inside its own file."""
import unittest

from rentflags import check, load_rules
from rentflags.core import SEVERITIES


class TestRules(unittest.TestCase):
    def test_ids_are_unique(self):
        ids = [rule.id for rule in load_rules()]
        self.assertGreater(len(ids), 0)
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_rule(self):
        for rule in load_rules():
            with self.subTest(rule=rule.id):
                self.assertIn(rule.severity, SEVERITIES)
                for name in ("patterns", "bad_examples", "ok_examples"):
                    self.assertIsInstance(getattr(rule, name), tuple, f"{name} needs a trailing comma")
                self.assertGreaterEqual(len(rule.bad_examples), 2)
                self.assertGreaterEqual(len(rule.ok_examples), 2)
                for text in rule.bad_examples:
                    self.assertIn(rule.id, [f.rule.id for f in check(text)], text)
                for text in rule.ok_examples:
                    self.assertNotIn(rule.id, [f.rule.id for f in check(text)], text)

    def test_most_serious_first(self):
        flags = check("Many people are interested. I will mail you the keys.")
        self.assertEqual([f.rule.id for f in flags], ["keys-by-mail", "pressure"])

    def test_normal_listing_is_clean(self):
        text = "Bright 1 bedroom near campus, $1,200 a month. Message me to book a viewing."
        self.assertEqual(check(text), [])

    def test_curly_apostrophes(self):
        self.assertEqual(check("I\u2019m overseas.")[0].rule.id, "landlord-away")


if __name__ == "__main__":
    unittest.main()
