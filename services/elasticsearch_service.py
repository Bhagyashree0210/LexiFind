
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

es = Elasticsearch("http://localhost:9200")

INDEX_NAME = "lexifind_pages"


def check_es_connection():
    return es.ping()


def create_index():

    if not es.indices.exists(index=INDEX_NAME):

        es.indices.create(
            index=INDEX_NAME,
            mappings={
                "properties": {
                    "document_id": {"type": "keyword"},
                    "filename": {"type": "text"},
                    "page_number": {"type": "integer"},
                    "text": {"type": "text"}
                }
            }
        )


def index_document(document_id, filename, pages):

    create_index()

    actions = []

    for page in pages:

        actions.append({
            "_index": INDEX_NAME,
            "_id": f"{document_id}_{page['page_number']}",
            "_source": {
                "document_id": document_id,
                "filename": filename,
                "page_number": page["page_number"],
                "text": page["text"]
            }
        })

    if actions:
        bulk(es, actions, refresh=True)

    return len(actions)


def search_documents(query):

    create_index()

    response = es.search(
        index=INDEX_NAME,
        query={
            "multi_match": {
                "query": query,
                "fields": ["filename", "text"],
                "fuzziness": "AUTO"
            }
        },
        highlight={
            "fields": {
                "text": {}
            },
            "pre_tags": ["<mark>"],
            "post_tags": ["</mark>"]
        },
        size=20
    )

    results = []

    for hit in response["hits"]["hits"]:

        source = hit["_source"]

        results.append({
            "document_id": source["document_id"],
            "filename": source["filename"],
            "page_number": source["page_number"],
            "score": hit["_score"],
            "highlights": hit.get(
                "highlight", {}
            ).get("text", [])
        })

    return {
        "query": query,
        "total_results": response["hits"]["total"]["value"],
        "search_time_ms": response["took"],
        "results": results
    }

