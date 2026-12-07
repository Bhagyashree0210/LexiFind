
from pymongo import MongoClient
from datetime import datetime, timezone
from bson import ObjectId

from config import (
    MONGODB_HOST,
    MONGODB_USERNAME,
    MONGODB_PASSWORD,
    DATABASE_NAME
)

client = MongoClient(
    MONGODB_HOST,
    username=MONGODB_USERNAME,
    password=MONGODB_PASSWORD,
    authSource="admin",
    serverSelectionTimeoutMS=10000
)

db = client[DATABASE_NAME]
documents = db["documents"]


def check_connection():
    client.admin.command("ping")
    return True


# Create unique index for file hashes
def create_hash_index():

    documents.create_index(
        "file_hash",
        unique=True,
        sparse=True
    )


# Check whether the document already exists
def find_duplicate(file_hash):

    document = documents.find_one({
        "file_hash": file_hash
    })

    if document:
        document["_id"] = str(document["_id"])

    return document


# Save document with SHA-256 hash
def save_document(filename, data, file_hash=None):

    document = {
        "filename": filename,
        "total_pages": data["total_pages"],
        "word_count": data["word_count"],
        "full_text": data["full_text"],
        "pages": data["pages"],
        "uploaded_at": datetime.now(timezone.utc),
        "status": "processed"
    }

    if file_hash is not None:
        document["file_hash"] = file_hash

    result = documents.insert_one(document)

    return str(result.inserted_id)


def get_all_documents():

    result = []

    for document in documents.find(
        {},
        {"full_text": 0, "pages": 0}
    ).sort("uploaded_at", -1):

        document["_id"] = str(document["_id"])
        result.append(document)

    return result


def get_document(document_id):

    if not ObjectId.is_valid(document_id):
        return None

    document = documents.find_one({
        "_id": ObjectId(document_id)
    })

    if document:
        document["_id"] = str(document["_id"])

    return document
