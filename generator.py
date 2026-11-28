"""Response generation for custom retrieval mode."""

from typing import List, Dict, Any
from openai import OpenAI
from config import Config


class ResponseGenerator:
    """Generate answers using OpenAI API with retrieved context."""
    
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
    
    def generate_answer(self, query: str, retrieved_chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate answer from query and retrieved chunks.
        
        Args:
            query: User query
            retrieved_chunks: List of retrieved chunk dictionaries
            
        Returns:
            Dictionary with answer, citations, and metadata
        """
        # Build context from retrieved chunks
        context_blocks = []
        
        for idx, chunk in enumerate(retrieved_chunks, start=1):
            metadata = chunk['metadata']
            section = metadata.get('section_title', 'Unknown Section')
            page = metadata.get('page_number', '?')
            content_type = metadata.get('content_type', 'text')
            
            header = f"[Chunk {idx} | {section} | Page {page} | Type: {content_type}]"
            context_blocks.append(f"{header}\n{chunk['content']}\n")
        
        context = "\n---\n".join(context_blocks)
        
        # Build prompt
        user_message = f"""Retrieved Context from Dental Knowledge Base:

{context}

---

User Question: {query}

Please answer the question using ONLY the information provided in the retrieved context above. Follow all grounding rules from your system prompt."""
        
        # Call OpenAI API
        response = self.client.chat.completions.create(
            model=Config.GENERATION_MODEL,
            messages=[
                {"role": "system", "content": Config.SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=Config.GENERATION_TEMPERATURE,
            max_tokens=1500
        )
        
        answer = response.choices[0].message.content
        
        # Extract citations from answer (look for section/page references)
        citations = self._extract_citations(answer, retrieved_chunks)
        
        # Determine confidence based on retrieved chunks and citations
        confidence_flag = len(retrieved_chunks) > 0 and len(citations) > 0
        
        return {
            "answer": answer,
            "citations": citations,
            "retrieved_chunks": [
                {
                    "content": chunk['content'][:200] + "...",
                    "metadata": chunk['metadata'],
                    "similarity_score": chunk['similarity_score']
                }
                for chunk in retrieved_chunks
            ],
            "confidence_flag": confidence_flag,
            "token_usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        }
    
    def _extract_citations(self, answer: str, chunks: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Extract citation references from the answer."""
        citations = []
        
        # Look for patterns like [Section X, Table Y], [Page N], etc.
        import re
        
        # Pattern 1: [Section ..., ...]
        section_pattern = r'\[([^\]]*(?:Section|Table|Page)[^\]]*)\]'
        matches = re.findall(section_pattern, answer, re.IGNORECASE)
        
        for match in matches:
            citations.append({
                "text": match,
                "type": "inline_reference"
            })
        
        # Also include source metadata from retrieved chunks
        for chunk in chunks:
            metadata = chunk['metadata']
            citations.append({
                "text": f"{metadata.get('section_title', 'Unknown')} (Page {metadata.get('page_number', '?')})",
                "type": "source_document",
                "source_file": metadata.get('source_file', '')
            })
        
        return citations
