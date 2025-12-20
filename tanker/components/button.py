
import hashlib

from .base import BaseComponent
from .vars import UserVarMixin




class _Redirect:
    def __init__(self, route):
        self.route = route

def Redirect(route_or_body):
    # Allow passing a Body object or a route string
    if hasattr(route_or_body, 'route'):
        return _Redirect(route_or_body.route)
    return _Redirect(route_or_body)

class Button(UserVarMixin, BaseComponent):
    """A clickable button component."""
    def __init__(self, parent, label, onClick=None, color=None, background=None, width=None, height=None):
        super().__init__(parent, width=width, height=height)
        self._label = label
        self.onClick = onClick
        self._color = color
        self._background = background
        self.route = None
        self.is_redirect = False
        if onClick:
            if isinstance(onClick, str):
                pass
            elif isinstance(onClick, _Redirect):
                self.is_redirect = True
                self.route = onClick.route
            else:
                hash_id = hashlib.md5((str(label) + str(id(onClick))).encode()).hexdigest()[:8]
                self.route = f'/button_{hash_id}'
                self._route_parent.add_button_route(self.route, onClick)

    def render(self):
        """Render the button as HTML."""
        if not self.visible:
            return ""
        label = self._resolve(self._label)
        extra = ""
        background = self._resolve(self._background)
        color = self._resolve(self._color)
        if background:
            extra += f'background-color: {background}; '
        if color:
            extra += f'color: {color}; '
        style = self.get_style(extra)
        btn_class = 'rf-btn'
        if isinstance(self.onClick, str):
            return f'<button class="{btn_class}" style="{style}" onclick="{self.onClick}">{label}</button>'
        if self.route:
            if self.is_redirect:
                return f'<button class="{btn_class}" style="{style}" onclick="window.location.href=\'{self.route}\';">{label}</button>'
            js = "fetch('" + self.route + "', {method: 'PUT'}).then(r => r.ok && console.log('Button clicked!'))"
            return f'<button class="{btn_class}" style="{style}" onclick="{js}">{label}</button>'
        return f'<button class="{btn_class}" style="{style}">{self.label}</button>'
