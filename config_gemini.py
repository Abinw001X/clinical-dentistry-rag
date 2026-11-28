"""Configuration for Gemini API (FREE alternative to OpenAI)."""

import os
from typing import Literal
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Central configuration supporting both OpenAI and Gemini."""
    
    # API Provider Selection
    API_PROVIDER = os.getenv("API_PROVIDER", "gemini").lower()  # gemini | openai
    
    # API Keys
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # Validate API key based on provider
    if API_PROVIDER == "gemini":
        if not GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY must be set in .env file\n"
                "Get free key at: https://aistudio.google.com/app/apikey"
            )
    elif API_PROVIDER == "openai":
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY must be set in .env file")
    else:
        raise ValueError(f"API_PROVIDER must be 'gemini' or 'openai', got '{API_PROVIDER}'")
    
    # RAG Mode
    RAG_MODE: Literal["custom"] = "custom"  # Gemini only supports custom mode
    
    # Model Settings (Gemini)
    if API_PROVIDER == "gemini":
        EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "models/text-embedding-004")
        GENERATION_MODEL = os.getenv("GENERATION_MODEL", "models/gemini-1.5-flash")
        EMBEDDING_DIMENSIONS = 768  # Gemini embeddings are 768-dimensional
    else:
        EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
        GENERATION_MODEL = os.getenv("GENERATION_MODEL", "gpt-4o")
        EMBEDDING_DIMENSIONS = int(os.getenv("EMBEDDING_DIMENSIONS", "1024"))
    
    GENERATION_TEMPERATURE = float(os.getenv("GENERATION_TEMPERATURE", "0.1"))
    
    # Chunking
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))
    
    # Retrieval
    TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", "6"))
    SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", "0.65"))
    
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
        if cls.API_PROVIDER not in ["gemini", "openai"]:
            raise ValueError(f"API_PROVIDER must be 'gemini' or 'openai', got '{cls.API_PROVIDER}'")
        
        return True
    
    @classmethod
    def get_info(cls):
        """Get configuration info."""
        return {
            "api_provider": cls.API_PROVIDER,
            "embedding_model": cls.EMBEDDING_MODEL,
            "generation_model": cls.GENERATION_MODEL,
            "embedding_dimensions": cls.EMBEDDING_DIMENSIONS,
            "chunk_size": cls.CHUNK_SIZE,
            "top_k": cls.TOP_K_RESULTS,
            "rag_mode": cls.RAG_MODE
        }
