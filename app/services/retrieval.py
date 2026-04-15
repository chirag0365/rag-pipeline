from app.services.embedding import EmbeddingService
from app.services.vector_store import VectorStore

class RetrievalService:

    def __init__(self):
        self.vector_store = VectorStore()
        self.embedder = EmbeddingService()

    def retrieve(self, query, k=10):
        query_vector = self.embedder.embed([query])[0]
        return self.vector_store.search(query_vector, k)