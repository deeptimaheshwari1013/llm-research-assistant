import faiss
import numpy as np


class VectorStore:

    def __init__(self, dimension):
        self.dimension = dimension

        # Create a flat inner-product index
        self.index = faiss.IndexFlatIP(dimension)

    def add_embeddings(self, embeddings):

        # FAISS expects float32 NumPy arrays
        embeddings = np.array(embeddings).astype("float32")

        # Normalize vectors for cosine similarity
        faiss.normalize_L2(embeddings)

        # Add vectors to the index
        self.index.add(embeddings)

    def search(self, query_embedding, top_k=3):

        query_embedding = np.array(query_embedding).astype("float32")

        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(query_embedding, top_k)

        return scores, indices