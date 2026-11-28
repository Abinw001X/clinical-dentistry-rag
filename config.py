"""Configuration management for the Dental RAG system."""

import os
from typing import Literal
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Central configuration for the RAG system."""
    
    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY must be set in .env file")
    
    # RAG Mode
    RAG_MODE: Literal["managed", "custom"] = os.getenv("RAG_MODE", "custom")
    
    # Custom Mode Settings
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
    EMBEDDING_DIMENSIONS = int(os.getenv("EMBEDDING_DIMENSIONS", "1024"))
    GENERATION_MODEL = os.getenv("GENERATION_MODEL", "gpt-4o")
    GENERATION_TEMPERATURE = float(os.getenv("GENERATION_TEMPERATURE", "0.1"))
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))
    TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", "6"))
    SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.65"))
    
    # Managed Mode Settings
    MANAGED_CHUNK_SIZE = int(os.getenv("MANAGED_CHUNK_SIZE", "800"))
    MANAGED_CHUNK_OVERLAP = int(os.getenv("MANAGED_CHUNK_OVERLAP", "200"))
    MANAGED_MAX_RESULTS = int(os.getenv("MANAGED_MAX_RESULTS", "6"))
    MANAGED_SCORE_THRESHOLD = float(os.getenv("MANAGED_SCORE_THRESHOLD", "0.65"))
    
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
5. Cite every factual claim using the source section or document citation returned by retrieval (e.g., [Section 2, Table 2] or the API file citation annotation).
6. End clinical patient-scenario answers with a brief, non-intrusive reminder that this information supports clinical reference and does not replace an individualized examination by a licensed dentist.

RESPONSE FORMAT:
- Lead with a direct, structured answer.
- Use concise bullet points or tables when comparing clinical stages, grades, or treatment agents.
- Keep language clear, objective, and clinically accurate."""

    @classmethod
    def validate(cls):
        """Validate configuration."""
        if cls.RAG_MODE not in ["managed", "custom"]:
            raise ValueError(f"RAG_MODE must be 'managed' or 'custom', got '{cls.RAG_MODE}'")
        
        if cls.EMBEDDING_MODEL == "text-embedding-3-large" and cls.EMBEDDING_DIMENSIONS not in [1024, 3072]:
            raise ValueError("EMBEDDING_DIMENSIONS for text-embedding-3-large must be 1024 or 3072")
        
        return True
