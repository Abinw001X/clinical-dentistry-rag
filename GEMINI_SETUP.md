# Google Gemini API Setup Guide (100% FREE - No Credit Card!)

Complete guide to use Google Gemini API instead of OpenAI - **completely free, no credit card required!**

---

## ✨ Why Gemini?

✅ **Completely FREE** - No credit card needed  
✅ **Generous limits** - 15 requests/minute, 1,500 requests/day  
✅ **Free quota** - 1 million tokens per day  
✅ **Great quality** - Gemini 1.5 Flash is excellent for RAG  
✅ **Easy setup** - Get API key in 2 minutes  

---

## Step 1: Get Free Gemini API Key

### 1. Go to Google AI Studio
Visit: **https://aistudio.google.com/app/apikey**

### 2. Sign in with Google Account
- Use any Google/Gmail account
- No payment method required!

### 3. Create API Key
- Click **"Create API key"**
- Select existing project or create new one
- Click **"Create API key in new project"**
- Copy your key (starts with `AIza...`)
- That's it! No credit card needed!

---

## Step 2: Install Gemini Support

Add Gemini SDK to your project:

```bash
cd /Users/abinwilson/Desktop/clinical-dentistry-rag
pip install google-generativeai
```

---

## Step 3: Configure for Gemini

### Update .env file:

```bash
cp .env.example .env
nano .env  # or: open -e .env
```

**Add these lines:**
```env
# Gemini API (FREE - No credit card!)
GEMINI_API_KEY=AIzaSy-YOUR-ACTUAL-KEY-HERE
API_PROVIDER=gemini

# Gemini Models (all free)
EMBEDDING_MODEL=models/text-embedding-004
GENERATION_MODEL=models/gemini-1.5-flash
GENERATION_TEMPERATURE=0.1

# Keep these settings
RAG_MODE=custom
CHUNK_SIZE=800
CHUNK_OVERLAP=150
TOP_K_RESULTS=6
SIMILARITY_THRESHOLD=0.65
```

---

## Step 4: Test Gemini Setup

I'll create a test script for you:

```bash
python test_gemini.py
```

Expected output:
```
✓ Gemini API key found
✓ Gemini API connection successful
✓ Embedding test passed
✓ Generation test passed

🎉 Gemini is ready to use!
```

---

## Gemini Free Tier Limits

| Feature | Free Limit |
|---------|------------|
| **Requests/minute** | 15 |
| **Requests/day** | 1,500 |
| **Tokens/day** | 1,000,000 |
| **Cost** | $0.00 (FREE!) |

**Perfect for:**
- Development & testing
- Small to medium projects
- Personal use
- Learning & experimentation

---

## Gemini vs OpenAI Comparison

| Feature | Gemini (Free) | OpenAI (Paid) |
|---------|---------------|---------------|
| **Cost** | $0 | ~$1-5 per 1000 queries |
| **Credit card** | Not required | Required |
| **Quality** | Excellent | Excellent |
| **Speed** | Fast | Fast |
| **Context window** | 1M tokens | 128K tokens |
| **Best for** | No budget | Production at scale |

---

## Usage Examples

After setup, use the system normally:

```bash
# Ingest PDF
python ingest.py dental_rag_knowledge_article.pdf

# Query
python ask.py "What is the global economic impact of dental diseases?"

# Evaluate
python eval_rag.py

# API Server
python api_server.py
```

Everything works the same, just using Gemini instead of OpenAI!

---

## Other Free Alternatives

If you want more options:

### 1. **Cohere (Free Tier)**
- Website: https://cohere.com/
- Free: 100 requests/minute
- No credit card required
- Good embeddings

### 2. **Hugging Face (Free)**
- Website: https://huggingface.co/
- Free API access
- Many open models
- Slower than Gemini

### 3. **Ollama (Local, 100% Free)**
- Website: https://ollama.ai/
- Runs on your computer
- No API needed
- No internet required
- Requires 8GB+ RAM

---

## Troubleshooting

### "API key not found"
- Check GEMINI_API_KEY in .env
- Ensure no spaces around the key
- File must be named `.env` (not `.env.txt`)

### "Rate limit exceeded"
- Free tier: 15 requests/minute
- Wait 60 seconds
- Or reduce concurrent requests

### "Invalid API key"
- Get new key: https://aistudio.google.com/app/apikey
- Key should start with `AIza`
- Copy entire key

### "Module not found: google.generativeai"
```bash
pip install google-generativeai
```

---

## Next Steps

1. ✅ Get Gemini API key (2 minutes)
2. ✅ Run: `pip install google-generativeai`
3. ✅ Configure .env with GEMINI_API_KEY
4. ✅ Run: `python test_gemini.py`
5. ✅ Start using: `python ingest.py your.pdf`

---

**Perfect solution for learning and development without spending money!** 🎉
