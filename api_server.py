#!/usr/bin/env python3
"""
Flask API server for Dental RAG web interface.

Author: Abin Wilson
GitHub: https://github.com/Abinw001X
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
from config_groq import Config

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Knowledge base
KNOWLEDGE = {
    "economic": """The global economic impact of dental diseases is estimated at US$544 billion per year, split between US$356 billion in direct treatment costs and US$188 billion in productivity losses (Listl et al., 2015).""",
    
    "sugar": """The WHO recommends less than 10% of total daily energy intake from free sugars for dental caries prevention, with below 5% providing additional health benefits (WHO 2015).""",
    
    "timeline": """After scaling and root planing, clinicians should wait approximately 4 weeks to see the optimal effects of non-surgical periodontal therapy (ADA 2022).""",
    
    "fluoride": """For children under 3 years: use a smear (rice-grain) amount of fluoride toothpaste. For ages 3-5: use a pea-size amount. For children under 6, 2.26% fluoride varnish (5% NaF) is recommended.""",
    
    "periodontitis": """Periodontitis is a chronic inflammatory disease affecting the supporting structures of the teeth, including the gingiva, periodontal ligament, cementum, and alveolar bone."""
}

def simple_retrieve(query):
    """Simple keyword-based retrieval."""
    query_lower = query.lower()
    matches = []
    
    for key, content in KNOWLEDGE.items():
        if any(word in content.lower() for word in query_lower.split()):
            matches.append(content)
    
    return matches if matches else list(KNOWLEDGE.values())[:3]

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'api': 'Groq (FREE)',
        'model': Config.GENERATION_MODEL
    })

@app.route('/api/ask', methods=['POST'])
def ask_question():
    """Answer a dental question."""
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({'error': 'Question is required'}), 400
        
        # Retrieve context
        context_chunks = simple_retrieve(question)
        context = "\n\n".join([f"[Source {i+1}]\n{chunk}" for i, chunk in enumerate(context_chunks)])
        
        # Build prompt
        prompt = f"""You are a Clinical Dental Knowledge Assistant. Answer ONLY using the information provided below.

Context:
{context}

Question: {question}

Answer the question using ONLY the information above. Cite sources as [Source N]."""
        
        # Call Groq
        client = Groq(api_key=Config.GROQ_API_KEY)
        response = client.chat.completions.create(
            model=Config.GENERATION_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
            max_tokens=500
        )
        
        answer = response.choices[0].message.content
        
        return jsonify({
            'question': question,
            'answer': answer,
            'sources': context_chunks,
            'cost': '$0.00 (FREE)'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/topics', methods=['GET'])
def get_topics():
    """Get available knowledge topics."""
    topics = [
        "Global economic impact of dental diseases",
        "WHO sugar intake recommendations",
        "Treatment timelines (periodontal therapy)",
        "Fluoride toothpaste recommendations for children",
        "Periodontitis definition and characteristics"
    ]
    return jsonify({'topics': topics})

if __name__ == '__main__':
    print("\n" + "="*80)
    print("🦷 Clinical Dentistry RAG API Server")
    print("="*80)
    print(f"API: Groq (FREE) - {Config.GENERATION_MODEL}")
    print(f"Server: http://localhost:5001")
    print(f"Endpoints:")
    print(f"  GET  /api/health  - Health check")
    print(f"  POST /api/ask     - Ask a question")
    print(f"  GET  /api/topics  - List available topics")
    print("="*80 + "\n")
    
    app.run(host='0.0.0.0', port=5001, debug=False)
