#!/usr/bin/env python3
"""Test configuration and environment setup."""

import sys
from pathlib import Path


def test_config():
    """Test that configuration loads correctly."""
    print("Testing configuration...\n")
    
    # Check .env file
    env_file = Path(".env")
    if not env_file.exists():
        print("❌ .env file not found!")
        print("   Run: cp .env.example .env")
        print("   Then edit .env and add your OPENAI_API_KEY")
        return False
    
    print("✓ .env file found")
    
    # Try to load config
    try:
        from config import Config
        print("✓ Config module loaded")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error loading config: {e}")
        return False
    
    # Check API key
    if not Config.OPENAI_API_KEY or Config.OPENAI_API_KEY == "your_openai_api_key_here":
        print("❌ OPENAI_API_KEY not set or using placeholder")
        print("   Edit .env and set: OPENAI_API_KEY=sk-...")
        return False
    
    print(f"✓ OpenAI API key found (starts with: {Config.OPENAI_API_KEY[:7]}...)")
    
    # Validate config
    try:
        Config.validate()
        print("✓ Configuration validated")
    except ValueError as e:
        print(f"❌ Configuration validation failed: {e}")
        return False
    
    # Print current settings
    print(f"\nCurrent Settings:")
    print(f"  RAG Mode: {Config.RAG_MODE}")
    print(f"  Embedding Model: {Config.EMBEDDING_MODEL}")
    print(f"  Embedding Dimensions: {Config.EMBEDDING_DIMENSIONS}")
    print(f"  Generation Model: {Config.GENERATION_MODEL}")
    print(f"  Chunk Size: {Config.CHUNK_SIZE} tokens")
    print(f"  Chunk Overlap: {Config.CHUNK_OVERLAP} tokens")
    print(f"  Top-K Results: {Config.TOP_K_RESULTS}")
    print(f"  Similarity Threshold: {Config.SIMILARITY_THRESHOLD}")
    
    # Test OpenAI connection
    print("\nTesting OpenAI API connection...")
    try:
        from openai import OpenAI
        client = OpenAI(api_key=Config.OPENAI_API_KEY)
        
        # Try a simple API call
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Say 'test successful' if you can read this."}],
            max_tokens=10
        )
        
        print(f"✓ OpenAI API connection successful")
        print(f"  Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"❌ OpenAI API connection failed: {e}")
        return False
    
    print("\n" + "="*60)
    print("✅ All tests passed! You're ready to use the RAG system.")
    print("="*60)
    print("\nNext steps:")
    print("1. Place your PDF in the project directory")
    print("2. Run: python ingest.py your_file.pdf")
    print("3. Run: python ask.py 'Your question here'")
    
    return True


if __name__ == "__main__":
    success = test_config()
    sys.exit(0 if success else 1)
