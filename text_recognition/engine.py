from typing import Dict, Any, List
from functools import lru_cache
from .tokenizer import tokenize, normalize
from .rules import make_rules


def detect_language_per_token(token: str, lexicons: Dict[str, Any], default="eng") -> str:
    token_norm = token.lower()
    scores = {}
    for lang, lex in lexicons.items():
        try:
            scores[lang] = 1 if lex.contains(token_norm) else 0
        except Exception:
            scores[lang] = 0

    best_lang = max(scores, key=scores.get)
    return best_lang if scores[best_lang] > 0 else default


def classify_text(
    text: str,
    lexicons: Dict[str, Any],
    lang: str = "auto",
    min_confidence: float = 0.4
) -> List[Dict[str, Any]]:
    """
    Platinum-grade text classifier:
    - Multi-language support (per token)
    - Confidence scoring based on rule + lexicon
    - Rule priorities and first-match evaluation
    - Robust handling of errors / missing lexicons
    - Explanation facility for each token
    """
    tokens = tokenize(text)
    norm_tokens = [normalize(t) for t in tokens]
    rules = make_rules()
    results = []

    for raw, token in zip(tokens, norm_tokens):

        # -------------------------
        # Language Detection
        # -------------------------
        detected_lang = lang
        if lang == "auto":
            try:
                detected_lang = detect_language_per_token(token, lexicons)
            except Exception:
                detected_lang = "unknown"

        # Fallback to English lexicon if missing
        lexicon = lexicons.get(detected_lang) or lexicons.get("eng")

        ctx = {"lexicon": lexicon, "original": raw}

        fired_rules = []
        classification = {"class": "unknown", "confidence": min_confidence}

        # -------------------------
        # Rule Evaluation
        # -------------------------
        for rule in rules:
            try:
                if rule.predicate(token, ctx):
                    fired_rules.append(rule.name)
                    classification = rule.action(token, ctx)

                    # Assign confidence per rule type
                    if rule.name == "KnownWord":
                        classification["confidence"] = 0.95
                    elif rule.name == "HyphenatedKnown":
                        classification["confidence"] = 0.9
                    elif rule.name == "Number":
                        classification["confidence"] = 0.98
                    elif rule.name == "DatePattern":
                        classification["confidence"] = 0.92
                    elif rule.name == "ProperNoun":
                        classification["confidence"] = 0.85
                    elif rule.name == "LongToken":
                        classification["confidence"] = 0.5
                    else:
                        classification["confidence"] = min_confidence

                    break  # first-match priority
            except Exception:
                continue  # safe skip failing rule

        # -------------------------
        # Hyphenated token across languages (optional Platinum)
        # -------------------------
        if "-" in token and classification["class"] == "unknown":
            parts = token.split("-")
            known_parts = sum(1 for part in parts if any(lex.contains(part) for lex in lexicons.values()))
            if known_parts == len(parts):
                classification["class"] = "hyphenatedword"
                classification["confidence"] = 0.9
                fired_rules.append("HyphenatedMultiLang")

        # -------------------------
        # Long token handling (>50 chars)
        # -------------------------
        if len(token) > 50:
            classification["class"] = "invalid_long_token"
            classification["confidence"] = 0.3
            fired_rules.append("LongToken")

        # -------------------------
        # Append results
        # -------------------------
        results.append({
            "token": raw,
            "normalized": token,
            "language": detected_lang,
            "class": classification["class"],
            "confidence": classification["confidence"],
            "rules_fired": fired_rules
        })

    return results
