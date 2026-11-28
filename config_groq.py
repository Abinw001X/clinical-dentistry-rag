"""Configuration for Groq API (FREE alternative - faster than Gemini!)."""

import os
from typing import Literal
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Central configuration for Groq API."""
    
    # API Provider
    API_PROVIDER = "groq"
    
    # Groq API Key
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY must be set in .env file\n"
            "Get free key at: https://console.groq.com/keys"
        )
    
    # RAG Mode
    RAG_MODE: Literal["custom"] = "custom"
    
    # Model Settings (Groq)
    # Groq doesn't have embeddings, so we'll use sentence-transformers locally
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"  # Local model, free
    EMBEDDING_DIMENSIONS = 384
    GENERATION_MODEL = "openai/gpt-oss-120b"  # Groq's best text model
    GENERATION_TEMPERATURE = 0.1
    
    # Chunking
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))
    
    # Retrieval
    TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", "6"))
    SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.0"))
    
    # Vector Database
    VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH", "./vector_db")
    VECTOR_DB_COLLECTION = os.getenv("VECTOR_DB_COLLECTION", "dental_knowledge")
    
    # API Server
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", "8000"))
    
    # System Prompt
    SYSTEM_PROMPT = """You are a Clinical Dental Knowledge Assistant operating inside a Retrieval-Augmented Generation (RAG) system.

CORE GROUNDING RULES:
1. Answer ONLY using facts, thresholds, statistics, and recommendations explicitly present in the retrieved dental source documents.
2. NEVER invent clinical dosages, treatment prices, survival percentages, drug names, or guidelines that do not appear in the retrieved passages.
3. If the retrieved context does not contain enough information to answer the user's question (or a specific sub-part of it), state clearly: "The indexed dental knowledge base does not contain information on [missing topic]." Do not guess or fill gaps from general training memory.
4. Preserve clinical precision:
   - Quote exact numerical thresholds (e.g., CAL in mm, RBL %, HbA1c cutoffs, fluoride concentrations, recall intervals, waiting weeks).
   - Respect negative clinical recommendations explicitly (e.g., distinguish between recommended therapies and agents explicitly NOT recommended).
   - When evaluating a patient scenario against a staging/grading table, show the criterion-by-criterion match before stating the final stage or grade.
5. Cite every factual claim using the source section or document citation returned by retrieval (e.g., [Section 2, Table 2]).
6. End clinical patient-scenario answers with a brief, non-intrusive reminder that this information supports clinical reference and does not replace an individualized examination by a licensed dentist.

RESPONSE FORMAT:
- Lead with a direct, structured answer.
- Use concise bullet points or tables when comparing clinical stages, grades, or treatment agents.
- Keep language clear, objective, and clinically accurate."""

    @classmethod
    def validate(cls):
        """Validate configuration."""
        return True
