import pytesseract
import re
import cv2
import numpy as np
from PIL import Image
import pandas as pd

# 🧼 Image Preprocessing for OCR
def preprocess_image(image: Image.Image) -> Image.Image:
    img = np.array(image)

    # Handle grayscale images safely
    if len(img.shape) == 2 or (len(img.shape) == 3 and img.shape[2] == 1):
        gray = img
    else:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Resize to improve OCR accuracy
    resized = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)

    # Apply Gaussian blur
    blur = cv2.GaussianBlur(resized, (5, 5), 0)

    # Apply thresholding
    _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    return Image.fromarray(thresh)

# 🔍 OCR with Confidence Filtering
def run_ocr(image: Image.Image) -> str:
    processed = preprocess_image(image)
    data = pytesseract.image_to_data(processed, output_type=pytesseract.Output.DATAFRAME)

    # Filter out low-confidence words
    filtered = data[data.conf.astype(float) > 60]
    return " ".join(filtered.text.dropna())

# 🧹 Clean OCR Text
def clean_ocr_text(text: str) -> str:
    return re.sub(r'[^\x00-\x7F]+', ' ', text).strip()

# 💊 Regex-Based Medicine Extraction with Frequency
def extract_medicines_and_dosages(text: str):
    # Match: Medicine Dosage Frequency (optional)
    pattern = r"\b([A-Z][a-zA-Z]+)\s+(\d+(?:mg|ml|g))\s+(.*?)(?:\n|$)"
    matches = re.findall(pattern, text)

    return [
        {
            "medicine": m[0],
            "dosage": m[1],
            "frequency": m[2].strip(),
            "valid": True
        }
        for m in matches
    ]