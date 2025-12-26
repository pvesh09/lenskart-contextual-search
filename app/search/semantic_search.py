import faiss
import numpy as np

class SemanticSearchEngine:
    def __init__(self, embeddings):
        self.dimension = len(embeddings[0])
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(np.array(embeddings).astype("float32"))

    def search(self, query_embedding, top_k=5):
        query_vector = np.array([query_embedding]).astype("float32")
        distances, indices = self.index.search(query_vector, top_k)
        return indices[0], distances[0]
