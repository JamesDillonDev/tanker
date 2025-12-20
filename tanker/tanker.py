
from flask import Flask, redirect, request, send_from_directory, session
import os
from flask_socketio import SocketIO


import threading

# Global dict for per-session modals (thread-safe)
_modal_store = {}
_modal_lock = threading.Lock()

class Tanker(Flask):
    """A Flask app with simple component-based layout (pack/grid) and routes for UI events."""
    
    def start(self, host='0.0.0.0', port=5000, **kwargs):
        """Start the Flask-SocketIO server with sensible defaults."""
        self.socketio.run(self, host=host, port=port, **kwargs)

    def add_modal_route(self):
        @self.route('/modal-content')
        def modal_content():
            sid = session.get('sid') or request.cookies.get('session')
            with _modal_lock:
                modal = _modal_store.get(sid)
            if modal:
                return modal.render()
            return ''
        _ = modal_content
        @self.socketio.on('show_modal')
        def handle_show_modal(data=None):
            print("[Modal] Received show_modal from client")
            sid = request.sid
            with _modal_lock:
                modal = _modal_store.get(sid)
            if modal:
                modal.visible = True
                html = None
                if data and isinstance(data, dict):
                    html = data.get('html')
                if html is None:
                    html = ''.join([comp.render() for comp in modal.components])
                self.socketio.emit('modal', {'show': True, 'content': html}, room=sid)
        @self.socketio.on('hide_modal')
        def handle_hide_modal():
            print("[Modal] Received hide_modal from client")
            sid = request.sid
            with _modal_lock:
                modal = _modal_store.get(sid)
            if modal:
                modal.visible = False
            self.socketio.emit('modal', {'show': False, 'content': ''}, room=sid)

    def add_select_route(self, route, dropdown):
        """Add a route to update dropdown value via PUT."""
        def handler():
            data = request.get_json(force=True)
            dropdown.selected = data.get('value', dropdown.selected)
            if hasattr(dropdown, 'onChange') and dropdown.onChange:
                dropdown.onChange(dropdown.selected)
            return '', 204
        self.add_url_rule(route, route, handler, methods=['PUT'])

    def add_static_routes(self):
        static_dir = os.path.join(os.path.dirname(__file__), 'static')
        @self.route('/static/css/<path:filename>')
        def static_css(filename):
            return send_from_directory(os.path.join(static_dir, 'css'), filename)

    def setTitle(self, title):
        """Set the browser tab title."""
        self.title = title
        return self
    

    def __init__(self, import_name, title="React Flask App"):
        super().__init__(import_name)
        import secrets
        self.secret_key = os.environ.get("TANKER_SECRET_KEY") or secrets.token_hex(32)
        self.title = title
        self._background = None
        self.components = []
        self.packed = []
        self.grid = {}
        self.bodies = {}  # route -> Body
        self.footer = None
        self.nav = None
        self.headerbar = None
        self.add_static_routes()
        self.socketio = SocketIO(self)
        self.add_modal_route()
        @self.socketio.on('show_modal_request')
        def handle_show_modal():
            print("[Modal] Received show_modal_request from client")
            if hasattr(self, 'model') and self.model:
                self.model.visible = True
                print("[Modal] Emitting show_modal event to client")
                self.socketio.emit('modal', {'show': True, 'content': self.model.render()})

        @self.socketio.on('hide_modal_request')
        def handle_hide_modal():
            print("[Modal] Received hide_modal_request from client")
            if hasattr(self, 'model') and self.model:
                self.model.visible = False
                print("[Modal] Emitting hide_modal event to client")
                self.socketio.emit('modal', {'show': False, 'content': ''})

    def register_body(self, body, route):
        self.bodies[route] = body
        self.add_url_rule(route, f'body_{route}', lambda: body.render_page())

    def title(self, value):
        """Set the browser tab title."""
        self.title = value
        return self

    def background(self, color):
        """Set the background color of the site."""
        self._background = color
        return self

    def add_component(self, component, area=None):
        """Register a component for value updates, optionally to a layout area."""
        if area is None:
            self.components.append(component)
        else:
            # Support multiple bodies by area name
            if area.startswith('body_') and area in self.bodies:
                self.bodies[area].add_component(component)
            elif hasattr(self, area) and getattr(self, area):
                getattr(self, area).add_component(component)
            else:
                self.components.append(component)

    def add_packed(self, component):
        """Add a component to packed layout."""
        if self.grid:
            raise Exception("Cannot use pack when grid layout is already in use.")
        self.packed.append(component)

    def add_grid(self, component, row, column, columnspan=1, rowspan=1):
        """Add a component to grid layout, supporting columnspan and rowspan."""
        if self.packed:
            raise Exception("Cannot use grid when pack layout is already in use.")
        if not hasattr(component, 'grid_info') or component.grid_info is None:
            component.grid_info = {}
        component.grid_info.update({
            'row': row,
            'column': column,
            'columnspan': columnspan,
            'rowspan': rowspan
        })
        self.grid.setdefault(row, {})[column] = component

    def add_entry_route(self, route, entry):
        """Add a route to update entry value via PUT."""
        def handler():
            data = request.get_json(force=True)
            entry.value = data.get('value', '')
            return '', 204
        self.add_url_rule(route, route, handler, methods=['PUT'])
        

    def add_switch_route(self, route, switch):
        """Add a route to update switch state via PUT (for Switch, Checkbox, Toggle)."""
        def handler():
            data = request.get_json(force=True)
            switch.state = bool(data.get('state', False))
            if hasattr(switch, 'on_toggle') and switch.on_toggle:
                switch.on_toggle(switch.state)
            return '', 204
        self.add_url_rule(route, route, handler, methods=['PUT'])
    
    def add_button_route(self, route, func):
        """Add a route for button click (PUT)."""
        def handler():
            if request.method == 'PUT':
                func()
                return '', 204
            # fallback for GET (optional, can remove if not needed)
            for comp in self.components:
                if hasattr(comp, 'name') and comp.name.startswith('entry_'):
                    entry_value = request.args.get(comp.name) or request.form.get(comp.name, "")
                    if entry_value:
                        comp.value = entry_value
            func()
            return redirect('/')
        self.add_url_rule(route, route, handler, methods=['PUT', 'GET'])
        
    def home(self):
        """Render the home page with layout areas if present, using sticky header/nav/footer."""
        style = f' style="background:{self._background};"' if self._background else ''
        html = (
            f'<html><head><title>{self.title}</title>'
            '<link rel="stylesheet" href="/static/css/button.css">'
            '<link rel="stylesheet" href="/static/css/header.css">'
            '<link rel="stylesheet" href="/static/css/paragraph.css">'
            '<link rel="stylesheet" href="/static/css/model.css">'
            '<link rel="stylesheet" href="/static/css/entry.css">'
            '<script>'
            'window.modelSocket.on("connect", function(){{console.log("[Modal] Socket connected");}});'
            'window.modelSocket.on("disconnect", function(){{console.log("[Modal] Socket disconnected");}});'
            'window.openModelModal = function(){{ console.log("[Modal] Button pressed"); window.modelSocket.emit("show_modal_request"); }};'
            'document.addEventListener("DOMContentLoaded", function(){{'
            '  var modal = document.getElementById("model-modal");'
            '  var contentDiv = document.getElementById("model-content");'
            '  /* Add test button for diagnostics */'
            '  var testBtn = document.createElement("button");'
            '  testBtn.innerText = "Test Modal";'
            '  testBtn.style.position = "fixed";'
            '  testBtn.style.top = "16px";'
            '  testBtn.style.right = "16px";'
            '  testBtn.style.zIndex = "10000";'
            '  testBtn.onclick = function(){{ window.openModelModal(); }};'
            '  document.body.appendChild(testBtn);'
            '  window.modelSocket.on("modal", function(data){{'
            '    console.log("[Modal] Received modal event:", data);'
            '    if (modal && contentDiv) {{'
            '      modal.style.display = data.show ? "flex" : "none";'
            '      contentDiv.innerHTML = data.content || "";'
            '      if (data.show) {{'
            '        // Optionally, focus the iframe if present'
            '        var iframe = contentDiv.querySelector("iframe");'
            '        if (iframe) {{ iframe.focus(); }}'
            '      }}'
            '    }}'
            '  }});'
            '}});'
            '</script>'
            f'</head><body{style}>'
        )
        if self.headerbar:
            html += f'<div id="headerbar">{self.headerbar.render()}</div>'
        if self.nav:
            html += f'<nav id="nav">{self.nav.render()}</nav>'
        if self.body:
            html += f'<main id="body">{self.body.render()}</main>'
        else:
            if self.grid and self.packed:
                html += '<p style="color:red;">Error: Cannot use both pack and grid layouts at the same time.</p>'
            elif self.grid:
                html += '<table style="border-collapse:collapse;">'
                max_row = max(self.grid.keys()) if self.grid else -1
                for r in range(max_row+1):
                    html += '<tr>'
                    row_dict = self.grid.get(r, {})
                    max_col = max(row_dict.keys()) if row_dict else -1
                    for c in range(max_col+1):
                        cell = row_dict.get(c)
                        style = ''
                        if cell and getattr(cell, 'grid_info', None):
                            padx = cell.grid_info.get('padx', 0)
                            pady = cell.grid_info.get('pady', 0)
                            if padx or pady:
                                style = f'padding-left:{padx}px;padding-right:{padx}px;padding-top:{pady}px;padding-bottom:{pady}px;'
                        html += f'<td{f' style="{style}"' if style else ''}>'
                        if cell:
                            html += cell.render()
                        html += '</td>'
                    html += '</tr>'
                html += '</table>'
            else:
                for comp in self.packed:
                    html += comp.render()
        if self.footer:
            html += f'<footer id="footer">{self.footer.render()}</footer>'
        # Always inject static modal container, hidden by default, content empty
        html += '<div id="model-modal" class="rf-modal-overlay" style="display:none;"><div id="model-content-box" class="rf-modal-box"><div id="model-content" class="rf-modal-iframe-container"></div></div></div>'
        html += '</body></html>'
        return html