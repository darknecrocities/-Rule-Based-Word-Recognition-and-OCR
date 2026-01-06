import argparse
import json

from text_recognition.engine import classify_text
from text_recognition.lexicon import load_lexicons
from image_recognition.preprocess import preprocess_image
from image_recognition.ocr import ocr_words
from image_recognition.postprocess import postprocess_ocr


def main():
    parser = argparse.ArgumentParser(
        description="Rule-Based Word Recognition & OCR Expert System"
    )
    parser.add_argument("--text", help="Input text")
    parser.add_argument("--image", help="Path to image")
    parser.add_argument("--lang", default="auto", help="eng | tl | auto")

    args = parser.parse_args()

    lexicons = load_lexicons()

    if args.text:
        results = classify_text(args.text, lexicons, args.lang)
        print(json.dumps(results, indent=2, ensure_ascii=False))

    elif args.image:
        img = preprocess_image(args.image)
        ocr_output = ocr_words(img, args.lang)
        tokens = postprocess_ocr(ocr_output)
        results = classify_text(" ".join(tokens), lexicons, args.lang)
        print(json.dumps(results, indent=2, ensure_ascii=False))

    else:
        print("Provide --text or --image")
        exit(1)


if __name__ == "__main__":
    main()
