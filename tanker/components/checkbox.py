from .base import BaseComponent

class Checkbox(BaseComponent):
    """A checkbox that syncs its state with Python, using Switch logic."""
    def __init__(self, parent, label="", initial=False, width=None, height=None, color="#007bff", background=None, on_toggle=None):
        super().__init__(parent, width=width, height=height)
        self._label = label
        self.state = initial
        self.on_toggle = on_toggle
        self._color = color
        self._background = background

    def render(self):
        if not self.visible:
            return ""
        label = self._label
        background = self._background
        color = self._color
        extra = ""
        if background:
            extra += f'background-color: {background}; '
        if color:
            extra += f'color: {color}; '
        style = self.get_style(extra)
        checked = 'checked' if self.state else ''
        return f'<label style="{style}"><input type="checkbox" {checked} onchange="this.checked ? this.setAttribute(\'checked\', true) : this.removeAttribute(\'checked\');"> {label}</label>'
