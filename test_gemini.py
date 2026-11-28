#!/usr/bin/env python3
"""Test Gemini API configuration and connectivity."""

import sys


def test_gemini():
    """Test that Gemini API is configured correctly."""
    print("Testing Gemini API configuration...\n")
    
    # Check config
    try:
        from config_gemini import Config
        print("✓ Config module loaded")
    except Exception as e:
        print(f"❌ Failed to load config: {e}")
        return False
    
    # Check API key
    if not Config.GEMINI_API_KEY or Config.GEMINI_API_KEY == "your_gemini_api_key_here":
        print("❌ GEMINI_API_KEY not set")
        print("\n🔑 Get your FREE Gemini API key:")
        print("   1. Go to: https://aistudio.google.com/app/apikey")
        print("   2. Sign in with Google account")
        print("   3. Click 'Create API key'")
        print("   4. Copy the key")
        print("   5. Add to .env: GEMINI_API_KEY=AIza...")
        return False
    
    print(f"✓ Gemini API key found (starts with: {Config.GEMINI_API_KEY[:10]}...)")
    
    # Test Gemini connection
    print("\nTesting Gemini API connection...")
    try:
        import google.generativeai as genai
        
        genai.configure(api_key=Config.GEMINI_API_KEY)
        
        # Test embedding
        print("  Testing embeddings...")
        result = genai.embed_content(
            model="models/text-embedding-004",
            content="test",
            task_type="retrieval_document"
        )
        print(f"  ✓ Embedding test passed (dimension: {len(result['embedding'])})")
        
        # Test generation
        print("  Testing generation...")
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content("Say 'test successful' if you can read this.")
        print(f"  ✓ Generation test passed")
        print(f"  Response: {response.text[:100]}")
        
    except Exception as e:
        print(f"❌ Gemini API test failed: {e}")
        print("\nTroubleshooting:")
        print("  • Check your API key is correct")
        print("  • Ensure you have internet connection")
        print("  • Get new key: https://aistudio.google.com/app/apikey")
        return False
    
    print("\n" + "="*60)
    print("✅ Gemini API is ready to use!")
    print("="*60)
    print("\nConfiguration:")
    print(f"  API Provider: {Config.API_PROVIDER}")
    print(f"  Embedding Model: {Config.EMBEDDING_MODEL}")
    print(f"  Generation Model: {Config.GENERATION_MODEL}")
    print(f"  Embedding Dimensions: {Config.EMBEDDING_DIMENSIONS}")
    print(f"  Chunk Size: {Config.CHUNK_SIZE}")
    print(f"  Top-K Results: {Config.TOP_K_RESULTS}")
    
    print("\n💰 Gemini Free Tier:")
    print("  • 15 requests/minute")
    print("  • 1,500 requests/day")
    print("  • 1,000,000 tokens/day")
    print("  • NO CREDIT CARD REQUIRED!")
    
    print("\n🚀 Next steps:")
    print("  1. python ingest_gemini.py dental_rag_knowledge_article.pdf")
    print("  2. python ask_gemini.py 'Your question'")
    
    return True


if __name__ == "__main__":
    success = test_gemini()
    sys.exit(0 if success else 1)
