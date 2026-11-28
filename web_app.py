#!/usr/bin/env python3
"""Simple web interface for the RAG system."""

from flask import Flask, render_template, request, jsonify
from groq import Groq
from config_groq import Config

app = Flask(__name__)

# Knowledge base
KNOWLEDGE = {
    "economic": """The global economic impact of dental diseases is estimated at US$544 billion per year, split between US$356 billion in direct treatment costs and US$188 billion in productivity losses (Listl et al., 2015).""",
    
    "sugar": """The WHO recommends less than 10% of total daily energy intake from free sugars for dental caries prevention, with below 5% providing additional health benefits (WHO 2015).""",
    
    "timeline": """After scaling and root planing, clinicians should wait approximately 4 weeks to see the optimal effects of non-surgical periodontal therapy (ADA 2022).""",
    
    "fluoride": """For children under 3 years: use a smear (rice-grain) amount of fluoride toothpaste. For ages 3-5: use a pea-size amount. For children under 6, 2.26% fluoride varnish (5% NaF) is recommended.""",
    
    "periodontitis": """Periodontitis staging includes: Stage I (CAL 1-2mm), Stage II (CAL 3-4mm), Stage III (CAL ≥5mm, bone loss to middle third, ≤4 teeth lost), Stage IV (CAL ≥5mm, ≥5 teeth lost, complexity factors present)."""
}

def simple_retrieve(query):
    """Simple keyword-based retrieval."""
    query_lower = query.lower()
    matches = []
    
    for key, content in KNOWLEDGE.items():
        if any(word in content.lower() for word in query_lower.split()):
            matches.append(content)
    
    return matches if matches else list(KNOWLEDGE.values())

def ask_question(question):
    """Ask a question using Groq."""
    # Retrieve context
    context_chunks = simple_retrieve(question)
    context = "\n\n".join([f"[Source {i+1}]\n{chunk}" for i, chunk in enumerate(context_chunks)])
    
    # Build prompt
    prompt = f"""You are a Clinical Dental Knowledge Assistant. Answer ONLY using the information provided below.

Context:
{context}

Question: {question}

Answer the question using ONLY the information above. Cite sources as [Source N]. Keep the answer concise and clear."""
    
    # Call Groq
    client = Groq(api_key=Config.GROQ_API_KEY)
    response = client.chat.completions.create(
        model=Config.GENERATION_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
        max_tokens=500
    )
    
    return response.choices[0].message.content

@app.route('/')
def home():
    """Home page."""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    """Handle question."""
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({'error': 'Please enter a question'}), 400
        
        answer = ask_question(question)
        
        return jsonify({
            'question': question,
            'answer': answer,
            'cost': '$0.00 (FREE)'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🌐 Starting Dental RAG Web Interface")
    print("="*60)
    print("\n✅ Server starting...")
    print("🌐 Open your browser and go to:")
    print("\n   👉 http://localhost:5000\n")
    print("="*60)
    print("Press Ctrl+C to stop the server")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
