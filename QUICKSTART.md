# Quick Start Guide

Get up and running with the Clinical Dental RAG system in 5 minutes.

## 1. Install Dependencies

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

## 2. Configure

```bash
# Copy example config
cp .env.example .env

# Edit .env and add your OpenAI API key
nano .env  # or use your preferred editor
```

Add this line to `.env`:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

## 3. Add Your PDF

Place `dental_rag_knowledge_article.pdf` in this directory.

## 4. Ingest

```bash
# Default (custom mode)
python ingest.py dental_rag_knowledge_article.pdf
```

Expected output:
```
Custom Mode: Parsing PDFs with table-aware extraction
Parsing: dental_rag_knowledge_article.pdf
  Extracted 45 initial chunks

Applying structure-aware chunking...
Final chunks after splitting: 48
  - Table chunks (kept intact): 4
  - Prose chunks (split with overlap): 44

Ingesting into ChromaDB Vector Database
✓ Ingestion Complete!
```

## 5. Query

```bash
# Ask a question
python ask.py "What is the global economic impact of dental diseases?"
```

## 6. Evaluate (Optional)

```bash
# Run all 10 benchmark queries
python eval_rag.py
```

---

## Alternative: Managed Mode

Want zero infrastructure? Use OpenAI's managed vector store:

```bash
# Set mode in .env
echo "RAG_MODE=managed" >> .env

# Ingest
python ingest.py dental_rag_knowledge_article.pdf

# Query
python ask.py "What is the WHO sugar recommendation?"
```

---

## Troubleshooting

**Issue:** `OPENAI_API_KEY not found`
- Solution: Ensure `.env` file exists with `OPENAI_API_KEY=sk-...`

**Issue:** `ModuleNotFoundError: No module named 'openai'`
- Solution: Activate venv and run `pip install -r requirements.txt`

**Issue:** `No relevant chunks found`
- Solution: Check ingestion completed successfully, or lower `SIMILARITY_THRESHOLD` in `.env`

---

## Next Steps

- Read [README.md](README.md) for full documentation
- Explore API: `python api_server.py` → http://localhost:8000/docs
- Customize prompts in `config.py`
- Add more PDFs: `python ingest.py file1.pdf file2.pdf`
