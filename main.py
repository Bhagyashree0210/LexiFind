
import hashlib
import requests

from services.rag_service import ask_question
from pydantic import BaseModel

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException,
    Query
)

from services.pdf_processor import extract_pdf_text

from services.mongodb_service import (
    save_document,
    get_all_documents,
    get_document,
    check_connection,
    find_duplicate,
    create_hash_index
)

from services.elasticsearch_service import (
    check_es_connection,
    index_document,
    search_documents
)

from pymongo.errors import (
    PyMongoError,
    DuplicateKeyError
)

from elasticsearch import ApiError, TransportError
from elasticsearch.helpers import BulkIndexError


app = FastAPI(
    title="LexiFind API",
    description="AI-powered Legal Document Intelligence",
    version="4.0"
)


# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():

    return {
        "message": "LexiFind API is running"
    }


# ==========================================
# SYSTEM HEALTH
# ==========================================

@app.get("/health")
def health():

    try:
        mongo_status = check_connection()

    except Exception:
        mongo_status = False

    try:
        es_status = check_es_connection()

    except Exception:
        es_status = False

    return {
        "backend": "online",
        "mongodb": (
            "connected" if mongo_status
            else "disconnected"
        ),
        "elasticsearch": (
            "connected" if es_status
            else "disconnected"
        )
    }


# ==========================================
# DOCUMENT UPLOAD
# ==========================================

@app.post("/upload")
def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_bytes = file.file.read(
        20 * 1024 * 1024 + 1
    )

    if len(file_bytes) > 20 * 1024 * 1024:

        raise HTTPException(
            status_code=400,
            detail="Maximum file size is 20 MB"
        )

    # Generate SHA-256 fingerprint
    file_hash = hashlib.sha256(
        file_bytes
    ).hexdigest()

    # Check for duplicate documents
    try:

        create_hash_index()

        existing_document = find_duplicate(
            file_hash
        )

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to check document duplicates"
        )

    if existing_document:

        raise HTTPException(
            status_code=409,
            detail=(
                "Duplicate document detected. "
                "This file already exists as: "
                + existing_document["filename"]
            )
        )

    # Extract PDF text
    try:

        result = extract_pdf_text(file_bytes)

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Unable to process PDF"
        )

    if not result["full_text"].strip():

        raise HTTPException(
            status_code=400,
            detail="No selectable text found"
        )

    # Save document in MongoDB
    try:

        document_id = str(
            save_document(
                file.filename,
                result,
                file_hash
            )
        )

    except DuplicateKeyError:

        raise HTTPException(
            status_code=409,
            detail="Duplicate document detected."
        )

    except PyMongoError:

        raise HTTPException(
            status_code=503,
            detail="Unable to save document"
        )

    # Index document in Elasticsearch
    try:

        indexed_pages = index_document(
            document_id,
            file.filename,
            result["pages"]
        )

        search_status = "indexed"

    except (ApiError, TransportError, BulkIndexError):

        indexed_pages = 0
        search_status = "pending"

    return {
        "document_id": document_id,
        "filename": file.filename,
        "status": "success",
        "search_status": search_status,
        "indexed_pages": indexed_pages,
        "file_hash": file_hash,
        "data": result
    }


# ==========================================
# DOCUMENT LIBRARY
# ==========================================

@app.get("/documents")
def list_documents():

    return get_all_documents()


@app.get("/documents/{document_id}")
def retrieve_document(document_id: str):

    document = get_document(document_id)

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document


# ==========================================
# SMART SEARCH
# ==========================================

@app.get("/search")
def search(
    q: str = Query(
        ...,
        min_length=1,
        max_length=500
    )
):

    if not q.strip():

        raise HTTPException(
            status_code=400,
            detail="Enter a search query"
        )

    try:

        return search_documents(q.strip())

    except (ApiError, TransportError):

        raise HTTPException(
            status_code=503,
            detail="Search engine unavailable"
        )


# ==========================================
# AI ASSISTANT
# ==========================================

class QuestionRequest(BaseModel):

    question: str


@app.post("/ask")
def ask_ai(request: QuestionRequest):

    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Please enter a question"
        )

    try:

        return ask_question(question)

    except requests.exceptions.Timeout:

        raise HTTPException(
            status_code=504,
            detail="AI response timed out"
        )

    except Exception as e:

        print("RAG error:", e)

        raise HTTPException(
            status_code=503,
            detail="AI assistant unavailable"
        )
