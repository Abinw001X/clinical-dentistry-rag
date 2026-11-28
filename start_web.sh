#!/bin/bash
# Start the Dental RAG Web Interface

echo "============================================================="
echo "🦷 Starting Dental RAG Web Interface"
echo "============================================================="
echo ""

# Start backend API
echo "📡 Starting Backend API (Port 5001)..."
cd ~/Downloads/clinical-dentistry-rag
python3 api_server.py > backend.log 2>&1 &
BACKEND_PID=$!
echo "   Backend PID: $BACKEND_PID"
sleep 3

# Check backend health
echo "🔍 Checking backend health..."
if curl -s http://localhost:5001/api/health > /dev/null; then
    echo "   ✅ Backend is running!"
else
    echo "   ❌ Backend failed to start. Check backend.log"
    exit 1
fi

# Start React frontend
echo ""
echo "🌐 Starting React Frontend (Port 3000)..."
cd ~/Downloads/clinical-dentistry-rag/dental-rag-web
npm start > react.log 2>&1 &
FRONTEND_PID=$!
echo "   Frontend PID: $FRONTEND_PID"

echo ""
echo "============================================================="
echo "🚀 Dental RAG Web Interface Starting..."
echo "============================================================="
echo ""
echo "Backend API:    http://localhost:5001"
echo "Web Interface:  http://localhost:3000"
echo ""
echo "⏳ Waiting 20 seconds for React to compile..."
echo ""
sleep 20

echo "============================================================="
echo "✅ READY!"
echo "============================================================="
echo ""
echo "🌐 Open your browser to: http://localhost:3000"
echo ""
echo "To stop the servers:"
echo "  kill $BACKEND_PID $FRONTEND_PID"
echo ""
echo "Or use: ./stop_web.sh"
echo "============================================================="
