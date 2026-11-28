#!/usr/bin/env python3
"""Ingest documents using FREE Groq API."""

import sys
from pathlib import Path
from config_groq import Config
from pdf_parser import TableAwarePDFParser
from chunker import StructureAwareChunker
from retriever_groq_simple import SimpleGroqRetriever as GroqRetriever


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 ingest_groq.py <pdf_file>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    
    if not Path(pdf_path).exists():
        print(f"Error: File not found: {pdf_path}")
        sys.exit(1)
    
    print(f"\n{'='*60}")
    print("🚀 FREE Groq Mode: Parsing PDF")
    print(f"{'='*60}\n")
    
    # Parse PDF
    parser = TableAwarePDFParser(preserve_tables=True)
    print(f"Parsing: {pdf_path}")
    chunks = parser.parse_pdf(pdf_path)
    print(f"  Extracted {len(chunks)} initial chunks")
    
    # Chunk documents
    print("\nApplying structure-aware chunking...")
    chunker = StructureAwareChunker()
    final_chunks = chunker.chunk_documents(chunks)
    print(f"Final chunks: {len(final_chunks)}")
    
    # Ingest
    print(f"\n{'='*60}")
    print("🚀 Ingesting with Local Embeddings (FREE)")
    print(f"{'='*60}\n")
    
    retriever = GroqRetriever()
    stats = retriever.ingest_documents(final_chunks)
    
    print(f"\n{'='*60}")
    print("✓ Ingestion Complete!")
    print(f"{'='*60}")
    print(f"Total chunks: {stats['total_chunks']}")
    print(f"Embedding model: {stats['embedding_model']}")
    print(f"API provider: {stats['api_provider']}")
    print("\n💰 Cost: $0.00 (FREE!)")
    print("\n✅ Ready! Use: python3 ask_groq.py 'Your question'")


if __name__ == "__main__":
    main()
