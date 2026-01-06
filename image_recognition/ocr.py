# image_recognition/ocr.py
from typing import List, Dict, Any
from PIL import Image
import easyocr
import numpy as np  # <- add this import

# Initialize EasyOCR reader once (English + Tagalog + Kapampangan)
reader = easyocr.Reader(['en', 'tl'], gpu=True)  # Set gpu=True if you have CUDA

def ocr_words(img: Image.Image, lang: str = "auto") -> List[Dict[str, Any]]:
    """
    Perform OCR on a PIL image and return a list of tokens with confidence.
    
    Args:
        img: PIL.Image object
        lang: "en", "tl", or "auto" (EasyOCR ignores 'auto'; uses both languages)
    
    Returns:
        List of dictionaries:
        [
            {"token": "Hello", "confidence": 0.95},
            {"token": "world", "confidence": 0.88},
            ...
        ]
    """
    # Convert PIL image to numpy array
    img_np = np.array(img)

    # EasyOCR returns list of [bbox, text, confidence]
    results = reader.readtext(img_np)

    output = []
    for bbox, text, conf in results:
        if text.strip():  # ignore empty strings
            output.append({
                "token": text.strip(),
                "confidence": float(conf)
            })

    return output
