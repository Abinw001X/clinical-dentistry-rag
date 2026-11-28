#!/usr/bin/env python3
"""
Quick RAG demo without complex dependencies.

Author: Abin Wilson
GitHub: https://github.com/Abinw001X
"""

from groq import Groq
from config_groq import Config

# Knowledge base
KNOWLEDGE = {
    "economic": """The global economic impact of dental diseases is estimated at US$544 billion per year, split between US$356 billion in direct treatment costs and US$188 billion in productivity losses (Listl et al., 2015).""",
    
    "sugar": """The WHO recommends less than 10% of total daily energy intake from free sugars for dental caries prevention, with below 5% providing additional health benefits (WHO 2015).""",
    
    "timeline": """After scaling and root planing, clinicians should wait approximately 4 weeks to see the optimal effects of non-surgical periodontal therapy (ADA 2022).""",
    
    "fluoride": """For children under 3 years: use a smear (rice-grain) amount of fluoride toothpaste. For ages 3-5: use a pea-size amount. For children under 6, 2.26% fluoride varnish (5% NaF) is recommended."""
}

def simple_retrieve(query):
    """Simple keyword-based retrieval."""
    query_lower = query.lower()
    matches = []
    
    for key, content in KNOWLEDGE.items():
        # Simple keyword matching
        if any(word in content.lower() for word in query_lower.split()):
            matches.append(content)
    
    return matches if matches else list(KNOWLEDGE.values())

def ask_question(question):
    """Ask a question using Groq."""
    print(f"\n🚀 Question: {question}\n")
    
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
    
    print("="*80)
    print("ANSWER")
    print("="*80)
    print(answer)
    print("\n" + "="*80)
    print(f"💰 Cost: $0.00 (FREE Groq API)")
    print("="*80 + "\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("\n🚀 Quick RAG Demo - Ask Dental Questions!\n")
        print("Available topics:")
        print("  - Global economic impact of dental diseases")
        print("  - WHO sugar recommendations")
        print("  - Treatment timelines")
        print("  - Fluoride recommendations for children")
        print("\nUsage: python3 quick_demo.py '<your question>'")
        print("\nExamples:")
        print("  python3 quick_demo.py 'What is the global economic impact?'")
        print("  python3 quick_demo.py 'What does WHO recommend for sugar?'")
        print("  python3 quick_demo.py 'How long to wait after scaling?'")
        sys.exit(0)
    
    question = sys.argv[1]
    ask_question(question)
