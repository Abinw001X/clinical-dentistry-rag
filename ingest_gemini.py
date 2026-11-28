#!/usr/bin/env python3
"""Ingest documents using FREE Gemini API."""

import argparse
import json
import sys
from pathlib import Path
from config_gemini import Config
from pdf_parser import TableAwarePDFParser
from chunker import StructureAwareChunker
from retriever_gemini import GeminiRetriever


def main():
    parser = argparse.ArgumentParser(
        description="Ingest PDF documents using FREE Gemini API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python ingest_gemini.py dental_rag_knowledge_article.pdf
  python ingest_gemini.py --clear dental_rag_knowledge_article.pdf
  python ingest_gemini.py doc1.pdf doc2.pdf doc3.pdf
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
        help="Clear existing collection before ingesting"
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
    
    print(f"\n{'='*60}")
    print("💎 FREE Gemini Mode: Parsing PDFs")
    print(f"{'='*60}\n")
    print("✨ Using Google Gemini API (FREE - No credit card!)")
    print(f"Files to ingest: {len(args.pdf_paths)}\n")
    
    try:
        # Parse PDFs
        parser = TableAwarePDFParser(preserve_tables=True)
        all_parsed_chunks = []
        
        for pdf_path in args.pdf_paths:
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
        print("💎 Ingesting into ChromaDB with Gemini Embeddings (FREE)")
        print(f"{'='*60}\n")
        
        retriever = GeminiRetriever()
        
        if args.clear:
            print("Clearing existing collection...")
            retriever.clear_collection()
        
        stats = retriever.ingest_documents(final_chunks)
        
        print(f"\n{'='*60}")
        print("✓ Ingestion Complete!")
        print(f"{'='*60}")
        print(json.dumps(stats, indent=2))
        
        print("\n💰 Cost: $0.00 (FREE!)")
        print("💡 Gemini Free Tier: 15 req/min, 1,500 req/day")
        print("\n✅ Ready to answer queries! Use: python ask_gemini.py \"Your question\"")
        
    except Exception as e:
        print(f"\n❌ Error during ingestion: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
