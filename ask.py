#!/usr/bin/env python3
"""CLI script for querying the Dental RAG system."""

import argparse
import json
import sys
from config import Config
from retriever_custom import CustomRetriever
from retriever_managed import ManagedRetriever
from generator import ResponseGenerator


def query_custom_mode(query: str, top_k: int = None) -> dict:
    """Query using custom retrieval mode."""
    retriever = CustomRetriever()
    generator = ResponseGenerator()
    
    # Retrieve relevant chunks
    print(f"Retrieving relevant chunks (top-{top_k or Config.TOP_K_RESULTS})...")
    retrieved_chunks = retriever.retrieve(query, top_k=top_k)
    
    if not retrieved_chunks:
        return {
            "answer": "The indexed dental knowledge base does not contain information relevant to this query.",
            "citations": [],
            "retrieved_chunks": [],
            "confidence_flag": False,
            "token_usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        }
    
    print(f"Found {len(retrieved_chunks)} relevant chunks")
    
    # Generate answer
    print("Generating answer...")
    result = generator.generate_answer(query, retrieved_chunks)
    
    return result


def query_managed_mode(query: str) -> dict:
    """Query using managed retrieval mode."""
    retriever = ManagedRetriever()
    
    print("Querying OpenAI Vector Store...")
    result = retriever.retrieve_and_generate(query)
    
    return result


def print_result(result: dict, verbose: bool = False):
    """Pretty print query result."""
    print(f"\n{'='*80}")
    print("ANSWER")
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
                    print(f"  Score: {chunk.get('similarity_score', chunk.get('score', 'N/A')):.3f}")
                if 'content' in chunk:
                    content = chunk['content']
                    if isinstance(content, str):
                        print(f"  Content: {content[:200]}...")
    
    print(f"\n{'='*80}")
    print("METADATA")
    print(f"{'='*80}")
    print(f"Confidence: {'✓ High' if result.get('confidence_flag') else '⚠ Low (limited citations)'}")
    usage = result.get('token_usage', {})
    print(f"Tokens: {usage.get('total_tokens', 0)} (prompt: {usage.get('prompt_tokens', 0)}, completion: {usage.get('completion_tokens', 0)})")


def main():
    parser = argparse.ArgumentParser(
        description="Query the Dental RAG system",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Simple query
  python ask.py "What is the global economic impact of dental diseases?"
  
  # Verbose output
  python ask.py --verbose "What fluoride toothpaste amount for a 2-year-old?"
  
  # JSON output
  python ask.py --json "Describe periodontitis staging" > result.json
  
  # Custom retrieval count
  python ask.py --top-k 10 "What are the treatment options?"
        """
    )
    
    parser.add_argument(
        "query",
        help="Query to ask the RAG system"
    )
    
    parser.add_argument(
        "--mode",
        choices=["managed", "custom"],
        help="Override RAG_MODE from .env"
    )
    
    parser.add_argument(
        "--top-k",
        type=int,
        help="Number of chunks to retrieve (custom mode only)"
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
    
    # Override mode if specified
    mode = args.mode or Config.RAG_MODE
    
    if not args.json:
        print(f"RAG Mode: {mode}")
        print(f"Query: {args.query}\n")
    
    try:
        if mode == "managed":
            result = query_managed_mode(args.query)
        else:
            result = query_custom_mode(args.query, top_k=args.top_k)
        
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
