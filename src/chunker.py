
def chunk_document(document, chunk_size=1000, overlap=200):

    chunks = []

    for page in document["pages"]:

        text = page["text"]

        if not text:
            continue

        start = 0
        chunk_index = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            chunks.append({
                "filename": document["filename"],
                "page_number": page["page_number"],
                "chunk_index": chunk_index,
                "text": chunk_text
            })

            chunk_index += 1
            start += chunk_size - overlap

    return chunks
