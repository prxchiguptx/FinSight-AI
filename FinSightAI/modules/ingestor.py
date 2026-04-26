import pdfplumber
import pytesseract
from pdf2image import convert_from_path

# Update this path to where you installed Tesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class FinIngestor:
    def __init__(self, path):
        self.path = path

    def extract_text(self):
        # 1. Try standard extraction first
        with pdfplumber.open(self.path) as pdf:
            text = pdf.pages[0].extract_text()
            if text and len(text.strip()) > 50:
                return text
        
        # 2. Fallback to OCR if standard fails
        print("Standard extraction failed. Starting OCR...")
        images = convert_from_path(self.path, first_page=1, last_page=1)
        return pytesseract.image_to_string(images[0])