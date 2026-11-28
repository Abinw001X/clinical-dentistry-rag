#!/bin/bash
# Stop the Dental RAG Web Interface

echo "🛑 Stopping Dental RAG Web Interface..."

# Stop backend
pkill -f api_server.py
echo "   ✅ Backend stopped"

# Stop React frontend
pkill -f react-scripts
echo "   ✅ Frontend stopped"

echo "🛑 All servers stopped!"
