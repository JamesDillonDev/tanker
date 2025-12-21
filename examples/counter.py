# Allow running from examples/ by adjusting sys.path
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Counter Example for Tanker
from tanker import Tanker, Header, Button, Body, HeaderBar, Entry

app = Tanker(__name__)
app.setTitle("Counter Example")

header = HeaderBar(app)
header._background = "#22223b"

title = Header(header, text="Counter App", level=1, width=400, height=60, color="#fff", background="#22223b")
title.grid(row=0, column=0, padx=8, pady=8) 

body = Body(app, route="/")

counter = {'value': 0}
entry = Entry(body, value=str(counter['value']), width=240)
entry.grid(row=1, column=0, padx=8, pady=8)

def increment():
    counter['value'] += 1
    entry.setValue(str(counter['value']))
    print("Counter incremented to:", counter['value'])

Button(body, label="Increment", onClick=increment, width=120, height=40, background="#0e8acc").grid(row=2, column=0, padx=8, pady=8)

def deincrement():
    counter['value'] -= 1
    entry.setValue(str(counter['value']))
    print("Counter deincremented to:", counter['value'])

Button(body, label="Deincrement", onClick=deincrement, width=120, height=40, background="#25ac42").grid(row=2, column=1, padx=8, pady=8)

if __name__ == "__main__":
    app.start()
