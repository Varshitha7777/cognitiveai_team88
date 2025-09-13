import pytesseract
from PIL import Image
from PIL.Image import UnidentifiedImageError  # ✅ Explicit import
import io

# Set the path to your Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# OCR function to extract text from uploaded image
async def extract_text(file):
    try:
        contents = await file.read()
        image_stream = io.BytesIO(contents)
        image_stream.seek(0)
        image = Image.open(image_stream)
        text = pytesseract.image_to_string(image)
        return {"text": text}  # ✅ Return as dictionary
    except UnidentifiedImageError:
        return {"error": "Uploaded file is not a valid image."}
    except pytesseract.TesseractNotFoundError:
        return {"error": "Tesseract executable not found. Check the path."}
    except Exception as e:
        return {"error": f"OCR failed: {str(e)}"}