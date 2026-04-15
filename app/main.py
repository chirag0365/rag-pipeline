from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Textbook RAG")

app.include_router(router)