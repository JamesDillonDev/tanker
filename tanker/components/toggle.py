from .base import BaseComponent

class Toggle(BaseComponent):
    """A switch that toggles its state and sends updates to Python, using Switch logic."""
    def __init__(self, parent, label_on="ON", label_off="OFF", initial=False, width=None, height=None, show_state=False, color="#007bff", background=None, on_toggle=None):
        super().__init__(parent, width=width, height=height)
        self.label_on = label_on
        self.label_off = label_off
        self.show_state = show_state
        self.state = initial
        self._color = color
        self._background = background

    def render(self):
        if not self.visible:
            return ""
        background = self._background
        color = self._color
        extra = ""
        if background:
            extra += f'background-color: {background}; '
        if color:
            extra += f'color: {color}; '
        style = self.get_style(extra)
        label = self.label_on if self.state else self.label_off
        return f'<button class="rf-toggle" style="{style}">{label}</button>'
