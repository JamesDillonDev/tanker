from .base import BaseComponent

import hashlib


def ModelOpen(model=None):
    def open():
        return "window.openModelModal()"
    return open

def ModelClose(model=None):
    def close():
        if model:
            model.hide()
    return close

class Model(BaseComponent):
    def open(self):
        self.visible = True
        # Emit only modal inner content to all clients
        if hasattr(self.app, 'socketio'):
            inner = ''.join([comp.render() for comp in self.components])
            self.app.socketio.emit('modal', {'show': True, 'content': inner})
        # Also ensure modal stays visible for next page render
        self.app.model = self
    def __init__(self, app, **kwargs):
        super().__init__(app, **kwargs)
        self.app = app
        self.components = []
        self.visible = False
        app.model = self  # Register globally for popup rendering

    def add(self, component):
        self.components.append(component)

    def show(self):
        self.visible = True

    def hide(self):
        self.visible = False

    def render(self):
        modal_style = (
            'position:fixed;top:0;left:0;width:100vw;height:100vh;'
            'background:rgba(0,0,0,0.4);z-index:9999;display:flex;align-items:center;justify-content:center;'
        )
        content_style = (
            'background:#fff;padding:32px;border-radius:12px;box-shadow:0 2px 16px rgba(0,0,0,0.2);min-width:320px;max-width:90vw;'
        )
        display = 'flex' if self.visible else 'none'
        inner = ''.join([comp.render() for comp in self.components])
        # Always render the modal container, and if visible, force display:flex
        return f'<div id="model-modal" style="{modal_style}display:{display};"><div id="model-content" style="{content_style}">{inner}</div></div>'

    def make_reload_button(self, parent, label, action, color=None, background=None, width=None, height=None):
        if action == 'open':
            onClick = ModelOpen(self)
        elif action == 'close':
            onClick = ModelClose(self)
        else:
            onClick = None
        from .button import Button
        return Button(parent, label=label, onClick=onClick, color=color, background=background, width=width, height=height)
