# System Architecture

This document describes the internal architecture of the Clinical Dental RAG system.

## High-Level Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interfaces                           │
├──────────────┬──────────────┬──────────────┬────────────────────┤
│  CLI (ask.py)│ CLI (ingest) │ FastAPI      │ Eval (eval_rag.py) │
└──────────────┴──────────────┴──────────────┴────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Configuration Layer                          │
│                        (config.py)                               │
│  - Environment variables (.env)                                  │
│  - System prompt                                                 │
│  - Model settings                                                │
└─────────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
         ┌──────────────────┐  ┌──────────────────┐
         │  Custom Mode     │  │  Managed Mode    │
         │  Pipeline        │  │  Pipeline        │
         └──────────────────┘  └──────────────────┘
                    │                   │
                    └─────────┬─────────┘
                              ▼
              ┌───────────────────────────┐
              │   OpenAI API (GPT-4o)     │
              └───────────────────────────┘
```

---

## Component Details

### 1. Configuration (`config.py`)

Central configuration management using environment variables.

**Key Responsibilities:**
- Load `.env` file
- Validate configuration
- Provide system prompt
- Define model parameters

**Key Classes:**
- `Config`: Static configuration class

---

### 2. PDF Parsing (`pdf_parser.py`)

Table-aware PDF extraction that preserves clinical tables.

**Key Responsibilities:**
- Extract text and tables from PDFs
- Convert tables to Markdown format
- Split text by sections
- Attach metadata (page, section, content type)

**Key Classes:**
- `TableAwarePDFParser`: Main parser
- `ParsedChunk`: Data container for parsed content

**Flow:**
```
PDF Input
  → pdfplumber extracts text & tables
  → Tables → Markdown format → Single chunk each
  → Text → Split by sections → Multiple chunks
  → Attach metadata (page, section, type, topic)
  → Return List[ParsedChunk]
```

---

### 3. Chunking (`chunker.py`)

Structure-aware chunking with overlap for prose text.

**Key Responsibilities:**
- Keep tables intact (single chunk)
- Split prose with token-based overlap
- Count tokens using tiktoken
- Preserve metadata

**Key Classes:**
- `StructureAwareChunker`: Main chunker

**Flow:**
```
ParsedChunk[]
  → If content_type = "table" → Keep intact
  → If content_type = "prose" → Split with overlap
  → Return final chunk list
```

**Parameters:**
- `chunk_size`: 600-800 tokens (default 800)
- `chunk_overlap`: 120-200 tokens (default 150)

---

### 4. Custom Retrieval (`retriever_custom.py`)

Embedding-based retrieval using OpenAI embeddings + ChromaDB.

**Key Responsibilities:**
- Generate embeddings with OpenAI API
- Store vectors in ChromaDB
- Retrieve top-K similar chunks
- Apply similarity threshold
- Support metadata filtering

**Key Classes:**
- `CustomRetriever`: Main retrieval engine

**Flow:**
```
Ingestion:
  Chunks → OpenAI Embeddings API → Vectors → ChromaDB

Retrieval:
  Query → OpenAI Embeddings API → Query Vector
    → ChromaDB cosine similarity search
    → Apply threshold
    → Return top-K chunks
```

**Key Technologies:**
- **Embeddings:** `text-embedding-3-large` (1024 or 3072 dimensions)
- **Vector DB:** ChromaDB (persistent, local)
- **Similarity:** Cosine similarity

---

### 5. Managed Retrieval (`retriever_managed.py`)

OpenAI-managed vector store with file search.

**Key Responsibilities:**
- Upload PDFs to OpenAI Files API
- Create vector store with chunking config
- Query using Responses API + file_search tool
- Extract citations from annotations

**Key Classes:**
- `ManagedRetriever`: Main retrieval engine

**Flow:**
```
Ingestion:
  PDFs → OpenAI Files API
    → Vector Store creation (static chunking)
    → Poll until "completed"

Retrieval:
  Query → OpenAI Responses API
    → file_search tool (vector_store_ids)
    → Retrieve + generate answer
    → Extract citations from annotations
```

**Key Technologies:**
- **API:** OpenAI Files API, Vector Stores API, Responses API
- **Tool:** `file_search` with auto ranker
- **Chunking:** Static (800 tokens, 200 overlap)

---

### 6. Response Generation (`generator.py`)

Answer generation from retrieved context (custom mode only).

**Key Responsibilities:**
- Build context prompt from retrieved chunks
- Call OpenAI Chat API
- Extract citations
- Calculate confidence flag

**Key Classes:**
- `ResponseGenerator`: Main generator

**Flow:**
```
Retrieved Chunks + Query
  → Build context block:
      [Chunk 1 | Section | Page | Type]
      Content...
      
      [Chunk 2 | Section | Page | Type]
      Content...
  → Inject into prompt with system instructions
  → OpenAI Chat API (GPT-4o, temp=0.1)
  → Extract citations from answer
  → Return structured response
```

---

### 7. CLI Scripts

#### `ingest.py`
Ingest PDFs into the system.

**Flow:**
```
Custom Mode:
  PDFs → TableAwarePDFParser
    → StructureAwareChunker
    → CustomRetriever.ingest()
    → ChromaDB

Managed Mode:
  PDFs → ManagedRetriever.ingest()
    → OpenAI Files + Vector Store
```

#### `ask.py`
Query the system.

**Flow:**
```
Custom Mode:
  Query → CustomRetriever.retrieve()
    → ResponseGenerator.generate_answer()
    → Pretty print result

Managed Mode:
  Query → ManagedRetriever.retrieve_and_generate()
    → Pretty print result
```

#### `eval_rag.py`
Run automated evaluation.

**Flow:**
```
For each test case:
  Run query → Check expected facts
  → Check citations
  → Check refusal behavior
  → Mark pass/fail
  
Aggregate results → Print summary → Save JSON
```

---

### 8. API Server (`api_server.py`)

FastAPI REST API for programmatic access.

**Endpoints:**
- `GET /`: Health check
- `POST /query`: Query the RAG system
- `POST /ingest`: Upload and ingest PDFs
- `GET /stats`: Vector store statistics
- `GET /docs`: Interactive API documentation

**Technologies:**
- FastAPI
- Pydantic for validation
- Uvicorn ASGI server

---

## Data Flow: Custom Mode End-to-End

### Ingestion
```
dental_rag_knowledge_article.pdf
  ↓
TableAwarePDFParser
  ├─ Tables → Markdown → Single chunks
  └─ Text → Sections → Multiple chunks
  ↓
StructureAwareChunker
  ├─ Tables: Keep intact
  └─ Prose: Split 800 tokens, overlap 150
  ↓ (48 chunks total: 4 tables + 44 prose)
OpenAI Embeddings API
  ├─ Model: text-embedding-3-large
  └─ Dimensions: 1024
  ↓ (48 × 1024-dimensional vectors)
ChromaDB (./vector_db/)
  ├─ Persistent storage
  ├─ Cosine similarity index
  └─ Metadata: {section, page, type, topic}
```

### Retrieval & Generation
```
User Query: "What is the WHO sugar recommendation?"
  ↓
OpenAI Embeddings API
  ↓ (1024-dimensional query vector)
ChromaDB Vector Search
  ├─ Cosine similarity
  ├─ Top-K = 6
  └─ Threshold = 0.65
  ↓ (6 relevant chunks retrieved)
ResponseGenerator
  ├─ Build context block with chunk headers
  ├─ Inject system prompt (grounding rules)
  └─ Call OpenAI Chat API (GPT-4o, temp=0.1)
  ↓
Answer + Citations
  ├─ "The WHO recommends less than 10%..."
  ├─ Citations: [Section 1, WHO 2015]
  └─ Confidence: High
```

---

## Data Flow: Managed Mode End-to-End

### Ingestion
```
dental_rag_knowledge_article.pdf
  ↓
OpenAI Files API
  ├─ Purpose: "assistants"
  └─ File ID: file-xyz123
  ↓
OpenAI Vector Stores API
  ├─ Static chunking: 800 tokens, 200 overlap
  ├─ Automatic embedding
  └─ Store ID: vs-abc456
  ↓
Poll status until "completed"
```

### Retrieval & Generation
```
User Query: "What is the WHO sugar recommendation?"
  ↓
OpenAI Responses API
  ├─ Model: gpt-4o
  ├─ Tools: [file_search]
  ├─ Vector Store IDs: [vs-abc456]
  └─ Ranking: auto, threshold 0.65
  ↓
Built-in file_search tool
  ├─ Retrieve top-6 chunks
  └─ Inject into context
  ↓
Answer + File Citations
  ├─ "The WHO recommends less than 10%..."
  ├─ Annotations: file citations with quotes
  └─ Search results included
```

---

## Key Design Decisions

### 1. Table Preservation
Clinical tables (Staging, Grading, Treatment) are kept intact to prevent losing row-column relationships critical for multi-hop reasoning.

### 2. Low Temperature (0.1)
Minimizes hallucination and ensures strict adherence to retrieved facts.

### 3. Explicit Citations
Every factual claim includes source reference (section, table, page) to enable verification.

### 4. Dual Mode Architecture
- **Custom Mode:** Maximum control, local storage, transparent pipeline
- **Managed Mode:** Zero infrastructure, automatic updates, OpenAI-managed

### 5. Hallucination Resistance
- Score thresholds filter irrelevant passages
- System prompt enforces grounding rules
- Explicit refusal when information is missing

### 6. Rich Metadata
Every chunk carries:
- `source_file`: Origin PDF
- `section_title`: Clinical section
- `page_number`: Page reference
- `content_type`: "table" or "prose"
- `topic_tag`: "periodontitis", "caries", etc.

Enables advanced filtering and citation generation.

---

## Performance Characteristics

### Custom Mode
- **Ingestion:** ~30-60 seconds for 10-page PDF
- **Query:** ~2-4 seconds (embedding + retrieval + generation)
- **Cost:** ~$0.001-0.003 per query (embedding + generation)
- **Storage:** ~10-50 MB local ChromaDB

### Managed Mode
- **Ingestion:** ~60-120 seconds (upload + indexing)
- **Query:** ~3-5 seconds (file_search + generation)
- **Cost:** ~$0.002-0.005 per query (file_search + generation)
- **Storage:** OpenAI-managed (included in API costs)

---

## Scalability

### Horizontal Scaling (Custom Mode)
- ChromaDB supports distributed deployment
- API server can run multiple instances behind load balancer
- OpenAI API rate limits: 10,000 RPM for GPT-4o

### Vertical Scaling
- Increase `TOP_K_RESULTS` for more context
- Increase `EMBEDDING_DIMENSIONS` to 3072 for higher fidelity
- Use `gpt-4.1` for extended context window (128K tokens)

---

## Security & Privacy

### API Keys
- Never commit `.env` to version control
- Load from environment variables
- Rotate keys regularly

### Data Privacy
- **Custom Mode:** All data stored locally
- **Managed Mode:** PDFs uploaded to OpenAI (subject to OpenAI's data policy)

### Input Validation
- PDF type checking
- Query length limits
- Metadata sanitization

---

## Testing Strategy

### Unit Tests (`tests/`)
- Configuration loading
- PDF parsing logic
- Chunking behavior
- Table preservation

### Integration Tests
- End-to-end ingestion
- Query → Retrieval → Generation
- API endpoint coverage

### Evaluation Suite (`eval_rag.py`)
- 10 benchmark queries
- Factual accuracy
- Citation presence
- Hallucination refusal

---

## Future Enhancements

1. **Hybrid Search:** Combine dense (embeddings) + sparse (BM25) retrieval
2. **Reranking:** Add cross-encoder reranker after initial retrieval
3. **Query Expansion:** Rephrase queries for better recall
4. **Multi-Document Synthesis:** Combine facts across multiple PDFs
5. **User Feedback Loop:** Collect thumbs up/down to improve retrieval
6. **Caching:** Cache embeddings and common queries
7. **Streaming Responses:** Stream answer generation for better UX
8. **Multi-Modal:** Support images (X-rays, diagrams) via GPT-4 Vision

---

## Dependencies

**Core:**
- `openai` (1.54.0+): OpenAI API client
- `chromadb` (0.5.0+): Vector database
- `pdfplumber` (0.11.0+): PDF parsing
- `tiktoken` (0.5.2+): Token counting

**API:**
- `fastapi` (0.109.0+): REST API framework
- `uvicorn` (0.27.0+): ASGI server

**Utilities:**
- `python-dotenv` (1.0.0+): Environment variable loading
- `tqdm` (4.66.0+): Progress bars

**Testing:**
- `pytest` (8.0.0+): Test framework
- `httpx` (0.26.0+): Async HTTP client for API tests

---

## Maintenance

### Updating System Prompt
Edit `Config.SYSTEM_PROMPT` in `config.py` and restart.

### Updating Embedding Model
1. Change `EMBEDDING_MODEL` in `.env`
2. Clear vector database: `python ingest.py --clear`
3. Re-ingest documents

### Upgrading OpenAI SDK
```bash
pip install --upgrade openai
```

Check for breaking changes in [OpenAI Python SDK Changelog](https://github.com/openai/openai-python/releases).

---

## Support & Troubleshooting

See [README.md](README.md) troubleshooting section for common issues.

For architecture questions, review this document and the inline code comments.
