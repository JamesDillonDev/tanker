


from .base import BaseComponent


class Paragraph(BaseComponent):
    def setColor(self, new_color):
        self._color = new_color
        self.trigger_update()

    def setBackground(self, new_bg):
        self._background = new_bg
        self.trigger_update()
    def setText(self, new_text):
        self._text = new_text
        self.trigger_update()
    """A paragraph component."""
    def __init__(self, parent, text, width=None, height=None, color=None, background=None):
        super().__init__(parent, width=width, height=height)
        self._text = text
        self._color = color
        self._background = background

    def render(self):
        """
        Render the paragraph as HTML with styling and JS for live Socket.IO updates.
        """
        if not self.visible:
            return ""
        text = self._text
        background = self._background
        color = self._color
        extra = ""
        if background:
            extra += f'background-color: {background}; '
        if color:
            extra += f'color: {color}; '
        style = self.get_style(extra)
        # Ensure a unique id for live updates
        if not hasattr(self, '_uid'):
            import uuid
            self._uid = f"comp_{uuid.uuid4().hex}"
        return f'<p id="{self._uid}" class="rf-paragraph" style="{style}">{text}</p>'
