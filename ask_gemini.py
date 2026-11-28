#!/usr/bin/env python3
"""Query the RAG system using FREE Gemini API."""

import argparse
import json
import sys
from config_gemini import Config
from retriever_gemini import GeminiRetriever
from generator_gemini import GeminiGenerator


def print_result(result: dict, verbose: bool = False):
    """Pretty print query result."""
    print(f"\n{'='*80}")
    print("💎 ANSWER (Powered by FREE Gemini)")
    print(f"{'='*80}")
    print(result['answer'])
    
    if result.get('citations'):
        print(f"\n{'='*80}")
        print("CITATIONS")
        print(f"{'='*80}")
        for idx, citation in enumerate(result['citations'], 1):
            print(f"{idx}. {citation.get('text', citation)}")
    
    if verbose and result.get('retrieved_chunks'):
        print(f"\n{'='*80}")
        print("RETRIEVED CHUNKS")
        print(f"{'='*80}")
        for idx, chunk in enumerate(result['retrieved_chunks'], 1):
            print(f"\nChunk {idx}:")
            if isinstance(chunk, dict):
                if 'metadata' in chunk:
                    metadata = chunk['metadata']
                    print(f"  Section: {metadata.get('section_title', 'N/A')}")
                    print(f"  Page: {metadata.get('page_number', 'N/A')}")
                    print(f"  Type: {metadata.get('content_type', 'N/A')}")
                    print(f"  Score: {chunk.get('similarity_score', 'N/A'):.3f}")
                if 'content' in chunk:
                    content = chunk['content']
                    if isinstance(content, str):
                        print(f"  Content: {content[:200]}...")
    
    print(f"\n{'='*80}")
    print("METADATA")
    print(f"{'='*80}")
    print(f"API Provider: 💎 Gemini (FREE)")
    print(f"Confidence: {'✓ High' if result.get('confidence_flag') else '⚠ Low (limited citations)'}")
    usage = result.get('token_usage', {})
    print(f"Tokens: {usage.get('total_tokens', 0)} (prompt: {usage.get('prompt_tokens', 0)}, completion: {usage.get('completion_tokens', 0)})")
    print(f"Cost: $0.00 (FREE!)")


def main():
    parser = argparse.ArgumentParser(
        description="Query the Dental RAG system using FREE Gemini API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python ask_gemini.py "What is the global economic impact of dental diseases?"
  python ask_gemini.py --verbose "What fluoride toothpaste for a 2-year-old?"
  python ask_gemini.py --json "Describe periodontitis staging" > result.json
        """
    )
    
    parser.add_argument(
        "query",
        help="Query to ask the RAG system"
    )
    
    parser.add_argument(
        "--top-k",
        type=int,
        help="Number of chunks to retrieve"
    )
    
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show retrieved chunks and detailed metadata"
    )
    
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output result as JSON"
    )
    
    args = parser.parse_args()
    
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"Configuration error: {e}", file=sys.stderr)
        sys.exit(1)
    
    if not args.json:
        print(f"💎 Gemini Mode (FREE)")
        print(f"Query: {args.query}\n")
    
    try:
        retriever = GeminiRetriever()
        generator = GeminiGenerator()
        
        # Retrieve relevant chunks
        if not args.json:
            print(f"Retrieving relevant chunks (top-{args.top_k or Config.TOP_K_RESULTS})...")
        
        retrieved_chunks = retriever.retrieve(args.query, top_k=args.top_k)
        
        if not retrieved_chunks:
            result = {
                "answer": "The indexed dental knowledge base does not contain information relevant to this query.",
                "citations": [],
                "retrieved_chunks": [],
                "confidence_flag": False,
                "token_usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
            }
        else:
            if not args.json:
                print(f"Found {len(retrieved_chunks)} relevant chunks")
                print("Generating answer with Gemini...")
            
            # Generate answer
            result = generator.generate_answer(args.query, retrieved_chunks)
        
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print_result(result, verbose=args.verbose)
        
    except Exception as e:
        print(f"\n❌ Error during query: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
