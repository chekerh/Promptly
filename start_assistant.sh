#!/bin/bash

# Assistant Launcher for MacBook M4 Pro
# This script ensures Ollama is running and launches the Assistant in the correct Python environment.

echo "🚀 Starting AI Assistant..."

# 1. Ensure Ollama service is running
if ! pgrep -x "ollama" > /dev/null; then
    echo "🧠 Ollama is not running. Starting Ollama service via Homebrew..."
    brew services start ollama
    # Give it a few seconds to initialize
    sleep 3
else
    echo "✅ Ollama service is already active."
fi

# 2. Check if the model exists (phi3)
echo "🔍 Checking for phi3 model..."
if ! /opt/homebrew/bin/ollama list | grep -q "phi3"; then
    echo "📥 Model 'phi3' not found. Pulling now (this might take a moment)..."
    /opt/homebrew/bin/ollama pull phi3
else
    echo "✅ Model 'phi3' is ready."
fi

# 3. Launch the Python Assistant in the virtual environment
echo "💻 Launching GUI..."
echo "💡 To stop, press Ctrl+C"

# Ensure no ghost processes are running
pkill -f quiz.py 2>/dev/null

# Trap Ctrl+C (SIGINT) to ensure cleanly killing everything
trap 'echo -e "\n🛑 Stopping..."; pkill -f quiz.py; exit' SIGINT

./venv/bin/python quiz.py

# Handle script exit
pkill -f quiz.py 2>/dev/null
echo "👋 Assistant closed."
