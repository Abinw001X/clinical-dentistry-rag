"""Managed OpenAI Vector Store retrieval."""

import time
import json
from typing import List, Dict, Any
from openai import OpenAI
from config import Config


class ManagedRetriever:
    """Managed retrieval using OpenAI's Vector Store and File Search."""
    
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.vector_store_id = None
        self.file_ids = []
    
    def ingest_documents(self, pdf_paths: List[str]) -> Dict[str, Any]:
        """
        Ingest PDF documents using OpenAI's managed vector store.
        
        Args:
            pdf_paths: List of paths to PDF files
            
        Returns:
            Dictionary with ingestion statistics
        """
        print(f"Uploading {len(pdf_paths)} files to OpenAI...")
        
        # Upload files
        self.file_ids = []
        for pdf_path in pdf_paths:
            with open(pdf_path, "rb") as f:
                file_obj = self.client.files.create(
                    file=f,
                    purpose="assistants"
                )
                self.file_ids.append(file_obj.id)
                print(f"Uploaded {pdf_path} -> {file_obj.id}")
        
        # Create vector store with static chunking configuration
        print("Creating vector store with static chunking...")
        vector_store = self.client.vector_stores.create(
            name="dental_knowledge_base",
            file_ids=self.file_ids,
            chunking_strategy={
                "type": "static",
                "static": {
                    "max_chunk_size_tokens": Config.MANAGED_CHUNK_SIZE,
                    "chunk_overlap_tokens": Config.MANAGED_CHUNK_OVERLAP
                }
            }
        )
        
        self.vector_store_id = vector_store.id
        print(f"Vector store created: {self.vector_store_id}")
        
        # Poll for completion
        print("Waiting for ingestion to complete...")
        while True:
            vector_store = self.client.vector_stores.retrieve(self.vector_store_id)
            
            if vector_store.status == "completed":
                print("✓ Ingestion completed!")
                break
            elif vector_store.status == "failed":
                raise RuntimeError("Vector store ingestion failed")
            
            print(f"  Status: {vector_store.status} (file counts: {vector_store.file_counts})")
            time.sleep(2)
        
        # Save vector store ID for reuse
        with open(".vector_store_id", "w") as f:
            f.write(self.vector_store_id)
        
        return {
            "vector_store_id": self.vector_store_id,
            "file_ids": self.file_ids,
            "file_counts": vector_store.file_counts.__dict__,
            "status": vector_store.status
        }
    
    def load_vector_store(self, vector_store_id: str = None):
        """Load an existing vector store."""
        if vector_store_id:
            self.vector_store_id = vector_store_id
        elif not self.vector_store_id:
            # Try to load from file
            try:
                with open(".vector_store_id", "r") as f:
                    self.vector_store_id = f.read().strip()
            except FileNotFoundError:
                raise ValueError("No vector store ID found. Run ingestion first or provide vector_store_id.")
        
        # Verify it exists
        vector_store = self.client.vector_stores.retrieve(self.vector_store_id)
        print(f"Loaded vector store: {self.vector_store_id} (status: {vector_store.status})")
        return vector_store
    
    def retrieve_and_generate(self, query: str) -> Dict[str, Any]:
        """
        Retrieve relevant chunks and generate answer using OpenAI Responses API.
        
        Args:
            query: User query
            
        Returns:
            Dictionary with answer, citations, and metadata
        """
        if not self.vector_store_id:
            self.load_vector_store()
        
        # Create response with file_search tool
        response = self.client.responses.create(
            model=Config.GENERATION_MODEL,
            messages=[
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": query}
            ],
            temperature=Config.GENERATION_TEMPERATURE,
            tools=[{
                "type": "file_search",
                "file_search": {
                    "max_num_results": Config.MANAGED_MAX_RESULTS,
                    "ranking_options": {
                        "ranker": "auto",
                        "score_threshold": Config.MANAGED_SCORE_THRESHOLD
                    }
                }
            }],
            tool_choice="required",
            tool_resources={
                "file_search": {
                    "vector_store_ids": [self.vector_store_id]
                }
            },
            metadata={"query": query}
        )
        
        # Extract answer
        answer_text = response.choices[0].message.content if response.choices else "No response generated."
        
        # Extract tool calls and search results
        tool_calls = response.choices[0].message.tool_calls if response.choices else []
        search_results = []
        
        for tool_call in tool_calls:
            if tool_call.type == "file_search":
                # The search results are in the file_search field
                if hasattr(tool_call, 'file_search') and hasattr(tool_call.file_search, 'results'):
                    for result in tool_call.file_search.results:
                        search_results.append({
                            "file_id": result.file_id if hasattr(result, 'file_id') else None,
                            "file_name": result.file_name if hasattr(result, 'file_name') else None,
                            "score": result.score if hasattr(result, 'score') else None,
                            "content": result.content if hasattr(result, 'content') else None
                        })
        
        # Extract citations from annotations
        citations = []
        if response.choices and hasattr(response.choices[0].message, 'annotations'):
            for annotation in response.choices[0].message.annotations:
                if annotation.type == "file_citation":
                    citations.append({
                        "text": annotation.text,
                        "file_id": annotation.file_citation.file_id,
                        "quote": getattr(annotation.file_citation, 'quote', None)
                    })
        
        return {
            "answer": answer_text,
            "citations": citations,
            "retrieved_chunks": search_results,
            "confidence_flag": len(citations) > 0,
            "token_usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        }
    
    def get_stats(self) -> Dict[str, Any]:
        """Get vector store statistics."""
        if not self.vector_store_id:
            self.load_vector_store()
        
        vector_store = self.client.vector_stores.retrieve(self.vector_store_id)
        return {
            "vector_store_id": self.vector_store_id,
            "status": vector_store.status,
            "file_counts": vector_store.file_counts.__dict__,
            "created_at": vector_store.created_at
        }
