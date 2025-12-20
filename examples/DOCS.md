# Tanker Component Library Documentation

This guide provides examples and explanations for every component in the Tanker library, including usage, layout, routing, and best practices. All examples are in Python, as used in a Flask-like Tanker app.

---

## Table of Contents
- [App Setup](#app-setup)
- [Layout & Routing](#layout--routing)
- [Core Components](#core-components)
  - [Header](#header)
  - [Paragraph](#paragraph)
  - [Button](#button)
  - [Entry](#entry)
  - [Toggle](#toggle)
  - [Checkbox](#checkbox)
  - [Switch](#switch)
  - [Dropdown](#dropdown)
  - [Table](#table)
  - [Image](#image)
  - [Hyperlink](#hyperlink)
  - [Model (Modal/Popup)](#model-modalpopup)
  - [Redirect](#redirect)
- [Layout Components](#layout-components)
  - [Tanker](#tanker)
  - [Body](#body)
  - [Footer](#footer)
  - [Nav](#nav)
  - [HeaderBar](#headerbar)
- [Custom Layouts & Routing](#custom-layouts--routing)
- [Full Example](#full-example)

---

## App Setup
```python
from tanker import Tanker

app = Tanker(__name__)
app.setTitle("My App Title")
app.background("#f0f4f8")
```

---

## Layout & Routing
Tanker uses layout areas and route-based bodies:
- **HeaderBar, Nav, Footer**: Persistent layout areas.
- **Body**: Main content area, one per route.

```python
from tanker import Body, HeaderBar, Nav, Footer

headerbar = HeaderBar(app)
nav = Nav(app)
footer = Footer(app)

body_home = Body(app, route="/")
body_about = Body(app, route="/about")
```

---


## Per-Session (User) Variables

Tanker supports per-user/session variables for any component property using `IntVar`, `StringVar`, and `DictVar`.

### Usage
```python
from tanker import IntVar, StringVar, DictVar

# Create per-session variables (each user/browser gets their own value)
user_counter = IntVar("user_counter", default=0)
user_name = StringVar("user_name", default="Guest")
user_dict = DictVar("user_dict", default={})

# Use them in any component property:
Entry(parent, value=user_name, placeholder="Type your name...")
Button(parent, label=user_counter, onClick=lambda: user_counter.set(user_counter.get() + 1))
Checkbox(parent, initial=user_dict.get().get("accepted_terms", False), on_toggle=lambda state: user_dict.set({**user_dict.get(), "accepted_terms": state}))
```

You can mix global and per-session state in your app. All `SessionVar` types are stored per user session (using Flask's session).

---

## Core Components

### Header
```python
from tanker import Header
Header(parent, text="Title", level=1, color="#fff", background="#222")
```
- `level`: 1-6 (like HTML h1-h6)
- `parent`: Any layout or modal

### Paragraph
```python
from tanker import Paragraph
Paragraph(parent, text="Some text", width=300, color="#333")
```

### Button
```python
from tanker import Button
Button(parent, label="Click Me", onClick=callback, color="#fff", background="#1976d2")
```
- `onClick`: Function or `Redirect(route)`

### Entry
```python
from tanker import Entry
entry = Entry(parent, placeholder="Type here", width=200)
value = entry.getValue()
entry.setValue("New value")
```

### Toggle
```python
from tanker import Toggle
Toggle(parent, label_on="On", label_off="Off", show_state=True, initial=False)
```

### Checkbox
```python
from tanker import Checkbox
Checkbox(parent, label="Accept", on_toggle=callback, initial=False)
```

### Switch
```python
from tanker.components.switch import Switch
Switch(parent, label_on="Yes", label_off="No", show_state=True, initial=True)
```

### Dropdown
```python
from tanker import Dropdown
Dropdown(parent, options=["A", "B"], value="A", onChange=callback, multi=False)
```
- `multi=True` for multi-select

### Table
```python
from tanker import Table
table = Table(parent, data=[["Name", "Age"], ["Alice", 30]], width=400)
table.add_row(["Bob", 25])
table.remove_row(1)
rows = table.get_rows()
```

### Image
```python
from tanker import Image
Image(parent, src="url.png", alt="desc", width=100, height=100)
```

### Hyperlink
```python
from tanker import Hyperlink
Hyperlink(parent, text="Google", href="https://google.com", color="#1976d2")
```

### Model (Modal/Popup)
```python
from tanker.components.model import Model
modal = Model(app)
Header(modal, text="Modal Title").grid(row=0, column=0, columnspan=2, padx=8, pady=8)
Button(modal, label="Close", onClick=modal.hide).grid(row=1, column=0, columnspan=2, padx=8, pady=8)
modal.open()  # Show
modal.hide()  # Hide
```

### Redirect
```python
from tanker import Redirect
Button(parent, label="Go Home", onClick=Redirect("/"))
```

---

## Layout Components

### Tanker
The main app object. Handles routing, layout, and app-wide settings.

### Body
Defines a page for a specific route.
```python
body_home = Body(app, route="/")
body_about = Body(app, route="/about")
```

### Footer, Nav, HeaderBar
Persistent layout areas. Add components to them as you would with any parent.

---

## Custom Layouts & Routing
- Each `Body` is shown for its route.
- Use `Redirect(route)` in buttons to navigate.
- Layout areas (HeaderBar, Nav, Footer) are always visible.

---

## Full Example
```python
from tanker import Tanker, Header, Paragraph, Button, Entry, Toggle, Checkbox, Body, Footer, Nav, HeaderBar, Image, Redirect, Dropdown, Table
from tanker.components.model import Model

app = Tanker(__name__)
app.setTitle("Demo App")

headerbar = HeaderBar(app)
nav = Nav(app)
footer = Footer(app)

body_home = Body(app, route="/")
body_about = Body(app, route="/about")

Header(headerbar, text="Demo App", level=1)
Button(nav, label="Home", onClick=Redirect("/"))
Button(nav, label="About", onClick=Redirect("/about"))

Header(body_home, text="Welcome!")
Paragraph(body_home, text="This is the home page.")

modal = Model(app)
Header(modal, text="Modal Example").grid(row=0, column=0, columnspan=2, padx=8, pady=8)
Button(modal, label="Close", onClick=modal.hide).grid(row=1, column=0, columnspan=2, padx=8, pady=8)
Button(body_home, label="Open Modal", onClick=modal.open)

if __name__ == "__main__":
    app.start()
```

---

## Tips
- Use `.grid()` to position components.
- Use `onClick`, `on_toggle`, `onChange` for interactivity.
- Use `Model` for popups/modals.
- Use `Redirect(route)` for navigation.
- Each `Body` is a separate page (route).

---

For more advanced usage, see the example apps in `main.py` and `james.py`.
