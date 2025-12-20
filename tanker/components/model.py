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
    def __init__(self, app, **kwargs):
        super().__init__(app, **kwargs)
        self.app = app
        self.components = []
        self.grid_components = []
        self.packed_components = []
        self.visible = False
        # Generate a unique hash for this model instance for the route
        self.hash = hashlib.md5(str(id(self)).encode()).hexdigest()[:8]
        # Register this modal in the per-session modal store
        from flask import session, request
        import tanker.tanker as tanker_mod
        sid = None
        try:
            sid = session.get('sid')
        except Exception:
            pass
        if not sid:
            try:
                sid = request.cookies.get('session')
            except Exception:
                pass
        if not sid:
            import random
            sid = str(random.randint(100000, 999999))
        with tanker_mod._modal_lock:
            tanker_mod._modal_store[sid] = self
        # Register a route for this model's content
        route = f"/model_{self.hash}"
        def model_content():
            return self.render_contents()
        # Avoid duplicate route registration
        if not hasattr(app, '_model_routes'):
            app._model_routes = set()
        if route not in app._model_routes:
            app.add_url_rule(route, f"model_{self.hash}", model_content)
            app._model_routes.add(route)
        print(f"[DEBUG] Model initialized with route: {route}")

    def add_packed(self, component):
        self.packed_components.append(component)
        self.components.append(component)

    def add_grid(self, component, row, column, columnspan=1, rowspan=1):
        if not hasattr(component, 'grid_info') or component.grid_info is None:
            component.grid_info = {}
        component.grid_info.update({
            'row': row,
            'column': column,
            'columnspan': columnspan,
            'rowspan': rowspan
        })
        self.grid_components.append(component)
        self.components.append(component)

    def render_contents(self):
        """Render only the inner contents of the modal (for iframe), including CSS links."""
        css_links = '''
        <link rel="stylesheet" href="/static/css/button.css">
        <link rel="stylesheet" href="/static/css/header.css">
        <link rel="stylesheet" href="/static/css/paragraph.css">
        <link rel="stylesheet" href="/static/css/entry.css">
        <link rel="stylesheet" href="/static/css/toggle.css">
        <link rel="stylesheet" href="/static/css/checkbox.css">
        <link rel="stylesheet" href="/static/css/modal.css">
        <link rel="stylesheet" href="/static/css/layout.css">
        '''
        # Render grid layout if any grid components, else packed, else flat
        if self.grid_components:
            # Render grid layout similar to LayoutArea
            grid_map = {}
            for comp in self.grid_components:
                info = getattr(comp, 'grid_info', None)
                if info:
                    row = info.get('row', 0)
                    grid_map.setdefault(row, []).append((info.get('column', 0), info.get('columnspan', 1), comp))
            html = ''
            for row in sorted(grid_map.keys()):
                html += '<div style="display:flex;">'
                for col, colsp, comp in sorted(grid_map[row], key=lambda x: x[0]):
                    flex = f'flex:{colsp};' if colsp > 1 else ''
                    html += f'<div style="display:inline-block;{flex}">{comp.render()}</div>'
                html += '</div>'
            return f'<html><head>{css_links}</head><body style="background:#fff;border-radius:12px;">' + html + '</body></html>'
        elif self.packed_components:
            html = ''.join([comp.render() for comp in self.packed_components])
            return f'<html><head>{css_links}</head><body style="background:#fff;border-radius:12px;">' + html + '</body></html>'
        else:
            html = ''.join([comp.render() for comp in self.components])
            return f'<html><head>{css_links}</head><body style="background:#fff;border-radius:12px;">' + html + '</body></html>'

    def add(self, component):
        self.components.append(component)

    def open(self):
        self.visible = True
        # Register this modal in the per-session modal store again (in case sid changed)
        from flask import session, request
        import tanker.tanker as tanker_mod
        sid = None
        try:
            sid = session.get('sid')
        except Exception:
            pass
        if not sid:
            try:
                sid = request.cookies.get('session')
            except Exception:
                pass
        if not sid:
            import random
            sid = str(random.randint(100000, 999999))
        with tanker_mod._modal_lock:
            tanker_mod._modal_store[sid] = self
        if hasattr(self.app, 'socketio'):
            iframe = f'<iframe src="/model_{self.hash}"></iframe>'
            self.app.socketio.emit('modal', {'show': True, 'content': iframe}, room=sid)

    def hide(self):
        self.visible = False
        from flask import session, request
        import tanker.tanker as tanker_mod
        sid = None
        try:
            sid = session.get('sid')
        except Exception:
            pass
        if not sid:
            try:
                sid = request.cookies.get('session')
            except Exception:
                pass
        if not sid:
            import random
            sid = str(random.randint(100000, 999999))
        with tanker_mod._modal_lock:
            tanker_mod._modal_store[sid] = self
        if hasattr(self.app, 'socketio'):
            self.app.socketio.emit('hide_modal', room=sid)

    def render(self):
        # Add a close button (black X) in the top right corner
        close_btn = (
            '<button class="rf-modal-close" onclick="document.getElementById(\'model-modal\').style.display=\'none\'" aria-label="Close">'
            '<span style="font-size:1.5rem;font-weight:bold;">&times;</span>'
            '</button>'
        )
        return (
            f'<div id="model-modal" class="rf-modal-overlay">'
            f'  <div id="model-content-box" class="rf-modal-box">'
            f'    {close_btn}'
            f'      <iframe src="/model_{self.hash}" class="rf-modal-iframe"></iframe>'
            f'  </div>'
            f'</div>'
        )