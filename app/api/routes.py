from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
import shutil
import uuid
import os
from app.schemas.rag import QueryRequest, QueryResponse
from app.services.retrieval import RetrievalService
from app.services.reranker import Reranker
from app.services.generation import GenerationService
from app.services.ingestion import IngestionService

router = APIRouter()

retriever = RetrievalService()
reranker = Reranker()
generator = GenerationService()
ingestion_service = IngestionService()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/query", response_model=QueryResponse)
def query_rag(request: QueryRequest):

    docs = retriever.retrieve(request.question, k=10)
    ranked = reranker.rerank(request.question, docs)
    top_docs = ranked[:5]

    answer = generator.generate(request.question, top_docs)

    return QueryResponse(answer=answer)


# add workd queue
@router.post("/ingest")
async def ingest_document(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """
    Upload and ingest a textbook/document into the vector database.
    """

    if not (file.filename.endswith(".pdf") or file.filename.endswith(".txt")):
        raise HTTPException(status_code=400, detail="Only PDF and TXT files supported")

    file_id = str(uuid.uuid4())
    file_path = f"{UPLOAD_DIR}/{file_id}_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        if file.filename.endswith(".pdf"):
            background_tasks.add_task(ingestion_service.ingest_pdf, file_path)
        else:
            background_tasks.add_task(ingestion_service.ingest_txt, file_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "message": "Document ingested successfully",
        "file": file.filename
    }

    