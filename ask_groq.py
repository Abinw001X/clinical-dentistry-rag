#!/usr/bin/env python3
"""Query using FREE Groq API."""

import sys
from config_groq import Config
from retriever_groq_simple import SimpleGroqRetriever as GroqRetriever
from generator_groq import GroqGenerator


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 ask_groq.py '<your question>'")
        sys.exit(1)
    
    query = sys.argv[1]
    
    print(f"\n🚀 Groq Mode (FREE & FAST)")
    print(f"Query: {query}\n")
    
    retriever = GroqRetriever()
    generator = GroqGenerator()
    
    print("Retrieving relevant chunks...")
    retrieved_chunks = retriever.retrieve(query)
    
    if not retrieved_chunks:
        print("\n❌ No relevant information found.")
        sys.exit(0)
    
    print(f"Found {len(retrieved_chunks)} relevant chunks")
    print("Generating answer with Groq...\n")
    
    result = generator.generate_answer(query, retrieved_chunks)
    
    print(f"{'='*80}")
    print("🚀 ANSWER (Powered by FREE Groq)")
    print(f"{'='*80}")
    print(result['answer'])
    
    if result.get('citations'):
        print(f"\n{'='*80}")
        print("CITATIONS")
        print(f"{'='*80}")
        for idx, citation in enumerate(result['citations'], 1):
            print(f"{idx}. {citation.get('text', citation)}")
    
    print(f"\n{'='*80}")
    print("METADATA")
    print(f"{'='*80}")
    print(f"API Provider: 🚀 Groq (FREE & FAST)")
    print(f"Confidence: {'✓ High' if result.get('confidence_flag') else '⚠ Low'}")
    usage = result.get('token_usage', {})
    print(f"Tokens: {usage.get('total_tokens', 0)}")
    print(f"Cost: $0.00 (FREE!)")


if __name__ == "__main__":
    main()
