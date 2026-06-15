from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from app.core.config import settings
from typing import List, Dict, Any


class QdrantDB:
    client: QdrantClient = None

    def connect(self):
        self.client = QdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY
        )
        print(f"Connected to Qdrant: {settings.QDRANT_URL}")

    async def create_collection(self, collection_name: str, vector_size: int = 768):
        if not self.client.collection_exists(collection_name):
            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
            )
            print(f"Created Qdrant collection: {collection_name}")

    async def insert_vectors(self, collection_name: str, points: List[PointStruct]):
        self.client.upsert(
            collection_name=collection_name,
            points=points
        )

    async def search_similar(self, collection_name: str, query_vector: List[float], limit: int = 10):
        results = self.client.search(
            collection_name=collection_name,
            query_vector=query_vector,
            limit=limit
        )
        return results


qdrant = QdrantDB()
