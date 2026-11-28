# 🦷 Clinical Dentistry RAG System

**Author**: Abin Wilson  
**GitHub**: https://github.com/Abinw001X  
**License**: MIT

---

## 🎯 Project Overview

A **FREE**, production-ready **Retrieval-Augmented Generation (RAG)** system for clinical dentistry knowledge. Ask questions about dental health, treatments, and guidelines - get instant answers with scientific citations!

### 🌟 Key Features

- ✅ **100% FREE** - No credit card, no subscriptions
- ✅ **React.js Web Interface** - Modern, responsive UI
- ✅ **REST API Backend** - Flask server for easy integration
- ✅ **Groq AI** - Fast, free LLM inference
- ✅ **Citation-based Answers** - Every answer includes sources
- ✅ **Zero Setup RAG** - Works offline, no model downloads

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 14+
- Groq API key (FREE from [groq.com](https://console.groq.com/keys))

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Abinw001X/clinical-dentistry-rag.git
cd clinical-dentistry-rag

# 2. Install Python dependencies
pip3 install flask flask-cors groq python-dotenv

# 3. Install React dependencies
cd dental-rag-web
npm install
cd ..

# 4. Add your Groq API key to .env
echo "GROQ_API_KEY=your_groq_key_here" > .env
```

### Run the Application

```bash
# Start both backend and frontend
./start_web.sh

# Or start manually:
# Terminal 1: python3 api_server.py
# Terminal 2: cd dental-rag-web && npm start
```

**Open browser**: http://localhost:3000

---

## 📂 Project Structure

```
clinical-dentistry-rag/
├── README.md                   # This file
├── WEB_INTERFACE_README.md     # Detailed web interface docs
│
├── Backend (Python + Flask)
│   ├── api_server.py           # Flask REST API
│   ├── config_groq.py          # Groq configuration
│   ├── quick_demo.py           # Terminal-based demo
│   └── .env                    # API keys (not in git)
│
├── Frontend (React.js)
│   └── dental-rag-web/
│       ├── src/
│       │   ├── App.js          # Main React component
│       │   ├── App.css         # Styling
│       │   └── index.js        # Entry point
│       ├── public/
│       │   └── index.html      # HTML template
│       └── package.json        # Dependencies
│
└── Scripts
    ├── start_web.sh            # Start all servers
    └── stop_web.sh             # Stop all servers
```

---

## 🎮 Usage

### Web Interface

1. Open http://localhost:3000
2. Click an example question or type your own
3. Click "🚀 Ask"
4. Get instant answer with citations

### Terminal Demo

```bash
python3 quick_demo.py "What is the global economic impact?"
```

### API Usage

```bash
# Health check
curl http://localhost:5001/api/health

# Ask a question
curl -X POST http://localhost:5001/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What fluoride amount for a 3 year old?"}'
```

---

## 💡 Example Questions

- What is the global economic impact of dental diseases?
- What does WHO recommend for sugar intake?
- What fluoride toothpaste amount for a 2 year old?
- How long to wait after periodontal therapy?
- What is periodontitis?

---

## 🏗️ Architecture

```
┌─────────────────┐
│  React Frontend │  (Port 3000)
│   (Browser UI)  │
└────────┬────────┘
         │ HTTP POST /api/ask
         ▼
┌─────────────────┐
│  Flask Backend  │  (Port 5001)
│   REST API      │
├─────────────────┤
│ 1. Retrieve     │
│ 2. Build Prompt │
│ 3. Generate     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Groq API      │  (FREE)
│   gpt-oss-120b  │
└─────────────────┘
```

---

## 🔧 API Endpoints

### `GET /api/health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "api": "Groq (FREE)",
  "model": "openai/gpt-oss-120b"
}
```

### `POST /api/ask`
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
  "answer": "The global economic impact...",
  "sources": ["...", "..."],
  "cost": "$0.00 (FREE)"
}
```

### `GET /api/topics`
List available topics

---

## 📚 Knowledge Base

Currently includes:

1. **Economic Impact** - Global dental disease costs
2. **WHO Sugar Guidelines** - Recommended daily intake
3. **Treatment Timelines** - Periodontal therapy waiting periods
4. **Fluoride Recommendations** - Age-based dosage guidelines
5. **Periodontitis** - Definition and characteristics

### Adding More Knowledge

Edit `api_server.py`:

```python
KNOWLEDGE = {
    "your_topic": """Your evidence-based dental knowledge 
    with proper citations (Author Year)."""
}
```

---

## 💰 Cost

| Item | Cost |
|------|------|
| Groq API | **$0.00** |
| Hosting (Local) | **$0.00** |
| **Total** | **$0.00** |

**Groq Free Tier**: 14,400 requests/day

---

## 🛠️ Tech Stack

### Backend
- Python 3.14
- Flask (REST API)
- Flask-CORS (Cross-origin support)
- Groq SDK (LLM inference)
- python-dotenv (Environment variables)

### Frontend
- React.js 18.2
- Axios (HTTP client)
- CSS3 (Styling)

### AI/ML
- Groq Cloud API (gpt-oss-120b model)
- Hash-based embeddings (no downloads)
- Keyword-based retrieval

---

## 🔐 Security

- API keys stored in `.env` (never committed)
- CORS enabled for localhost only
- Input validation on all endpoints
- Error handling for all API calls

---

## 🧪 Testing

### Test Backend
```bash
# Health check
curl http://localhost:5001/api/health

# Ask question
python3 quick_demo.py "What is periodontitis?"
```

### Test Frontend
1. Open http://localhost:3000
2. Click example questions
3. Verify answers appear with citations

---

## 🐛 Troubleshooting

### Port 5001 already in use
```bash
# macOS: Disable AirPlay Receiver
System Settings → General → AirPlay Receiver → Off

# Or use different port
# Edit api_server.py: change port=5001 to port=5002
```

### Backend won't start
```bash
pip3 install flask flask-cors groq python-dotenv
```

### Frontend won't compile
```bash
cd dental-rag-web
rm -rf node_modules package-lock.json
npm install
```

### "Cannot connect to backend"
```bash
# Check backend is running
curl http://localhost:5001/api/health
```

---

## 📖 Documentation

- [WEB_INTERFACE_README.md](WEB_INTERFACE_README.md) - Detailed web interface guide
- [.env.example](.env.example) - Example environment configuration

---

## 🚀 Deployment

### Local (Current Setup)
Already running! Access at http://localhost:3000

### Cloud Deployment Options

#### Option 1: Vercel (Frontend) + Railway (Backend)
```bash
# Frontend (Vercel)
cd dental-rag-web
npm run build
vercel deploy

# Backend (Railway)
railway init
railway up
```

#### Option 2: Heroku (Full Stack)
```bash
# Create Procfile
echo "web: python3 api_server.py" > Procfile
git push heroku main
```

#### Option 3: AWS/GCP/Azure
See deployment guides in [WEB_INTERFACE_README.md](WEB_INTERFACE_README.md)

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

---

## 🙏 Acknowledgments

- OpenAI for the Dental RAG Project Blueprint inspiration
- Groq for free, fast LLM inference
- React.js community for amazing tools
- Flask team for lightweight web framework

---

## 📞 Contact

**Author**: Abin Wilson  
**GitHub**: https://github.com/Abinw001X  
**Project Link**: https://github.com/Abinw001X/clinical-dentistry-rag

---

## ⭐ Star This Project

If this project helped you, please give it a ⭐ on GitHub!

---

**Made with ❤️ by Abin Wilson**
