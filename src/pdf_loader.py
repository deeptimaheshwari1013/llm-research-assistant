
from pypdf import PdfReader
from pathlib import Path


def extract_document(pdf_path):

    reader = PdfReader(pdf_path)

    document = {
        "filename": Path(pdf_path).name,
        "total_pages": len(reader.pages),
        "pages": []
    }

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        document["pages"].append({
            "page_number": page_number,
            "text": text.strip() if text else ""
        })

    return document
