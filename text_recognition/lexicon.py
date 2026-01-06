from typing import Dict, Iterable
import os

# -----------------------
# Trie Node & Lexicon
# -----------------------

class TrieNode:
    __slots__ = ("children", "is_word")

    def __init__(self):
        self.children: Dict[str, "TrieNode"] = {}
        self.is_word: bool = False


class TrieLexicon:
    """
    Trie-based lexicon for fast word lookup.

    Time Complexity:
        Insert: O(k)
        Lookup: O(k)
    Space Complexity:
        O(Σ|w|) for all words
    """

    def __init__(self):
        self.root = TrieNode()
        self.word_count = 0

    def insert(self, word: str) -> None:
        node = self.root
        for c in word.lower():
            node = node.children.setdefault(c, TrieNode())
        if not node.is_word:
            node.is_word = True
            self.word_count += 1

    def contains(self, word: str) -> bool:
        if not word:
            return False
        node = self.root
        for c in word.lower():
            if c not in node.children:
                return False
            node = node.children[c]
        return node.is_word


# -----------------------
# Load Lexicons
# -----------------------

def load_lexicon(path: str) -> TrieLexicon:
    """
    Load a single lexicon file into a TrieLexicon.

    Each line represents one word.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"Lexicon file not found: {path}")

    lex = TrieLexicon()
    with open(path, encoding="utf-8") as f:
        for line in f:
            word = line.strip()
            if word:
                lex.insert(word)
    return lex


def load_lexicons(base_path: str = "data") -> Dict[str, TrieLexicon]:
    """
    Load all supported language lexicons.

    Returns:
        {
            "eng": TrieLexicon,
            "tl": TrieLexicon,
            "kpg": TrieLexicon
        }
    """
    return {
        "eng": load_lexicon(os.path.join(base_path, "lexicon_en.txt")),
        "tl": load_lexicon(os.path.join(base_path, "lexicon_tl.txt")),
        "kpg": load_lexicon(os.path.join(base_path, "lexicon_kpg.txt")),
    }


# -----------------------
# Language Detection
# -----------------------

def detect_language(
    tokens: Iterable[str],
    lexicons: Dict[str, TrieLexicon],
    default: str = "eng"
) -> str:
    """
    Detect dominant language based on lexicon hits.

    Strategy:
        Count how many tokens appear in each lexicon.
        Select language with highest score.

    Time Complexity:
        O(T · L · k)
        T = tokens, L = languages, k = avg token length
    """
    if not tokens:
        return default

    scores = {lang: 0 for lang in lexicons}

    for tok in tokens:
        for lang, lex in lexicons.items():
            if lex.contains(tok):
                scores[lang] += 1

    best_lang = max(scores, key=scores.get)
    return best_lang if scores[best_lang] > 0 else default
