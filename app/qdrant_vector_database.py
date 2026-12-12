from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct
)

vector_database = QdrantClient(
    path="./qdrant_db"
)

def create_collection(collection_name_container):

    if not vector_database.collection_exists(collection_name_container):

        vector_database.create_collection(
            collection_name=collection_name_container,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )

def store_embeddings(chunks, embeddings):

    collection_name = "document_collection"

    create_collection(collection_name)

    points = []

    for i, (chunk, embedding) in enumerate(
        zip(chunks, embeddings)
    ):

        points.append(
            PointStruct(
                id=i,
                vector=embedding,
                payload={
                    "text": chunk
                }
            )
        )

    vector_database.upsert(
        collection_name=collection_name,
        points=points
    )

    return "Embeddings stored successfully!"