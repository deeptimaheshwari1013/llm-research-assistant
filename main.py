
from src.pdf_loader import extract_document
from src.chunker import chunk_document

pdf_path = "data/documents/attention.pdf"

document = extract_document(pdf_path)

chunks = chunk_document(document)

print("Total chunks:", len(chunks))

for chunk in chunks[:3]:

    print("\n--------------------")
    print("Page:", chunk["page_number"])
    print("Chunk:", chunk["chunk_index"])
    print("Text:", chunk["text"][:200])
