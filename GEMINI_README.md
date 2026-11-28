# 🆓 Use FREE Google Gemini API (No Credit Card!)

This RAG system now supports **Google Gemini API** - completely **FREE**, no credit card required!

---

## 🎯 Why Use Gemini?

✅ **100% FREE** - No payment method needed  
✅ **1,500 queries/day** - More than enough for learning & development  
✅ **Excellent quality** - Gemini 1.5 Flash works great for RAG  
✅ **2-minute setup** - Get API key instantly  
✅ **Same features** - Everything works, citations, hallucination control, etc.  

**Perfect for students, learners, and personal projects!**

---

## ⚡ Quick Start (2 Minutes)

### Step 1: Get FREE Gemini API Key
1. Go to: **https://aistudio.google.com/app/apikey**
2. Sign in with Google account
3. Click **"Create API key"**
4. Copy the key (starts with `AIza...`)

**Done! No credit card asked!**

### Step 2: Install

```bash
cd clinical-dentistry-rag
pip install google-generativeai
```

### Step 3: Configure

```bash
# Copy Gemini config
cp .env.gemini.example .env

# Edit it
nano .env  # or: open -e .env

# Add your key:
GEMINI_API_KEY=AIzaSy-YOUR-KEY-HERE
API_PROVIDER=gemini
```

### Step 4: Use!

```bash
# Test
python test_gemini.py

# Ingest
python ingest_gemini.py dental_rag_knowledge_article.pdf

# Query
python ask_gemini.py "What is the global economic impact of dental diseases?"
```

**Cost so far: $0.00** ✅

---

## 📁 Gemini Files Created

New files for Gemini support:

**Core Modules:**
- `config_gemini.py` - Gemini configuration
- `retriever_gemini.py` - Gemini embeddings & retrieval
- `generator_gemini.py` - Gemini text generation

**CLI Scripts:**
- `ingest_gemini.py` - Ingest PDFs with Gemini
- `ask_gemini.py` - Query with Gemini
- `test_gemini.py` - Test Gemini setup

**Configuration:**
- `.env.gemini.example` - Gemini config template

**Documentation:**
- `GEMINI_SETUP.md` - Detailed setup guide
- `GEMINI_QUICKSTART.md` - 5-minute guide
- `GEMINI_VS_OPENAI.md` - Comparison guide
- `GEMINI_README.md` - This file

---

## 🆚 Gemini vs OpenAI

| Feature | Gemini | OpenAI |
|---------|--------|--------|
| **Cost** | $0.00 | $1-5 per 1K queries |
| **Credit card** | ❌ Not needed | ✅ Required |
| **Daily limit** | 1,500 queries | Unlimited |
| **Quality** | Excellent | Excellent |
| **Best for** | Learning & dev | Production |

**See full comparison:** `GEMINI_VS_OPENAI.md`

---

## 💡 Usage Examples

```bash
# Test configuration
python test_gemini.py

# Ingest PDF
python ingest_gemini.py dental_rag_knowledge_article.pdf

# Ask questions
python ask_gemini.py "What is the WHO sugar recommendation?"

# Verbose output
python ask_gemini.py --verbose "What fluoride for a 2-year-old?"

# JSON output
python ask_gemini.py --json "Describe periodontitis staging"

# Clear and re-ingest
python ingest_gemini.py --clear dental_rag_knowledge_article.pdf
```

---

## 📊 Gemini Free Tier

| Limit | Value |
|-------|-------|
| Requests/minute | 15 |
| Requests/day | 1,500 |
| Tokens/day | 1,000,000 |
| Cost | $0.00 |

**Enough for:**
- 1,500 questions per day
- Thousands of PDFs
- Unlimited experiments
- Full development cycle

---

## 🔄 Switching Between APIs

The system supports **both** Gemini and OpenAI!

### Use Gemini (FREE):
```bash
python ingest_gemini.py file.pdf
python ask_gemini.py "question"
```

### Use OpenAI (PAID):
```bash
python ingest.py file.pdf
python ask.py "question"
```

### Or configure in .env:
```env
# Active provider
API_PROVIDER=gemini  # or openai

# API keys (add both if you want)
GEMINI_API_KEY=AIza...
OPENAI_API_KEY=sk-...
```

**Data is compatible!** Ingest once, query with either API.

---

## 🆘 Troubleshooting

### "API key not found"
```bash
# Check .env exists and contains:
GEMINI_API_KEY=AIza...
API_PROVIDER=gemini
```

### "Rate limit exceeded"
Wait 60 seconds. Free tier: 15 requests/minute.

### "Module not found"
```bash
pip install google-generativeai
```

### "Invalid API key"
Get new key: https://aistudio.google.com/app/apikey

---

## 📚 Documentation

| Guide | Purpose |
|-------|---------|
| **GEMINI_QUICKSTART.md** | 5-minute getting started |
| **GEMINI_SETUP.md** | Detailed setup instructions |
| **GEMINI_VS_OPENAI.md** | Compare Gemini vs OpenAI |
| **README.md** | Full system documentation |
| **ARCHITECTURE.md** | System design |

---

## ✅ What Works with Gemini

Everything! Including:

✅ Table-aware PDF parsing  
✅ Structure-aware chunking  
✅ Explicit citations  
✅ Hallucination resistance  
✅ Multi-hop reasoning  
✅ Rich metadata  
✅ All CLI tools  
✅ Evaluation suite  

Same quality, **zero cost!**

---

## 🎓 Learning Path

### Today: Setup (2 minutes)
```bash
1. Get Gemini API key
2. pip install google-generativeai
3. Configure .env
4. python test_gemini.py
```

### This Week: Experiment (FREE)
```bash
# Ingest your PDFs
python ingest_gemini.py *.pdf

# Ask questions
python ask_gemini.py "..."

# Learn RAG concepts
# Zero cost!
```

### Next Week: Advanced
```bash
# Run evaluation
python eval_rag.py

# Try different configs
# Edit config_gemini.py

# Compare with OpenAI (optional)
# See which you prefer
```

---

## 💰 Cost Comparison

### Learning Phase (Month 1)
- **50 queries/day × 30 days = 1,500 queries**
- Gemini: **$0.00** ✅
- OpenAI: **~$2-8** 💰

### Development (Month 2-3)
- **100 queries/day × 60 days = 6,000 queries**
- Gemini: **$0.00** ✅ (within daily limits)
- OpenAI: **~$6-30** 💰

### Savings: **$8-38**

**Plus:** No credit card stress, no surprise bills!

---

## 🚀 Get Started Now!

1. **Get FREE API key:** https://aistudio.google.com/app/apikey
2. **Install:** `pip install google-generativeai`
3. **Configure:** `cp .env.gemini.example .env`
4. **Test:** `python test_gemini.py`
5. **Build:** Start ingesting PDFs!

**Cost: $0.00**  
**Time: 2 minutes**  
**Credit card: Not needed**  

---

## 🤝 Support

- **Gemini API Keys:** https://aistudio.google.com/app/apikey
- **Gemini Docs:** https://ai.google.dev/docs
- **This Project:** See README.md for full docs

---

**Perfect for learning RAG systems without spending money!** 🎉

Start now: `python test_gemini.py`
