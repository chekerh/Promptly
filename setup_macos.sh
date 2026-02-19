#!/bin/bash

echo "🚀 Setting up AI Assistant for macOS..."
echo ""

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "📦 Installing Homebrew (package manager for macOS)..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
else
    echo "✅ Homebrew is already installed"
fi

echo ""
echo "📦 Installing Tesseract OCR..."
brew install tesseract

echo ""
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

echo ""
echo "🧠 Installing Ollama..."
if ! command -v ollama &> /dev/null; then
    echo "Installing Ollama via Homebrew..."
    brew install ollama
    echo "✅ Ollama installed. Please start it manually or it will start automatically."
else
    echo "✅ Ollama is already installed"
fi

echo ""
echo "📥 Downloading phi3 model (this may take a few minutes)..."
ollama pull phi3

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "  1. Start Ollama (choose one method):"
echo "     - Option A: Run 'ollama serve' in a terminal"
echo "     - Option B: Open Ollama.app from Applications (if installed via .dmg)"
echo "  2. Download the model: ollama pull phi3"
echo "  3. Run the assistant: python3 quiz.py"
echo ""
echo "💡 Note: Ollama needs to be running before you start the assistant!"
echo ""

