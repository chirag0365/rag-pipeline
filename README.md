# RAG Pipeline

A robust Retrieval-Augmented Generation (RAG) pipeline built with FastAPI. It allows users to ingest documents (PDFs and Text files) into a MongoDB Atlas Vector Search database and query them using Google's Gemini Pro model for accurate, context-aware answers.

## Features

- **Document Ingestion**: Upload `.pdf` and `.txt` files to be processed and chunked.
- **Background Processing**: Ingestion happens asynchronously in the background to ensure the API remains responsive.
- **Vector Search**: Uses MongoDB Atlas Vector Search for fast and accurate context retrieval based on semantic similarity.
- **Reranking**: Improves the relevance of retrieved document chunks before they are sent to the LLM.
- **LLM Integration**: Leverages Google's `gemini-1.5-pro` model to generate answers strictly based on the provided document context.

## Prerequisites

- Python 3.8+
- MongoDB Atlas account (with a configured Vector Search index named `vector_index`)
- Google Gemini API Key

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone <repository_url>
   cd rag-pipeline
   ```

2. **Install dependencies**
   Ensure you have the required packages installed. You can install the primary dependencies via `pip`:
   ```bash
   pip install fastapi uvicorn pymongo google-generativeai pydantic-settings pydantic pdfplumber python-multipart
   ```
   *(Note: You will also need the libraries you are using for chunking, reranking, and embedding).*

3. **Environment Variables**
   Create a `.env` file in the root directory and configure the following variables:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   MONGO_URI=mongodb+srv://<username>:<password>@rag.sesisxh.mongodb.net/?appName=rag
   MONGO_DB_NAME=rag_db
   COLLECTION_NAME=chunks
   EMBEDDING_MODEL=BAAI/bge-large-en-v1.5
   ```

## Running the Application

Start the FastAPI server using Uvicorn (assuming your main application file is `main.py` which mounts the router):

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
*(Adjust the import path `app.main:app` depending on your entry point).*

## API Endpoints

### 1. Ingest Document
- **URL**: `/ingest`
- **Method**: `POST`
- **Description**: Upload a `.pdf` or `.txt` file for ingestion. The file is temporarily saved in the local `uploads/` directory and processed in the background.
- **Request Body**: `multipart/form-data` with a `file` field.
- **Response**:
  ```json
  {
    "message": "Document ingested successfully",
    "file": "example.pdf"
  }
  ```

### 2. Query RAG
- **URL**: `/query`
- **Method**: `POST`
- **Description**: Ask a question based on the ingested documents.
- **Request Body** (JSON):
  ```json
  {
    "question": "What is the main topic of the textbook?"
  }
  ```
- **Response**:
  ```json
  {
    "answer": "The generated answer based on the context..."
  }
  ```