import sys
print("Checking imports...")
try:
    import pytesseract
    print("pytesseract imported")
    import PIL
    print("PIL imported")
    import requests
    print("requests imported")
    import tkinter
    print("tkinter imported")
    import pynput
    print("pynput imported")
    import pyautogui
    print("pyautogui imported")
    print("All imports successful!")
except Exception as e:
    print(f"Error during import: {e}")
    sys.exit(1)

print("Testing tkinter...")
try:
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()
    print("tkinter initialized")
    root.destroy()
except Exception as e:
    print(f"tkinter failed: {e}")

print("Testing pyautogui...")
try:
    import pyautogui
    print(f"Screen size: {pyautogui.size()}")
except Exception as e:
    print(f"pyautogui failed: {e}")

print("Testing pynput...")
try:
    from pynput import mouse
    with mouse.Listener(on_click=lambda x, y, button, pressed: None) as listener:
        print("pynput listener started")
        listener.stop()
except Exception as e:
    print(f"pynput failed: {e}")

print("Diagnostic complete!")
