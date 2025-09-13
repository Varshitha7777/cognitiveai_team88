from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import io

from backend.ocr_utils import run_ocr, clean_ocr_text, extract_medicines_and_dosages
from backend.ner_utils import extract_entities

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Welcome to the AI Prescription Verifier API"}

@app.get("/status")
def status():
    return {"status": "Backend is running"}

@app.post("/analyze_prescription")
async def analyze_prescription(file: UploadFile = File(...)):
    try:
        contents = await file.read()

        if file.content_type == "text/plain":
            raw_text = contents.decode("utf-8")
        else:
            image = Image.open(io.BytesIO(contents))
            raw_text = run_ocr(image)

        cleaned_text = clean_ocr_text(raw_text)
        medicines = extract_medicines_and_dosages(cleaned_text)
        ner_entities = extract_entities(cleaned_text)

        return {
            "original_text": raw_text,
            "cleaned_text": cleaned_text,
            "medicines": medicines,
            "ner_entities": ner_entities
        }

    except Exception as e:
        print(f"❌ Error in /analyze_prescription: {e}")
        return {
            "error": str(e),
            "original_text": "",
            "cleaned_text": "",
            "medicines": [],
            "ner_entities": []
        }