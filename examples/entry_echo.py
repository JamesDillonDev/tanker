# Allow running from examples/ by adjusting sys.path
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Entry Echo Example for Tanker
from tanker import Tanker, Header, Entry, Button

app = Tanker(__name__)
app.setTitle("Entry Echo Example")

Header(app, text="Entry Echo", level=1).grid(row=0, column=0, padx=8, pady=8)

entry = Entry(app, placeholder="Type something...")
entry.grid(row=1, column=0, padx=8, pady=8)

def echo():
    print("Entry value:", entry.getValue())

Button(app, label="Echo Entry", onClick=echo, width=140, height=40).grid(row=2, column=0, padx=8, pady=8)

if __name__ == "__main__":
    app.start()
