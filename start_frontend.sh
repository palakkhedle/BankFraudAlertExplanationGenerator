#!/bin/bash

echo "🎨 Starting Banking Fraud Alert Explainer - Frontend"
echo "===================================================="

cd frontend

if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

echo "🔧 Activating virtual environment..."
source venv/bin/activate

echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Frontend starting on http://localhost:8501"
echo "🔗 Make sure backend is running on http://localhost:8000"
echo ""

streamlit run streamlit_app.py
