"""Custom embedding-based retrieval using ChromaDB."""

import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional
from openai import OpenAI
from config import Config
from pdf_parser import ParsedChunk
from tqdm import tqdm


class CustomRetriever:
    """Custom retrieval pipeline with OpenAI embeddings and ChromaDB."""
    
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        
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
    
    def ingest_documents(self, chunks: List[ParsedChunk], batch_size: int = 50) -> Dict[str, Any]:
        """
        Ingest document chunks into the vector database.
        
        Args:
            chunks: List of ParsedChunk objects
            batch_size: Number of chunks to process at once
            
        Returns:
            Dictionary with ingestion statistics
        """
        total_chunks = len(chunks)
        print(f"Ingesting {total_chunks} chunks into vector database...")
        
        # Process in batches
        for i in tqdm(range(0, total_chunks, batch_size), desc="Embedding & indexing"):
            batch = chunks[i:i + batch_size]
            
            # Generate embeddings
            texts = [chunk.content for chunk in batch]
            embeddings = self._generate_embeddings(texts)
            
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
            "embedding_model": Config.EMBEDDING_MODEL,
            "dimensions": Config.EMBEDDING_DIMENSIONS
        }
    
    def retrieve(
        self,
        query: str,
        top_k: int = None,
        filters: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant chunks for a query.
        
        Args:
            query: User query
            top_k: Number of results to return
            filters: Optional metadata filters
            
        Returns:
            List of retrieved chunks with metadata and scores
        """
        top_k = top_k or Config.TOP_K_RESULTS
        
        # Generate query embedding
        query_embedding = self._generate_embeddings([query])[0]
        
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
                # Calculate similarity from distance (cosine distance)
                distance = results['distances'][0][idx]
                similarity = 1 - distance  # Convert distance to similarity
                
                # Apply threshold
                if similarity >= Config.SIMILARITY_THRESHOLD:
                    retrieved_chunks.append({
                        "id": results['ids'][0][idx],
                        "content": results['documents'][0][idx],
                        "metadata": results['metadatas'][0][idx],
                        "similarity_score": similarity
                    })
        
        return retrieved_chunks
    
    def _generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings using OpenAI API."""
        # Handle dimensions parameter
        kwargs = {"model": Config.EMBEDDING_MODEL, "input": texts}
        
        if Config.EMBEDDING_MODEL in ["text-embedding-3-large", "text-embedding-3-small"]:
            kwargs["dimensions"] = Config.EMBEDDING_DIMENSIONS
        
        response = self.client.embeddings.create(**kwargs)
        return [item.embedding for item in response.data]
    
    def clear_collection(self):
        """Clear all documents from the collection."""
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
            "embedding_model": Config.EMBEDDING_MODEL,
            "dimensions": Config.EMBEDDING_DIMENSIONS
        }
