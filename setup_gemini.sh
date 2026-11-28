#!/bin/bash

echo "=================================="
echo "🔑 Gemini API Setup Helper"
echo "=================================="
echo ""
echo "Step 1: Get your FREE Gemini API key"
echo "👉 Open: https://aistudio.google.com/app/apikey"
echo ""
echo "   1. Sign in with Google"
echo "   2. Click 'Create API key'"
echo "   3. Copy the key (starts with AIza...)"
echo ""
echo "Step 2: Enter your API key below"
echo ""
read -p "Paste your Gemini API key: " API_KEY

if [ -z "$API_KEY" ]; then
    echo "❌ No API key provided!"
    exit 1
fi

echo ""
echo "Setting up .env file..."

# Update .env file
cd /Users/abinwilson/Desktop/clinical-dentistry-rag
sed -i '' "s/GEMINI_API_KEY=.*/GEMINI_API_KEY=$API_KEY/" .env

echo "✓ API key added to .env"
echo ""
echo "Testing connection..."
python3 test_gemini.py

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================="
    echo "✅ SUCCESS! Gemini is ready!"
    echo "=================================="
    echo ""
    echo "Try it now:"
    echo "  python3 ingest_gemini.py your_file.pdf"
    echo "  python3 ask_gemini.py 'Your question'"
else
    echo ""
    echo "❌ Something went wrong. Check your API key."
    echo "Get a new key: https://aistudio.google.com/app/apikey"
fi
