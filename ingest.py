#!/usr/bin/env python3
"""CLI script for ingesting PDF documents into the RAG system."""

import argparse
import json
import sys
from pathlib import Path
from config import Config
from pdf_parser import TableAwarePDFParser
from chunker import StructureAwareChunker
from retriever_custom import CustomRetriever
from retriever_managed import ManagedRetriever


def ingest_custom_mode(pdf_paths: list[str], clear_existing: bool = False):
    """Ingest documents using custom retrieval mode."""
    print(f"\n{'='*60}")
    print("Custom Mode: Parsing PDFs with table-aware extraction")
    print(f"{'='*60}\n")
    
    # Parse PDFs
    parser = TableAwarePDFParser(preserve_tables=True)
    all_parsed_chunks = []
    
    for pdf_path in pdf_paths:
        print(f"Parsing: {pdf_path}")
        chunks = parser.parse_pdf(pdf_path)
        all_parsed_chunks.extend(chunks)
        print(f"  Extracted {len(chunks)} initial chunks")
    
    print(f"\nTotal parsed chunks: {len(all_parsed_chunks)}")
    
    # Chunk documents
    print("\nApplying structure-aware chunking...")
    chunker = StructureAwareChunker()
    final_chunks = chunker.chunk_documents(all_parsed_chunks)
    print(f"Final chunks after splitting: {len(final_chunks)}")
    
    # Statistics
    table_chunks = sum(1 for c in final_chunks if c.metadata.get("content_type") == "table")
    prose_chunks = len(final_chunks) - table_chunks
    print(f"  - Table chunks (kept intact): {table_chunks}")
    print(f"  - Prose chunks (split with overlap): {prose_chunks}")
    
    # Ingest into vector database
    print(f"\n{'='*60}")
    print("Ingesting into ChromaDB Vector Database")
    print(f"{'='*60}\n")
    
    retriever = CustomRetriever()
    
    if clear_existing:
        print("Clearing existing collection...")
        retriever.clear_collection()
    
    stats = retriever.ingest_documents(final_chunks)
    
    print(f"\n{'='*60}")
    print("✓ Ingestion Complete!")
    print(f"{'='*60}")
    print(json.dumps(stats, indent=2))
    
    return stats


def ingest_managed_mode(pdf_paths: list[str]):
    """Ingest documents using managed retrieval mode."""
    print(f"\n{'='*60}")
    print("Managed Mode: Using OpenAI Vector Store")
    print(f"{'='*60}\n")
    
    retriever = ManagedRetriever()
    stats = retriever.ingest_documents(pdf_paths)
    
    print(f"\n{'='*60}")
    print("✓ Ingestion Complete!")
    print(f"{'='*60}")
    print(json.dumps(stats, indent=2))
    
    return stats


def main():
    parser = argparse.ArgumentParser(
        description="Ingest PDF documents into the Dental RAG system",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Custom mode (default)
  python ingest.py dental_rag_knowledge_article.pdf
  
  # Managed mode
  RAG_MODE=managed python ingest.py dental_rag_knowledge_article.pdf
  
  # Clear existing data and re-ingest
  python ingest.py --clear dental_rag_knowledge_article.pdf
  
  # Multiple PDFs
  python ingest.py doc1.pdf doc2.pdf doc3.pdf
        """
    )
    
    parser.add_argument(
        "pdf_paths",
        nargs="+",
        help="Paths to PDF files to ingest"
    )
    
    parser.add_argument(
        "--clear",
        action="store_true",
        help="Clear existing collection before ingesting (custom mode only)"
    )
    
    parser.add_argument(
        "--mode",
        choices=["managed", "custom"],
        help="Override RAG_MODE from .env"
    )
    
    args = parser.parse_args()
    
    # Validate PDF paths
    for pdf_path in args.pdf_paths:
        if not Path(pdf_path).exists():
            print(f"Error: File not found: {pdf_path}", file=sys.stderr)
            sys.exit(1)
        if not pdf_path.lower().endswith('.pdf'):
            print(f"Error: Not a PDF file: {pdf_path}", file=sys.stderr)
            sys.exit(1)
    
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"Configuration error: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Override mode if specified
    mode = args.mode or Config.RAG_MODE
    
    print(f"RAG Mode: {mode}")
    print(f"Files to ingest: {len(args.pdf_paths)}")
    
    try:
        if mode == "managed":
            stats = ingest_managed_mode(args.pdf_paths)
        else:
            stats = ingest_custom_mode(args.pdf_paths, clear_existing=args.clear)
        
        print("\n✅ Ready to answer queries! Use ask.py or start the API server.")
        
    except Exception as e:
        print(f"\n❌ Error during ingestion: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
