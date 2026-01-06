import cv2
import numpy as np
from PIL import Image, ImageFilter, ImageOps


def preprocess_image(path: str) -> Image.Image:
    """
    OCR preprocessing optimized for screenshots
    (dark mode, light mode, mixed languages)
    """

    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Image not found: {path}")

    # Resize small images
    h, w = img.shape[:2]
    if w < 800:
        img = cv2.resize(img, (w * 2, h * 2), interpolation=cv2.INTER_CUBIC)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Contrast enhancement
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    gray = clahe.apply(gray)

    # Gentle denoising (DO NOT destroy thin text)
    gray = cv2.bilateralFilter(gray, 9, 75, 75)

    # Convert to PIL
    pil_img = Image.fromarray(gray)

    # Final polish
    pil_img = ImageOps.autocontrast(pil_img)
    pil_img = pil_img.filter(ImageFilter.SHARPEN)

    return pil_img
