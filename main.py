
from src.pdf_loader import extract_text

pdf_path = "data/documents/attention.pdf"

text = extract_text(pdf_path)

print(text[:3000])
