import fitz
from pathlib import Path


class PDFReader:

    def read_pdf(self, pdf_path):

        doc = fitz.open(pdf_path)

        text = ""

        for page in doc:
            text += page.get_text()

        return text

    def read_patient_folder(self, folder_path):

        folder = Path(folder_path)

        documents = {}

        for pdf in folder.glob("*.pdf"):

            try:

                documents[pdf.name] = self.read_pdf(pdf)

            except Exception as e:

                documents[pdf.name] = f"ERROR: {str(e)}"

        return documents