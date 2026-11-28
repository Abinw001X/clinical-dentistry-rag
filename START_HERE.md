# 🏥 Clinical Dental RAG System

**Production-ready Retrieval-Augmented Generation (RAG) system for clinical dental knowledge**

Built following the OpenAI Dental RAG Project Blueprint • Powered by GPT-4o + ChromaDB

---

## ⚡ Quick Start (3 Minutes)

```bash
# 1. Setup
pip install -r requirements.txt
cp .env.example .env
# Edit .env: add your OPENAI_API_KEY=sk-...

# 2. Ingest
python ingest.py dental_rag_knowledge_article.pdf

# 3. Query
python ask.py "What is the global economic impact of dental diseases?"
```

**That's it!** You now have a working RAG system.

---

## 📚 Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **[GETTING_STARTED.txt](GETTING_STARTED.txt)** | Step-by-step setup instructions | 5 min |
| **[QUICKSTART.md](QUICKSTART.md)** | Minimal getting started guide | 5 min |
| **[README.md](README.md)** | Complete user guide | 20 min |
| **[ARCHITECTURE.md](ARCHITECTURE.md)** | System architecture & design | 15 min |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | Project overview & statistics | 10 min |
| **[SYSTEM_OVERVIEW.txt](SYSTEM_OVERVIEW.txt)** | Visual architecture diagrams | 5 min |

**Recommended path for new users:**
1. Read `GETTING_STARTED.txt`
2. Run `python test_config.py`
3. Follow quick start above
4. Explore `README.md` for advanced usage

---

## 🎯 What This System Does

### Input
Clinical dental PDF articles (e.g., `dental_rag_knowledge_article.pdf`)

### Output
Answers to dental questions with explicit citations:

**Query:**
> "What is the WHO sugar recommendation?"

**Answer:**
> The WHO recommends less than 10% of total daily energy intake from free sugars for dental caries prevention, with below 5% providing additional benefit. [Section 1, WHO 2015, Page 1]

### Key Features
- ✅ **Table-aware parsing** - Clinical tables kept intact
- ✅ **Explicit citations** - Every claim referenced
- ✅ **Hallucination resistance** - Refuses out-of-scope queries
- ✅ **Dual modes** - Custom (local) or Managed (OpenAI)
- ✅ **Multi-hop reasoning** - Combines multiple tables
- ✅ **REST API** - FastAPI with 5 endpoints

---

## 🛠️ System Architecture

```
                    ┌─────────────────┐
                    │  Your PDF       │
                    └────────┬────────┘
                             │
              ┌──────────────┴──────────────┐
              │                             │
              ▼                             ▼
      ┌───────────────┐           ┌────────────────┐
      │ CUSTOM MODE   │           │ MANAGED MODE   │
      │ (Local)       │           │ (OpenAI Cloud) │
      └───────────────┘           └────────────────┘
              │                             │
              ├─ Parse tables               │
              ├─ Chunk with overlap         │
              ├─ Embed (OpenAI)             │
              ├─ Store (ChromaDB)           │
              └─ Retrieve + Generate        │
                             │              │
                             └──────┬───────┘
                                    │
                           ┌────────▼─────────┐
                           │ Answer + Citations │
                           └──────────────────┘
```

---

## 📦 What You Get

### Core Pipeline (5 modules)
- `pdf_parser.py` - Table-aware PDF extraction
- `chunker.py` - Structure-aware chunking
- `retriever_custom.py` - Local vector search
- `retriever_managed.py` - OpenAI vector store
- `generator.py` - Response generation

### CLI Tools (5 scripts)
- `ingest.py` - Ingest PDFs
- `ask.py` - Query system
- `eval_rag.py` - Run 10 benchmark queries
- `test_config.py` - Verify setup
- `api_server.py` - Start REST API

### Testing
- Unit tests in `tests/`
- Automated evaluation suite
- Configuration validator

### Documentation
- 5+ comprehensive guides
- Inline code comments
- Architecture diagrams

**Total:** ~1,819 lines of production-ready Python code

---

## 🚀 Usage Examples

```bash
# Test configuration
python test_config.py

# Ingest document
python ingest.py dental_rag_knowledge_article.pdf

# Ask questions
python ask.py "What is the WHO sugar recommendation?"
python ask.py --verbose "What fluoride for a 2-year-old?"
python ask.py --json "Describe periodontitis staging" > out.json

# Run evaluation (10 benchmark queries)
python eval_rag.py

# Start API server
python api_server.py
# Visit: http://localhost:8000/docs

# Use managed mode (zero local infrastructure)
RAG_MODE=managed python ingest.py your.pdf
RAG_MODE=managed python ask.py "Your question"

# Make shortcuts
make install      # Install dependencies
make test-config  # Test configuration
make run-api      # Start API
make run-eval     # Run evaluation
```

---

## 📊 Technical Stack

| Component | Technology |
|-----------|------------|
| **Embeddings** | OpenAI `text-embedding-3-large` (1024D) |
| **Generation** | OpenAI `gpt-4o` (temperature=0.1) |
| **Vector DB** | ChromaDB (custom) or OpenAI Vector Store (managed) |
| **PDF Parsing** | pdfplumber (table-aware) |
| **API** | FastAPI + Uvicorn |
| **Testing** | pytest |
| **Language** | Python 3.8+ |

---

## ✅ Requirements Met

All requirements from the OpenAI Dental RAG Project Blueprint:

- ✅ Dual retrieval modes (managed | custom)
- ✅ Table-aware PDF parsing
- ✅ Structure-aware chunking
- ✅ OpenAI embeddings & generation
- ✅ Explicit clinical citations
- ✅ Hallucination resistance
- ✅ Multi-hop table reasoning
- ✅ CLI + REST API
- ✅ Automated evaluation
- ✅ System prompt with grounding rules
- ✅ Secure configuration (.env)

---

## 🎓 Evaluation

10 benchmark queries test:
- **Direct factual retrieval** (Q1-Q3)
- **Multi-hop table reasoning** (Q4-Q7)
- **Negative constraints** (Q8)
- **Hallucination traps** (Q9-Q10)

**Expected:** 8/10+ pass rate with explicit citations

Run: `python eval_rag.py`

---

## 🔐 Security

- ✅ API keys in `.env` (never committed)
- ✅ `.gitignore` configured
- ✅ Custom mode: All data local
- ✅ Managed mode: OpenAI cloud
- ✅ Input validation

---

## 📈 Performance

| Metric | Custom Mode | Managed Mode |
|--------|-------------|--------------|
| **Ingestion** | 30-60 sec | 60-120 sec |
| **Query** | 2-4 sec | 3-5 sec |
| **Cost/query** | $0.001-0.003 | $0.002-0.005 |
| **Storage** | 10-50 MB local | Cloud |

---

## 🎯 Next Steps

1. **Setup:** Read `GETTING_STARTED.txt`
2. **Configure:** Copy `.env.example` → `.env` and add API key
3. **Test:** Run `python test_config.py`
4. **Ingest:** Run `python ingest.py your.pdf`
5. **Query:** Run `python ask.py "Your question"`
6. **Learn:** Explore `README.md` and `ARCHITECTURE.md`

---

## 📞 Support

- **Setup issues:** See `GETTING_STARTED.txt` troubleshooting
- **Configuration:** See `README.md` configuration section
- **Architecture:** See `ARCHITECTURE.md`
- **Testing:** Run `python test_config.py`

---

## 📄 License

MIT License - See [LICENSE](LICENSE)

---

## 🏆 Credits

Built following the **OpenAI Dental RAG Project Blueprint**

**Technologies:**
- OpenAI API (GPT-4o, text-embedding-3-large)
- ChromaDB (vector database)
- pdfplumber (PDF parsing)
- FastAPI (REST API)

---

**Status:** ✅ Production-Ready  
**Version:** 1.0.0  
**Total Files:** 23 (15 Python, 8 docs/config)  
**Lines of Code:** ~1,819  

🎉 **Your RAG system is ready to use!**

Start with: `python test_config.py`
