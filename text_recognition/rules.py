import re
from dataclasses import dataclass
from typing import Callable, Dict, Any, List

# ----------------------
# Precompiled Patterns
# ----------------------

RE_NUMBER = re.compile(r"\d+(?:[.,]\d+)?")
RE_DATE = re.compile(r"\d{1,2}/\d{1,2}/\d{2,4}")
RE_PROPER = re.compile(r"[A-Z][a-z]+(?:'[A-Z][a-z]+)?")

# ----------------------
# Rule Definition
# ----------------------

@dataclass(frozen=True)
class Rule:
    """
    Represents a single expert-system rule.

    priority: higher value fires first
    """
    name: str
    priority: int
    predicate: Callable[[str, Dict[str, Any]], bool]
    action: Callable[[str, Dict[str, Any]], Dict[str, Any]]
    description: str


# ----------------------
# Predicate Functions
# ----------------------

def is_number(token: str, ctx: Dict[str, Any]) -> bool:
    return bool(RE_NUMBER.fullmatch(token))


def is_date(token: str, ctx: Dict[str, Any]) -> bool:
    return bool(RE_DATE.fullmatch(token))


def is_known_word(token: str, ctx: Dict[str, Any]) -> bool:
    return ctx["lexicon"].contains(token)


def is_hyphenated_known(token: str, ctx: Dict[str, Any]) -> bool:
    parts = token.split("-")
    return len(parts) > 1 and all(ctx["lexicon"].contains(p) for p in parts)


def is_proper_noun(token: str, ctx: Dict[str, Any]) -> bool:
    """
    Proper noun if:
    - Capitalized in original form
    - Alphabetic
    - Not in lexicon (avoids 'Monday' false positives)
    """
    original = ctx.get("original", "")
    if ctx["lexicon"].contains(token):
        return False
    return bool(RE_PROPER.fullmatch(original))


def too_long(token: str, ctx: Dict[str, Any]) -> bool:
    return len(token) > 50


def fallback_unknown(token: str, ctx: Dict[str, Any]) -> bool:
    return True


# ----------------------
# Rule Factory
# ----------------------

def make_rules() -> List[Rule]:
    """
    Returns rules sorted by descending priority.

    Rule evaluation complexity:
        O(R) per token in worst case
    """

    rules = [
        Rule(
            name="InvalidLongToken",
            priority=100,
            predicate=too_long,
            action=lambda t, c: {
                "class": "invalid_long_token",
                "confidence": 0.2
            },
            description="Token exceeds maximum allowed length"
        ),

        Rule(
            name="Date",
            priority=90,
            predicate=is_date,
            action=lambda t, c: {
                "class": "date",
                "confidence": 0.95
            },
            description="Token matches date pattern (MM/DD/YYYY)"
        ),

        Rule(
            name="Number",
            priority=80,
            predicate=is_number,
            action=lambda t, c: {
                "class": "number",
                "confidence": 0.95
            },
            description="Token is numeric"
        ),

        Rule(
            name="HyphenatedKnown",
            priority=70,
            predicate=is_hyphenated_known,
            action=lambda t, c: {
                "class": "hyphenated_word",
                "confidence": 0.9
            },
            description="Hyphenated token where all parts exist in lexicon"
        ),

        Rule(
            name="KnownWord",
            priority=60,
            predicate=is_known_word,
            action=lambda t, c: {
                "class": "known_word",
                "confidence": 0.9
            },
            description="Token exists in lexicon"
        ),

        Rule(
            name="ProperNoun",
            priority=50,
            predicate=is_proper_noun,
            action=lambda t, c: {
                "class": "proper_noun",
                "confidence": 0.6
            },
            description="Capitalized alphabetic token not in lexicon"
        ),

        Rule(
            name="Unknown",
            priority=0,
            predicate=fallback_unknown,
            action=lambda t, c: {
                "class": "unknown",
                "confidence": 0.3
            },
            description="Fallback rule for unmatched tokens"
        ),
    ]

    return sorted(rules, key=lambda r: r.priority, reverse=True)
