"""Structure-aware text chunking for RAG."""

import tiktoken
from typing import List
from pdf_parser import ParsedChunk
from config import Config


class StructureAwareChunker:
    """Chunk text with overlap while respecting structure."""
    
    def __init__(
        self,
        chunk_size: int = None,
        chunk_overlap: int = None,
        encoding_name: str = "cl100k_base"
    ):
        self.chunk_size = chunk_size or Config.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or Config.CHUNK_OVERLAP
        self.encoding = tiktoken.get_encoding(encoding_name)
    
    def chunk_documents(self, parsed_chunks: List[ParsedChunk]) -> List[ParsedChunk]:
        """
        Chunk parsed documents with overlap.
        
        Tables are kept intact. Prose is split with overlap.
        
        Args:
            parsed_chunks: List of ParsedChunk objects from parser
            
        Returns:
            List of chunked ParsedChunk objects
        """
        final_chunks = []
        
        for parsed_chunk in parsed_chunks:
            # Tables: keep intact as single chunks
            if parsed_chunk.metadata.get("content_type") == "table":
                final_chunks.append(parsed_chunk)
                continue
            
            # Prose: split with overlap
            text = parsed_chunk.content
            tokens = self.encoding.encode(text)
            
            # If already within size, keep as-is
            if len(tokens) <= self.chunk_size:
                final_chunks.append(parsed_chunk)
                continue
            
            # Split with overlap
            start_idx = 0
            chunk_num = 0
            
            while start_idx < len(tokens):
                end_idx = start_idx + self.chunk_size
                chunk_tokens = tokens[start_idx:end_idx]
                chunk_text = self.encoding.decode(chunk_tokens)
                
                # Create new chunk with updated metadata
                new_metadata = parsed_chunk.metadata.copy()
                new_metadata["chunk_num"] = chunk_num
                new_metadata["total_chunks"] = (len(tokens) + self.chunk_size - 1) // (self.chunk_size - self.chunk_overlap)
                
                final_chunks.append(ParsedChunk(
                    content=chunk_text,
                    metadata=new_metadata
                ))
                
                chunk_num += 1
                
                # Move to next chunk with overlap
                if end_idx >= len(tokens):
                    break
                start_idx = end_idx - self.chunk_overlap
        
        return final_chunks
    
    def count_tokens(self, text: str) -> int:
        """Count tokens in text."""
        return len(self.encoding.encode(text))
