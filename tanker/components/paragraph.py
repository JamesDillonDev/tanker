


from .base import BaseComponent


class Paragraph(BaseComponent):
    """A paragraph component."""
    def __init__(self, parent, text, width=None, height=None, color=None, background=None):
        super().__init__(parent, width=width, height=height)
        self._text = text
        self._color = color
        self._background = background

    def render(self):
        """
        Render the paragraph as HTML with styling.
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
        return f'<p class="rf-paragraph" style="{style}">{text}</p>'
