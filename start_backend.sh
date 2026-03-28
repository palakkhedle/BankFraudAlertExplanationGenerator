#!/bin/bash

echo "🚀 Starting Banking Fraud Alert Explainer - Backend"
echo "=================================================="

cd backend

if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "📝 Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit backend/.env and add your OpenAI API key!"
    echo "   OPENAI_API_KEY=sk-your-key-here"
    echo ""
    read -p "Press Enter after adding your API key..."
fi

if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

echo "🔧 Activating virtual environment..."
source venv/bin/activate

echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Backend starting on http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""

uvicorn app.main:app --reload --port 8000
