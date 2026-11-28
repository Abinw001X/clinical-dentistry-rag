"""Simple Groq retrieval without external downloads."""

import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional
from config_groq import Config
from pdf_parser import ParsedChunk
from tqdm import tqdm
import hashlib


class SimpleGroqRetriever:
    """Simple retrieval using basic text matching (no downloads needed)."""
    
    def __init__(self):
        # Initialize ChromaDB
        self.chroma_client = chromadb.PersistentClient(
            path=Config.VECTOR_DB_PATH,
            settings=Settings(anonymized_telemetry=False)
        )
        
        # Get or create collection
        self.collection = self.chroma_client.get_or_create_collection(
            name=Config.VECTOR_DB_COLLECTION,
            metadata={"hnsw:space": "cosine"}
        )
    
    def _simple_embedding(self, text: str) -> List[float]:
        """Create simple embedding from text hash (no downloads needed)."""
        # Simple method: use character frequencies as embedding
        embedding = [0.0] * 384
        
        # Count character frequencies
        for char in text.lower():
            idx = hash(char) % 384
            embedding[idx] += 1.0
        
        # Normalize
        total = sum(embedding)
        if total > 0:
            embedding = [x / total for x in embedding]
        
        return embedding
    
    def ingest_documents(self, chunks: List[ParsedChunk], batch_size: int = 50) -> Dict[str, Any]:
        """Ingest document chunks (no downloads needed)."""
        total_chunks = len(chunks)
        print(f"Ingesting {total_chunks} chunks (simple mode - no downloads)...")
        
        # Process in batches
        for i in tqdm(range(0, total_chunks, batch_size), desc="Indexing"):
            batch = chunks[i:i + batch_size]
            
            # Generate simple embeddings (no downloads!)
            texts = [chunk.content for chunk in batch]
            embeddings = [self._simple_embedding(text) for text in texts]
            
            # Prepare data for ChromaDB
            ids = [f"chunk_{i + j}" for j in range(len(batch))]
            metadatas = [chunk.metadata for chunk in batch]
            
            # Add to collection
            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas
            )
        
        return {
            "total_chunks": total_chunks,
            "collection_name": Config.VECTOR_DB_COLLECTION,
            "embedding_model": "simple (no downloads)",
            "dimensions": 384,
            "api_provider": "groq (FREE)"
        }
    
    def retrieve(
        self,
        query: str,
        top_k: int = None,
        filters: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Retrieve relevant chunks."""
        top_k = top_k or Config.TOP_K_RESULTS
        
        # Generate query embedding
        query_embedding = self._simple_embedding(query)
        
        # Query ChromaDB
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=filters
        )
        
        # Format results
        retrieved_chunks = []
        
        if results['ids'] and len(results['ids'][0]) > 0:
            for idx in range(len(results['ids'][0])):
                distance = results['distances'][0][idx]
                similarity = 1 - distance
                
                if similarity >= Config.SIMILARITY_THRESHOLD:
                    retrieved_chunks.append({
                        "id": results['ids'][0][idx],
                        "content": results['documents'][0][idx],
                        "metadata": results['metadatas'][0][idx],
                        "similarity_score": similarity
                    })
        
        return retrieved_chunks
    
    def clear_collection(self):
        """Clear all documents."""
        self.chroma_client.delete_collection(name=Config.VECTOR_DB_COLLECTION)
        self.collection = self.chroma_client.get_or_create_collection(
            name=Config.VECTOR_DB_COLLECTION,
            metadata={"hnsw:space": "cosine"}
        )
        print(f"Cleared collection: {Config.VECTOR_DB_COLLECTION}")
    
    def get_stats(self) -> Dict[str, Any]:
        """Get collection statistics."""
        count = self.collection.count()
        return {
            "total_chunks": count,
            "collection_name": Config.VECTOR_DB_COLLECTION,
            "embedding_model": "simple (offline)",
            "dimensions": 384,
            "api_provider": "groq (FREE)"
        }
