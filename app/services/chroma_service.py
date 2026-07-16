import os
import chromadb

class ChromaServiceHelper:
    def __init__(self):
        # By default, use a persistent client in the local directory, or connect to a host if provided
        host = os.getenv("CHROMA_HOST")
        port = os.getenv("CHROMA_PORT", "8000")
        self.collection_name = os.getenv("CHROMA_COLLECTION", "demo_collection")
        
        try:
            if host:
                self.client = chromadb.HttpClient(host=host, port=port)
            else:
                self.client = chromadb.PersistentClient(path="./chroma_db")
            self.collection = self._ensure_collection()
        except Exception as e:
            print(f"Warning: Could not connect to Chroma: {e}")
            self.client = None
            self.collection = None

    def _ensure_collection(self):
        if not self.client:
            return None
        return self.client.get_or_create_collection(name=self.collection_name)

    def insert_vector(self, point_id: str, vector: list, payload: dict):
        if not self.collection:
            return
        
        self.collection.add(
            ids=[str(point_id)],
            embeddings=[vector],
            metadatas=[payload]
        )

    def search_vector(self, vector: list, limit: int = 1):
        if not self.collection:
            return [{"payload": {"text": "Chroma not connected"}}]
            
        search_result = self.collection.query(
            query_embeddings=[vector],
            n_results=limit
        )
        
        if search_result and "metadatas" in search_result and len(search_result["metadatas"][0]) > 0:
            metadatas = search_result["metadatas"][0]
            return [{"payload": meta} for meta in metadatas]
        
        return []
