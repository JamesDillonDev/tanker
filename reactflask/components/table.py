
from .base import BaseComponent

import hashlib

class Table(BaseComponent):
    def __init__(self, parent, data=None, width=400, height=200, color="#263238", background="#fff", **kwargs):
        super().__init__(parent, width=width, height=height, **kwargs)
        self.data = data or []
        self.color = color
        self.background = background
        self.columns = self.data[0] if self.data else []
        self.rows = self.data[1:] if len(self.data) > 1 else []
        self._grid_args = {}
        self.name = f"table_{id(self)}"
        hash_id = hashlib.md5((self.name + str(id(self))).encode()).hexdigest()[:8]
        self.route = f"/table_{hash_id}"
        # Register websocket event if possible
        app = getattr(self.parent, 'app', None)
        if app and hasattr(app, 'socketio'):
            @app.socketio.on(f"update_table_{hash_id}")
            def handle_table_event(data):
                action = data.get('action')
                if action == 'add_row':
                    row = data.get('row')
                    if row:
                        self.add_row(row)
                elif action == 'remove_row':
                    index = data.get('index')
                    if index is not None:
                        self.remove_row(index)
                # Emit updated HTML
                app.socketio.emit(f"table_html_{hash_id}", {'html': self.render()})

    def grid(self, row, column, padx=0, pady=0, columnspan=1, rowspan=1):
        return super().grid(row=row, column=column, padx=padx, pady=pady, columnspan=columnspan, rowspan=rowspan)


    def add_row(self, row):
        if len(row) != len(self.columns):
            raise ValueError("Row length must match number of columns")
        self.rows.append(row)
        self._trigger_update()
        self._emit_update()

    def remove_row(self, index):
        """Remove a row by its index (0-based, not including header)."""
        if not (0 <= index < len(self.rows)):
            raise IndexError("Row index out of range")
        removed = self.rows.pop(index)
        self._trigger_update()
        self._emit_update()
        return removed
    def _emit_update(self):
        app = getattr(self.parent, 'app', None)
        if app and hasattr(app, 'socketio'):
            hash_id = self.route.split('_')[-1]
            app.socketio.emit(f"table_html_{hash_id}", {'html': self.render()})

    def _trigger_update(self):
        # Try to trigger a UI update if possible
        # If parent is a LayoutArea, call its app's update if available
        app = getattr(self.parent, 'app', None)
        if app and hasattr(app, 'update'):
            app.update()


    def get_column_names(self):
        return self.columns

    def get_rows(self):
        return self.rows

    def render(self):
        extra = ""
        if self.background:
            extra += f'background-color: {self.background}; '
        if self.color:
            extra += f'color: {self.color}; '
        style = self.get_style(extra)
        table_id = self.name
        hash_id = self.route.split('_')[-1]
        html = f'''<div id="{table_id}_container">
        <table id="{table_id}" style="{style} border-collapse:collapse; width:{self.width}; height:{self.height}; box-shadow:0 2px 8px #e3eaf2; font-family:sans-serif;">
            <thead style="background:#f5f5f5;">
                <tr>'''
        for col in self.columns:
            html += f'<th style="border:1px solid #b0bec5; padding:10px; font-weight:600; text-align:left;">{col}</th>'
        html += '</tr></thead>'
        html += '<tbody>'
        for row in self.rows:
            html += '<tr>'
            for cell in row:
                html += f'<td style="border:1px solid #b0bec5; padding:10px; background:#fff;">{cell}</td>'
            html += '</tr>'
        html += '</tbody></table>'
        # Inject JS for SocketIO table updates
        html += f'''
        <script src="https://cdn.socket.io/4.5.4/socket.io.min.js"></script>
        <script>
        var socket = window.reactFlaskTableSocket || io();
        window.reactFlaskTableSocket = socket;
        function updateTable_{hash_id}(action, payload) {{
            socket.emit("update_table_{hash_id}", Object.assign({{action: action}}, payload));
        }}
        socket.on("table_html_{hash_id}", function(data) {{
            var container = document.getElementById("{table_id}_container");
            if (container) container.innerHTML = data.html;
            // Fallback: reload page after update, with a short delay
            setTimeout(function() {{ location.reload(); }}, 200);
        }});no
        </script>
        '''
        html += '</div>'
        return html
