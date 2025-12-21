# Simple Table Example for Tanker
from tanker import Tanker, Header, Table

app = Tanker(__name__)
app.setTitle("Simple Table Example")

Header(app, text="Simple Table", level=1).grid(row=0, column=0, padx=8, pady=8)

data = [
    ["Name", "Age", "Country"],
    ["Alice", 30, "USA"],
    ["Bob", 25, "UK"],
    ["Charlie", 35, "Canada"]
]

Table(app, data=data, width=320, height=100).grid(row=1, column=0, padx=8, pady=8)

if __name__ == "__main__":
    app.start()
