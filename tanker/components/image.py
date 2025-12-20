
from .base import BaseComponent
from .vars import UserVarMixin



class Image(UserVarMixin, BaseComponent):
    """A component for displaying an image from any path or URL."""
    def __init__(self, parent, src: str, alt: str = "", width: int = None, height: int = None):
        super().__init__(parent, width=width, height=height)
        self._src = src  # Can be a filename, relative path, absolute path, or URL
        self._alt = alt

    def render(self) -> str:
        style = self.get_style()
        style_attr = f' style="{style}"' if style else ''
        src = self._resolve(self._src)
        alt = self._resolve(self._alt)
        return f'<img src="{src}" alt="{alt}"{style_attr}/>'
