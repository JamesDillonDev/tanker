from .base import BaseComponent

class Model(BaseComponent):
    def __init__(self, app, title="Modal Title", **kwargs):
        super().__init__(app, **kwargs)
        self.app = app
        self.components = []
        self.visible = False
        self.title = title
        app.model = self  # Register globally for popup rendering

        def add(self, component):
            # Deprecated: prefer passing self as parent to components
            self.components.append(component)

    def open(self):
        self.visible = True
        self.app.model = self
        if hasattr(self.app, 'socketio'):
            self.app.socketio.emit('show_modal', {'html': ''.join([comp.render() for comp in self.components])})

    def hide(self):
        self.visible = False
        self.app.model = self
        if hasattr(self.app, 'socketio'):
            self.app.socketio.emit('hide_modal')

    def render(self):
        modal_style = (
            'position:fixed;top:0;left:0;width:100vw;height:100vh;'
            'background:rgba(0,0,0,0.4);z-index:9999;display:flex;align-items:center;justify-content:center;'
        )
        content_style = (
            'background:#fff;padding:32px 32px 24px 32px;border-radius:12px;box-shadow:0 2px 16px rgba(0,0,0,0.2);min-width:320px;max-width:90vw;position:relative;'
        )
        display = 'flex' if self.visible else 'none'
        inner = ''.join([comp.render() for comp in self.components])
        js = '''<script>window.reactflask_model_close = function() { var socket = window.reactflask_socketio || io(); socket.emit('hide_modal'); };</script>'''
        # Always render the X button in the top right
        close_btn = '<button class="reactflask-modal-close-btn" onclick="window.reactflask_model_close && window.reactflask_model_close()">&times;</button>'
        if self.title:
            title_html = f'<div style="display:flex;align-items:center;justify-content:space-between;padding-bottom:8px;padding-right:32px;">'
            title_html += f'<span style="font-size:1.3em;font-weight:600;">{self.title}</span>'
            title_html += '</div>'
            divider_html = '<hr style="border:none;border-top:1px solid #eee;margin:0 0 18px 0;">'
            header = f'{title_html}{divider_html}'
        else:
            header = ''
        # Always include the close button and modal.css link for style
        modal_css = '<link rel="stylesheet" href="/static/css/modal.css">'
        return f'<div id="model-modal" style="{modal_style}display:{display};"><div id="model-content" style="{content_style}">{modal_css}{js}{close_btn}{header}{inner}</div></div>'