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

# -------------------
# Logging
# -------------------
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# -------------------
# Tesseract OCR
# -------------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -------------------
# Global variables
# -------------------
start_pos = None
end_pos = None
popup_queue = queue.Queue()
stop_event = threading.Event()
root = None

# -------------------
# Ollama integration
# -------------------
def ask_gpt(question):
    try:
        prompt = f"Answer concisely, only give the correct answer:\n{question}"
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
# Popup manager
# -------------------
def create_popup():
    popup = tk.Toplevel()
    popup.overrideredirect(True)
    popup.attributes("-topmost", True)
    popup.attributes("-alpha", 0.9)
    popup.config(bg="#f0f0f0")
    label = tk.Label(
        popup,
        text="",
        font=("Arial", 9),
        bg="#f0f0f0",
        fg="black",
        padx=5,
        pady=2,
        wraplength=300,
    )
    label.pack()
    return popup, label

def update_popup_position(popup):
    try:
        x, y = pyautogui.position()
        popup.geometry(f"+{x + 15}+{y + 15}")
        popup.after(50, lambda: update_popup_position(popup))  # schedule safe updates
    except tk.TclError:
        pass

def show_popup(answer):
    popup_queue.put(answer)

def popup_manager():
    global root
    root = tk.Tk()
    root.withdraw()
    current_popup = None

    while not stop_event.is_set():
        try:
            answer = popup_queue.get(timeout=0.1)
            if current_popup:
                current_popup.destroy()

            popup, label = create_popup()
            label.config(text=answer)
            current_popup = popup

            # Start following cursor in main thread
            update_popup_position(popup)

            popup.after(5000, popup.destroy)  # auto-close after 5s

        except queue.Empty:
            pass

        try:
            root.update()
        except tk.TclError:
            break

    if current_popup:
        current_popup.destroy()
    root.destroy()

# -------------------
# Mouse listener for right-drag
# -------------------
def on_click(x, y, button, pressed):
    global start_pos, end_pos
    if button == mouse.Button.right:
        if pressed:
            start_pos = (x, y)
        else:
            end_pos = (x, y)
            threading.Thread(target=process_selection, args=(start_pos, end_pos), daemon=True).start()

def process_selection(start, end):
    if not start or not end:
        show_popup("Selection invalid.")
        return

    left = min(start[0], end[0])
    top = min(start[1], end[1])
    width = abs(end[0] - start[0])
    height = abs(end[1] - start[1])
    if width == 0 or height == 0:
        show_popup("Selection too small.")
        return

    # Show loading popup immediately
    show_popup("Loading...")

    text = extract_text_from_region(left, top, width, height)
    if text:
        answer = ask_gpt(text)
        show_popup(answer)
    else:
        show_popup("No text detected.")

# -------------------
# Main
# -------------------
def main():
    threading.Thread(target=popup_manager, daemon=True).start()
    mouse_listener = mouse.Listener(on_click=on_click)
    mouse_listener.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        stop_event.set()
        mouse_listener.stop()

if __name__ == "__main__":
    main()
