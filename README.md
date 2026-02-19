# 🤖 AI Assistant — Smart OCR & Local AI Helper

<p align="center">
  <img src="https://cdn-icons-png.flaticon.com/512/4712/4712100.png" width="120" alt="AI Assistant Icon">
</p>

> 🧠 A lightweight Python-based desktop assistant that combines **OCR (Optical Character Recognition)** with **Local AI processing** to extract, analyze, and answer text directly from your screen!

---

## 🌟 Features

✨ **Real-Time OCR** — Capture text from anywhere on your screen using Tesseract.  
🧩 **Local AI Integration** — Sends extracted text to a local LLM (via Ollama or localhost:11434).  
💬 **Instant Popup Display** — AI responses appear beside your cursor for quick reading.  
⚡ **Quick Shortcuts** —  
   - 🖱️ Right-click → Define start/end points for screenshot OCR.  
   - ⇧ Shift → Trigger small area OCR around your cursor.  
📜 **Detailed Logging** — All events and errors stored in `ai_assistant.log`.  
🧠 **Offline Ready** — Works without cloud APIs or internet connection.  

---

## 🧰 Tech Stack

| Component | Description |
|------------|-------------|
| 🐍 **Python 3.10+** | Core language |
| 🔤 **Tesseract OCR** | Text recognition engine |
| 🧠 **Ollama** | Local language model integration (REQUIRED) |
| 🪟 **Tkinter GUI** | Lightweight popup interface |
| 📄 **Logging** | Tracks OCR and AI events |

---

## 🗂️ Project Structure

```
.
├── .gitignore
├── ai_assistant.log              # Log of OCR & AI activity
├── quiz.py                       # Main Python script
├── PYZ-00.pyz                    # Compiled executable version
├── OllamaSetup.exe               # Local AI installer
├── tesseract-ocr-w64-setup.exe   # OCR engine installer (Windows)
├── setup_macos.sh                # Automated setup script for macOS
├── requirements.txt              # Python dependencies
└── README.md                     # This file 😉
```

---

## ⚙️ Installation Guide

### 🍎 macOS Installation (Quick Setup)

**Automated Setup:**
```bash
chmod +x setup_macos.sh
./setup_macos.sh
```

**Manual Setup:**

1. **Install Homebrew** (if not already installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **Install Tesseract OCR:**
   ```bash
   brew install tesseract
   ```

3. **Install Python dependencies:**
   ```bash
   pip3 install -r requirements.txt
   ```

4. **Install Ollama** (REQUIRED):
   
   **Option A - Via Homebrew (recommended):**
   ```bash
   brew install ollama
   ```
   
   **Option B - Download installer:**
   - Visit https://ollama.com/download/mac
   - Download and install the `.dmg` file
   - Move Ollama.app to Applications folder

5. **Start Ollama** (choose one method):
   - **Via Homebrew:** `ollama serve` (run in a separate terminal)
   - **Via .dmg installer:** Open Ollama.app from Applications

6. **Download the AI model** (in a new terminal):
   ```bash
   ollama pull phi3
   ```

7. **Run the assistant:**
   ```bash
   python3 quiz.py
   ```
   
   **⚠️ Important:** Make sure Ollama is running before starting the assistant!

---

### 🪟 Windows Installation

### 🧩 Step 1 — Prerequisites
Make sure you have the following installed:
```bash
Python 3.10+
Tesseract OCR
Ollama (REQUIRED - not optional)
```

### 🧩 Step 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### 🧩 Step 3 — Install Ollama
Download and install from: https://ollama.com/download
Then download the model:
```bash
ollama pull phi3
```

### 🧩 Step 4 — Configure Tesseract
Add Tesseract to your environment path or specify manually:
```bash
setx TESSDATA_PREFIX "C:\Program Files\Tesseract-OCR\tessdata"
```

### 🧩 Step 5 — Run the Assistant
**Option 1 (Source):**
```bash
python quiz.py
```

**Option 2 (Compiled):**
```bash
python PYZ-00.pyz
```

**⚠️ Important:** Make sure Ollama is running before starting the assistant!

---

## 🧠 How It Works

1️⃣ Select a region or hover over text on your screen.  
2️⃣ The app captures and extracts text using **Tesseract OCR**.  
3️⃣ The text is sent to a **local AI model** via `localhost:11434`.  
4️⃣ A popup window instantly shows the AI’s processed response.  

🪶 Example use cases:
- 📚 Automatically answer quiz or test questions.  
- 🌐 Extract and summarize web content.  
- 💬 Translate or explain on-screen text.  

---

## 🚀 Troubleshooting

| Problem | Possible Fix |
|----------|---------------|
| ❌ *“main thread is not in main loop”* | Ensure Tkinter GUI actions run on the main thread. |
| ⚠️ *“float division by zero”* | Try enlarging your OCR selection area. |
| ⏳ *“HTTPConnectionPool Read timed out”* | Verify your local AI (Ollama) server is running. |

---

## 💡 Development Notes

- Logging handled via Python’s `logging` module → `ai_assistant.log`  
- Architecture divided into:
  - 🧩 `ocr_engine` → Extracts text  
  - 🤖 `ai_connector` → Handles AI calls  
  - 🪟 `ui_manager` → Displays popup interface  

---

## 🔮 Future Improvements

✅ Multi-language OCR support  
✅ Text-to-Speech feedback (pyttsx3)  
✅ System tray minimization  
✅ Modern GUI redesign with PyQt  

---

## 🪪 License

This project is released under the **MIT License**.  
You are free to use, modify, and distribute — just credit the original author. 🙌  

---

<p align="center">
  <b>✨ Made with Python, AI, and a bit of caffeine ☕ ✨</b>
</p>
