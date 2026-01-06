# Rule-Based Word Recognition & OCR Expert System

## 🧠 Project Overview
This project implements a **rule-based expert system** for word recognition and classification from both **plain text** and **images** using Optical Character Recognition (OCR).

The system combines:
- Deterministic NLP techniques (tokenization, lexicons, rules)
- OCR-based text extraction
- Explainable decision-making (rule tracing)

It is designed as an **Intelligent Systems** project emphasizing transparency, algorithmic reasoning, and complexity analysis rather than black-box machine learning.

---

## ✨ Features

### Text Recognition
- Regex-based tokenization (supports words, numbers, hyphenated terms)
- Normalization (lowercasing)
- Trie-based lexicon lookup
- Rule-based classification:
  - Known word
  - Proper noun
  - Number
  - Date
  - Hyphenated known word
  - Invalid long token
- Explanation facility (rules fired per token)

### Image Recognition (OCR)
- Robust preprocessing:
  - Grayscale conversion
  - Contrast normalization (CLAHE)
  - Noise reduction
  - Screenshot-aware handling (light/dark backgrounds)
- OCR using EasyOCR
- Post-processing with confidence filtering
- Reuse of text-based rules for classification

### Multi-language Support
- English (`eng`)
- Tagalog (`tl`)
- Kapampangan supported via lexicon-based detection

---

## 📁 Project Structure
```
project/
├─ cli.py
├─ text_recognition/
│ ├─ tokenizer.py
│ ├─ lexicon.py
│ ├─ rules.py
│ ├─ engine.py
│ └─ explain.py
├─ image_recognition/
│ ├─ preprocess.py
│ ├─ ocr.py
│ └─ postprocess.py
├─ data/
│ ├─ lexicon_en.txt
│ ├─ lexicon_tl.txt
│ ├─ lexicon_kpg.txt
│ ├─ samples_text/
│ └─ samples_images/
├─ tests/
│ ├─ test_tokenizer.py
│ ├─ test_rules.py
│ ├─ test_lexicon.py
│ └─ test_ocr.py
├─ README.md
└─ Complexity_Review.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment
```
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
```
### 2️⃣ Install Dependencies
```
pip install -r requirements.txt
```
```
Required libraries:
numpy
pillow
opencv-python
easyocr
torch
```

### ▶️ Usage
```
Text-Mode
python cli.py --text "Magandang umaga world" --lang auto
```
```
Image-mode
python cli.py --image data/samples_images/sample.png --lang auto
```

Output Format
```
[
  {
    "token": "Magandang",
    "normalized": "magandang",
    "language": "tl",
    "class": "known_word",
    "confidence": 0.85,
    "rules_fired": ["KnownWord"]
  }
]
```