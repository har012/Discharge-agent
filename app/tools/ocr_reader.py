import fitz
import pytesseract

from PIL import Image
import io

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

class OCRReader:

    def extract_text(self, pdf_path):

        doc = fitz.open(pdf_path)

        final_text = ""

        for page in doc:

            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

            img_bytes = pix.tobytes("png")

            image = Image.open(io.BytesIO(img_bytes))

            text = pytesseract.image_to_string(image)

            final_text += "\n" + text

        return final_text