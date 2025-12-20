
![Tanker Logo](static/tanker-logo.png)

A lightweight Python + Flask project for building dynamic, component-based web apps. The core library is called **tanker**.

## Features
- Component-based UI: Button, Entry, Header, Paragraph, Table, and more
- Dynamic HTML rendering with Python
- Live updates and interactive input fields
- Customizable layouts: vertical stack (pack) and grid
- Session-based variables (see `vars` module)
- Easy integration with Flask

---

## Quick Start

```python
from tanker import Tanker, Button, Header

app = Tanker(__name__)
Header(app, text="Hello Tanker!").pack()
Button(app, label="Click Me", onClick=lambda: print("Clicked!")).pack()
app.run()
```

## Documentation
- See `tanker/components/VARS_DOCS.md` for the vars module and session variables
- See `examples/` for full app demos

## License
See `LICENSE` for details.
