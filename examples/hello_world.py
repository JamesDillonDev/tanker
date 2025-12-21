# Allow running from examples/ by adjusting sys.path
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Hello World Example for Tanker
from tanker import Tanker, Header, Button

app = Tanker(__name__)
app.setTitle("Hello World Example")

Header(app, text="Hello, World!", level=1).grid(row=0, column=0, padx=8, pady=8)

Button(app, label="Click Me", onClick=lambda: print("Button clicked!"), width=120, height=40).grid(row=1, column=0, padx=8, pady=8)

if __name__ == "__main__":
    app.start()
