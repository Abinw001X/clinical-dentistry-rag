# 🆓 FREE Gemini Quick Start (No Credit Card!)

Get your RAG system running in **5 minutes** with **100% FREE** Google Gemini API!

---

## ⚡ Quick Start (3 Steps)

### 1️⃣ Install

```bash
cd clinical-dentistry-rag
pip install google-generativeai chromadb pdfplumber python-dotenv tqdm
```

### 2️⃣ Configure

```bash
# Copy Gemini config
cp .env.gemini.example .env

# Get FREE Gemini API key (2 minutes):
# 1. Go to: https://aistudio.google.com/app/apikey
# 2. Sign in with Google account  
# 3. Click "Create API key"
# 4. Copy the key

# Edit .env
nano .env  # or: open -e .env

# Add your key:
GEMINI_API_KEY=AIzaSy-YOUR-KEY-HERE
API_PROVIDER=gemini
```

### 3️⃣ Use It!

```bash
# Test
python test_gemini.py

# Ingest
python ingest_gemini.py dental_rag_knowledge_article.pdf

# Query
python ask_gemini.py "What is the global economic impact of dental diseases?"
```

---

## 💎 Why Gemini?

| Feature | Gemini (FREE) | OpenAI (PAID) |
|---------|---------------|---------------|
| **Cost** | $0.00 | $1-5 per 1000 queries |
| **Credit card** | ❌ Not needed | ✅ Required |
| **Daily limit** | 1,500 requests | Unlimited* |
| **Quality** | Excellent | Excellent |
| **Setup time** | 2 minutes | 5-10 minutes |

**Perfect for learning, development, and small projects!**

---

## 📊 Gemini Free Tier

- ✅ **15 requests/minute**
- ✅ **1,500 requests/day**
- ✅ **1,000,000 tokens/day**
- ✅ **NO CREDIT CARD**
- ✅ **NO COST**

Enough for:
- 1,500 queries per day
- Thousands of PDFs
- Unlimited development

---

## 🚀 Usage Examples

```bash
# Test configuration
python test_gemini.py

# Ingest single PDF
python ingest_gemini.py dental_rag_knowledge_article.pdf

# Ingest multiple PDFs
python ingest_gemini.py doc1.pdf doc2.pdf doc3.pdf

# Simple query
python ask_gemini.py "What is the WHO sugar recommendation?"

# Verbose output
python ask_gemini.py --verbose "What fluoride for a 2-year-old?"

# JSON output
python ask_gemini.py --json "Describe periodontitis staging" > result.json

# Clear and re-ingest
python ingest_gemini.py --clear dental_rag_knowledge_article.pdf
```

---

## ⚙️ What's Different?

Gemini version uses:
- `config_gemini.py` - Gemini-specific config
- `retriever_gemini.py` - Gemini embeddings
- `generator_gemini.py` - Gemini generation
- `ingest_gemini.py` - Ingest CLI
- `ask_gemini.py` - Query CLI
- `test_gemini.py` - Configuration test

Everything else works the same!

---

## 🔄 Switching Between Gemini and OpenAI

Edit `.env`:

```env
# Use Gemini (FREE)
API_PROVIDER=gemini
GEMINI_API_KEY=AIza...

# Or use OpenAI (PAID)
API_PROVIDER=openai
OPENAI_API_KEY=sk-...
```

Then use the appropriate scripts:
- Gemini: `python ask_gemini.py`
- OpenAI: `python ask.py`

---

## 🆘 Troubleshooting

### "API key not found"
```bash
# Check .env exists
cat .env

# Should see:
GEMINI_API_KEY=AIza...
API_PROVIDER=gemini
```

### "Rate limit exceeded"
Wait 60 seconds. Free tier: 15 requests/minute.

### "Module not found: google.generativeai"
```bash
pip install google-generativeai
```

### "Invalid API key"
Get new key: https://aistudio.google.com/app/apikey

---

## 📚 Full Documentation

- **GEMINI_SETUP.md** - Detailed setup guide
- **README.md** - Complete features
- **ARCHITECTURE.md** - System design

---

## 🎉 You're Ready!

**Cost so far:** $0.00

**What you can do:**
- Ingest unlimited PDFs
- Run 1,500 queries/day
- Develop without spending money
- Learn RAG systems for free

**Next:** Add your PDF and start querying!

```bash
python ingest_gemini.py your_file.pdf
python ask_gemini.py "Your question"
```

---

**No credit card. No cost. Just build.** 🚀
