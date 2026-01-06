import re
from typing import List

# Compiled once at import time → faster repeated calls (Gold optimization)
TOKEN_PATTERN = re.compile(
    r"""
    [A-Za-z]+(?:-[A-Za-z]+)*     # Words with optional hyphens
    |
    \d+(?:[.,]\d+)?              # Integers or decimals (OCR-safe)
    """,
    re.VERBOSE
)

MAX_TOKEN_LENGTH = 50  # Used by rules (invalid_long_token)

def tokenize(text: str) -> List[str]:
    """
    Split input text into word-level tokens.

    Complexity:
        Time: O(n) — regex scans the input string once
        Space: O(t) — number of extracted tokens

    Handles:
        - Alphabetic words
        - Hyphenated words (state-of-the-art)
        - Numbers and decimals (2025, 12.5)
    """
    if not text:
        return []
    return TOKEN_PATTERN.findall(text)

def normalize(token: str) -> str:
    """
    Normalize token for lexicon lookup and rule evaluation.

    Current strategy:
        - Lowercasing only (language-agnostic, OCR-safe)

    Complexity:
        Time: O(k) where k = token length
    """
    return token.lower()
