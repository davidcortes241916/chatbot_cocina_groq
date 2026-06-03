import faiss
import numpy as np

class VectorStore:
    def __init__(self, dimension):
        self.index = faiss.IndexFlatL2(dimension)
        self.texts = []

    def add(self, vectors, texts):
        self.index.add(np.array(vectors))
        self.texts.extend(texts)

    def search(self, query_vector, k=3):
        _, idx = self.index.search(np.array(query_vector), k)
        return [self.texts[i] for i in idx[0]]
