"""The engine: loads every rule file and runs it against a listing."""
import importlib
import pkgutil
import re
from dataclasses import dataclass

SEVERITIES = ("low", "medium", "high")


@dataclass(frozen=True)
class Rule:
    id: str            # short unique name, e.g. "gift-card-payment"
    title: str         # what the user sees
    why: str           # why this is a warning sign, in plain English
    severity: str      # "low", "medium" or "high"
    patterns: tuple    # regular expressions; any match raises the flag
    bad_examples: tuple   # text that MUST be flagged (used as tests)
    ok_examples: tuple    # text that must NOT be flagged (used as tests)

    def find(self, text):
        """Return the matching piece of text, or None."""
        for pattern in self.patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0)
        return None


@dataclass(frozen=True)
class Flag:
    rule: Rule
    matched: str


def load_rules():
    """Import every file in rentflags/rules and collect its RULE."""
    from . import rules

    found = []
    for module_info in pkgutil.iter_modules(rules.__path__):
        module = importlib.import_module(f"{rules.__name__}.{module_info.name}")
        found.append(module.RULE)
    return sorted(found, key=lambda rule: rule.id)


def check(text):
    """Check a listing or message. Returns flags, most serious first."""
    text = " ".join(text.replace("\u2019", "'").split())
    flags = []
    for rule in load_rules():
        matched = rule.find(text)
        if matched:
            flags.append(Flag(rule, matched))
    return sorted(flags, key=lambda f: SEVERITIES.index(f.rule.severity), reverse=True)
