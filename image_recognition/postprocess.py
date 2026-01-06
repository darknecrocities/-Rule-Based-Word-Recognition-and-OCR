# Example postprocess_ocr.py snippet
from typing import List, Dict, Any
from text_recognition.tokenizer import normalize

def postprocess_ocr(ocr_output: List[Dict[str, Any]], conf_threshold: float = 0.5) -> List[str]:
    result = []
    for item in ocr_output:
        if item.get("confidence", 0) >= conf_threshold:
            result.append(normalize(item["token"]))
    return result
