"""Response generation using Gemini API (FREE alternative to OpenAI)."""

from typing import List, Dict, Any
import google.generativeai as genai
from config_gemini import Config


class GeminiGenerator:
    """Generate answers using Google Gemini API (FREE)."""
    
    def __init__(self):
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(
            model_name=Config.GENERATION_MODEL,
            generation_config={
                "temperature": Config.GENERATION_TEMPERATURE,
                "max_output_tokens": 1500,
            }
        )
    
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
        full_prompt = f"""{Config.SYSTEM_PROMPT}

Retrieved Context from Dental Knowledge Base:

{context}

---

User Question: {query}

Please answer the question using ONLY the information provided in the retrieved context above."""
        
        # Call Gemini API
        response = self.model.generate_content(full_prompt)
        
        answer = response.text
        
        # Extract citations from answer
        citations = self._extract_citations(answer, retrieved_chunks)
        
        # Determine confidence
        confidence_flag = len(retrieved_chunks) > 0 and len(citations) > 0
        
        # Gemini doesn't provide token counts in the same way, estimate
        prompt_tokens = len(full_prompt.split()) * 1.3  # Rough estimate
        completion_tokens = len(answer.split()) * 1.3
        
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
                "prompt_tokens": int(prompt_tokens),
                "completion_tokens": int(completion_tokens),
                "total_tokens": int(prompt_tokens + completion_tokens)
            }
        }
    
    def _extract_citations(self, answer: str, chunks: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Extract citation references from the answer."""
        citations = []
        
        # Look for patterns like [Section X, Table Y], [Page N], etc.
        import re
        
        # Pattern: [Section ..., ...]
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
