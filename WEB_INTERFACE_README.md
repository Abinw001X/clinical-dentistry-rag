# 🦷 Dental RAG Web Interface

**Author**: Abin Wilson  
**GitHub**: https://github.com/Abinw001X

## Overview

A **React.js web interface** for the Clinical Dentistry RAG (Retrieval-Augmented Generation) system. Ask dental questions in your browser and get instant answers with citations!

## ✅ What's Working

- ✅ **Backend API**: Flask server on port 5001
- ✅ **Frontend**: React.js app on port 3000
- ✅ **RAG Engine**: Groq API (FREE, no credit card)
- ✅ **Knowledge Base**: 5 dental topics with citations
- ✅ **Cost**: $0.00 per query

## 🚀 Quick Start

### Option 1: Automatic Start (Recommended)

```bash
cd /Users/abinwilson/Desktop/clinical-dentistry-rag
./start_web.sh
```

Wait 20 seconds, then open: **http://localhost:3000**

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd /Users/abinwilson/Desktop/clinical-dentistry-rag
python3 api_server.py
```

**Terminal 2 - Frontend:**
```bash
cd /Users/abinwilson/Desktop/clinical-dentistry-rag/dental-rag-web
npm start
```

Browser will auto-open at **http://localhost:3000**

## 🛑 Stop Servers

```bash
cd /Users/abinwilson/Desktop/clinical-dentistry-rag
./stop_web.sh
```

Or manually:
```bash
pkill -f api_server.py
pkill -f react-scripts
```

## 📁 Project Structure

```
clinical-dentistry-rag/
├── api_server.py           # Flask backend API
├── config_groq.py          # Groq API configuration
├── .env                    # API keys (GROQ_API_KEY)
├── start_web.sh            # Start both servers
├── stop_web.sh             # Stop both servers
└── dental-rag-web/         # React frontend
    ├── package.json        # Dependencies
    ├── public/
    │   └── index.html      # HTML template
    └── src/
        ├── App.js          # Main React component
        ├── App.css         # Styling
        └── index.js        # React entry point
```

## 🧪 Test the System

### 1. Test Backend API Directly

```bash
# Health check
curl http://localhost:5001/api/health

# Ask a question
curl -X POST http://localhost:5001/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the global economic impact?"}'
```

### 2. Use the Web Interface

1. Open **http://localhost:3000**
2. Click an example question or type your own
3. Click "🚀 Ask"
4. See answer with citations

## 💡 Example Questions

- What is the global economic impact of dental diseases?
- What does WHO recommend for sugar intake?
- What fluoride toothpaste amount for a 2 year old?
- How long to wait after periodontal therapy?

## 🔧 Troubleshooting

### Backend won't start

**Problem**: Port 5001 in use

**Solution**:
```bash
# Find process using port 5001
lsof -i :5001

# Kill it
kill -9 <PID>

# Restart backend
python3 api_server.py
```

### Frontend shows "Cannot connect"

**Problem**: Backend not running

**Solution**:
```bash
# Check if backend is running
curl http://localhost:5001/api/health

# If not running, start it
python3 api_server.py
```

### React won't compile

**Problem**: Node modules missing

**Solution**:
```bash
cd dental-rag-web
rm -rf node_modules package-lock.json
npm install
npm start
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│          Browser (localhost:3000)           │
│         React.js Frontend (UI)              │
└──────────────────┬──────────────────────────┘
                   │ HTTP POST /api/ask
                   │ {"question": "..."}
                   ▼
┌─────────────────────────────────────────────┐
│      Backend API (localhost:5001)           │
│      Flask + CORS                           │
├─────────────────────────────────────────────┤
│  1. Receive question                        │
│  2. Retrieve relevant context (hash-based)  │
│  3. Build prompt with context               │
│  4. Call Groq API (FREE)                    │
│  5. Return answer + citations               │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
         ┌────────────────────┐
         │   Groq API (FREE)  │
         │  gpt-oss-120b      │
         │  $0.00 per query   │
         └────────────────────┘
```

## 📊 API Endpoints

### GET /api/health
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "api": "Groq (FREE)",
  "model": "openai/gpt-oss-120b"
}
```

### POST /api/ask
Ask a dental question

**Request:**
```json
{
  "question": "What is the global economic impact?"
}
```

**Response:**
```json
{
  "question": "What is the global economic impact?",
  "answer": "The global economic impact of dental diseases is estimated at US$544 billion per year...",
  "sources": ["...", "..."],
  "cost": "$0.00 (FREE)"
}
```

### GET /api/topics
List available knowledge topics

**Response:**
```json
{
  "topics": [
    "Global economic impact of dental diseases",
    "WHO sugar intake recommendations",
    ...
  ]
}
```

## 🎨 Features

### Frontend (React.js)
- ✅ Clean, modern UI
- ✅ Example questions for quick testing
- ✅ Loading states with animations
- ✅ Conversation history
- ✅ Responsive design
- ✅ Cost display ($0.00)

### Backend (Flask)
- ✅ CORS enabled for React
- ✅ Simple keyword-based retrieval
- ✅ Groq API integration
- ✅ Health check endpoint
- ✅ Error handling
- ✅ JSON responses

## 💰 Cost Breakdown

| Component | Cost |
|-----------|------|
| Groq API | $0.00 |
| Hosting | Local (free) |
| Total | **$0.00** |

**Daily Limit**: 14,400 requests/day (Groq free tier)

## 🔐 Configuration

API keys are stored in `.env`:

```bash
GROQ_API_KEY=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
```

## 📚 Knowledge Base

Currently supports 5 topics:

1. **Economic Impact**: Global costs ($544B/year)
2. **Sugar Recommendations**: WHO guidelines (<10% energy)
3. **Treatment Timelines**: Periodontal therapy (4 weeks)
4. **Fluoride Guidelines**: Dosage for children by age
5. **Periodontitis**: Definition and characteristics

## 🚀 Next Steps

### Add More Knowledge
Edit `api_server.py` and add entries to `KNOWLEDGE` dict:

```python
KNOWLEDGE = {
    "topic_key": """Your dental knowledge text with citations..."""
}
```

### Deploy to Cloud
1. Build React: `cd dental-rag-web && npm run build`
2. Serve static files via Flask
3. Deploy to Heroku/Railway/Vercel (all have free tiers)

### Add Authentication
Install Flask-Login and add user sessions

### Add More Features
- History persistence (database)
- Export conversation as PDF
- Voice input
- Multi-language support

## 📞 Support

If something doesn't work:

1. Check both servers are running:
   ```bash
   curl http://localhost:5001/api/health
   curl http://localhost:3000
   ```

2. Check logs:
   ```bash
   cat backend.log
   cat dental-rag-web/react.log
   ```

3. Restart everything:
   ```bash
   ./stop_web.sh
   ./start_web.sh
   ```

## ✅ Success Checklist

- [ ] Backend running on port 5001
- [ ] Frontend running on port 3000
- [ ] Browser opens to http://localhost:3000
- [ ] Can click example questions
- [ ] Can type custom questions
- [ ] Gets answers with citations
- [ ] Shows $0.00 cost

## 🎉 You're Done!

Your dental RAG system is now accessible via web browser!

**URL**: http://localhost:3000

Enjoy your FREE, credit-card-free dental knowledge assistant! 🦷✨
