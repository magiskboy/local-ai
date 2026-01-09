from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from qdrant_client.http.exceptions import ApiException
from langchain_qdrant import QdrantVectorStore

from app import settings
from app.core.base import llms


client = QdrantClient(
    url='http://qdrant:6333',
    api_key='localai',
)

try:
    client.create_collection(
        collection_name="localai",
        vectors_config=VectorParams(size=settings.EMBEDDING_SIZE, distance=Distance.COSINE),
    )
except ApiException:
    ...

vector_store = QdrantVectorStore(client, 'localai', llms.embedding)
retriever = vector_store.as_retriever()
