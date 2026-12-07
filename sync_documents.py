
from services.mongodb_service import (
    get_all_documents,
    get_document
)

from services.elasticsearch_service import (
    create_index,
    index_document
)

create_index()

documents = get_all_documents()

total_pages = 0

for item in documents:

    document = get_document(item["_id"])

    pages_indexed = index_document(
        document["_id"],
        document["filename"],
        document["pages"]
    )

    total_pages += pages_indexed

    print("Indexed:", document["filename"])
    print("Pages:", pages_indexed)

print("Total documents:", len(documents))
print("Total pages indexed:", total_pages)
print("Indexing completed successfully!")
