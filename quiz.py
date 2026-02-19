import pytesseract
import pyautogui
from PIL import Image, ImageEnhance, ImageOps
from pynput import mouse
import threading
import queue
import tkinter as tk
import time
import logging
import requests
import platform
import shutil

# -------------------
# Logging
# -------------------
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# -------------------
# Tesseract OCR
# -------------------
if platform.system() == "Windows":
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
elif platform.system() == "Darwin":  # macOS
    tesseract_path = shutil.which("tesseract")
    if tesseract_path:
        pytesseract.pytesseract.tesseract_cmd = tesseract_path
    else:
        pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

# -------------------
# Global variables
# -------------------
start_pos = None
end_pos = None
popup_queue = queue.Queue()
stop_event = threading.Event()
root = None
current_popup = None

# -------------------
# Ollama integration
# -------------------
def ask_gpt(question):
    try:
        # Optimization: Be extremely concise for the popup
        prompt = f"Answer concisely (max 20 words):\n{question}"
        url = "http://localhost:11434/api/generate"
        payload = {"model": "phi3", "prompt": prompt, "stream": False}

        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "No response field in result.")
    except Exception as e:
        logging.error(f"Error contacting local AI: {e}")
        return "Error contacting local AI."

# -------------------
# OCR
# -------------------
def extract_text_from_region(left, top, width, height):
    try:
        screenshot = pyautogui.screenshot(region=(left, top, width, height))
        gray = ImageOps.grayscale(screenshot)
        enhanced = ImageEnhance.Contrast(gray).enhance(2.0)
        text = pytesseract.image_to_string(enhanced, config="--psm 6").strip()
        logging.info(f"Extracted text: {text}")
        return text
    except Exception as e:
        logging.error(f"Error extracting text: {e}")
        return ""

# -------------------
# Popup manager (Refactored for Main Thread)
# -------------------
def create_popup(answer):
    global current_popup
    if current_popup:
        current_popup.destroy()

    popup = tk.Toplevel(root)
    popup.overrideredirect(True)
    popup.attributes("-topmost", True)
    popup.attributes("-alpha", 0.9)
    popup.config(bg="#f0f0f0")
    
    label = tk.Label(
        popup,
        text=answer,
        font=("Arial", 11, "bold"),
        bg="#f0f0f0",
        fg="#2c3e50",
        padx=10,
        pady=5,
        wraplength=350,
        relief="ridge",
        borderwidth=2
    )
    label.pack()
    
    current_popup = popup
    update_popup_position(popup)
    
    # Auto-close after 8 seconds
    root.after(8000, lambda: popup.destroy() if popup.winfo_exists() else None)

def update_popup_position(popup):
    if not popup.winfo_exists():
        return
    try:
        x, y = pyautogui.position()
        # Offset to not be directly under the cursor
        popup.geometry(f"+{x + 20}+{y + 20}")
        root.after(50, lambda: update_popup_position(popup))
    except (tk.TclError, Exception):
        pass

def check_queue():
    """Checks the queue for new AI responses. Must be run on the main thread."""
    try:
        while True:
            answer = popup_queue.get_nowait()
            create_popup(answer)
    except queue.Empty:
        pass
    root.after(100, check_queue)

def show_popup(answer):
    popup_queue.put(answer)

# -------------------
# Mouse listener & Processing
# -------------------
def on_click(x, y, button, pressed):
    global start_pos, end_pos
    if button == mouse.Button.right:
        if pressed:
            start_pos = (x, y)
        else:
            end_pos = (x, y)
            if start_pos and end_pos:
                threading.Thread(target=process_selection, args=(start_pos, end_pos), daemon=True).start()

def process_selection(start, end):
    # Ensure coordinates are integers for pyautogui
    left = int(min(start[0], end[0]))
    top = int(min(start[1], end[1]))
    width = int(max(1, abs(end[0] - start[0])))
    height = int(max(1, abs(end[1] - start[1])))
    
    if width < 5 or height < 5:
        # Ignore accidental small clicks
        return

    show_popup("🔍 Thinking...")

    text = extract_text_from_region(left, top, width, height)
    if text:
        answer = ask_gpt(text)
        show_popup(answer)
    else:
        show_popup("❌ No text detected.")

# -------------------
# Main
# -------------------
def main():
    global root
    logging.info("Starting AI Assistant on Main Thread...")
    
    root = tk.Tk()
    root.withdraw() # Hide the main window
    
    # Start checking the queue for results
    root.after(100, check_queue)
    
    # Start mouse listener in a background thread
    mouse_listener = mouse.Listener(on_click=on_click)
    mouse_listener.start()
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        pass
    finally:
        stop_event.set()
        mouse_listener.stop()
        root.destroy()

if __name__ == "__main__":
    main()
