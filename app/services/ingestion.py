from app.services.chunking import chunk_text
from app.services.embedding import EmbeddingService
from app.services.vector_store import VectorStore
import uuid
import pdfplumber

class IngestionService:

    def __init__(self):
        self.vector_store = VectorStore()
        self.embedder = EmbeddingService()
# test  change pdfplumber to a better library
    def ingest_pdf(self, file_path):
        text=""
        print("here2")
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                text += f"\n\n[Page {i+1}]\n"
                text += page.extract_text()

        chunks = chunk_text(text)
        print("here")
        vectors = self.embedder.embed(chunks)


        ids = [str(uuid.uuid4()) for _ in chunks]
        payloads = [{"text": chunks[i]} for i in range(len(chunks))]
        self.vector_store.upsert(ids, vectors, payloads)

    def ingest_txt(self, file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        chunks = chunk_text(text)
        vectors = self.embedder.embed(chunks)
        ids = [str(uuid.uuid4()) for _ in chunks]
        payloads = [{"text": chunks[i]} for i in range(len(chunks))]
        self.vector_store.upsert(ids, vectors, payloads)