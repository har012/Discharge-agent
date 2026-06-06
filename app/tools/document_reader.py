from app.tools.pdf_reader import PDFReader
from app.tools.ocr_reader import OCRReader

from app.utils.cache import Cache


class DocumentReader:

    def __init__(self):

        self.pdf_reader = PDFReader()
        self.ocr_reader = OCRReader()

    def extract_text(self, pdf_path):

        cache_file = Cache.get_cache_path(pdf_path)

        # Read cached OCR result
        if cache_file.exists():

            print(f"[CACHE HIT] {pdf_path}")

            return cache_file.read_text(
                encoding="utf-8"
            )

        # Try native PDF extraction first
        text = self.pdf_reader.read_pdf(pdf_path)

        if len(text.strip()) < 100:

            print(f"[OCR FALLBACK] {pdf_path}")

            text = self.ocr_reader.extract_text(
                pdf_path
            )

        # Save result
        cache_file.write_text(
            text,
            encoding="utf-8"
        )

        return text