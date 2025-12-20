
class LayoutArea:
    def __init__(self, app, name):
        self.app = app  # Reference to FlaskNative
        self.name = name
        self.components = []
        
    def add_component(self, component):
        self.components.append(component)

    def add_packed(self, component):
        # For now, treat packed as just adding to components
        self.components.append(component)

    def add_grid(self, component, row, column, columnspan=1, rowspan=1):
        # Store grid info in component for layout rendering
        if not hasattr(component, 'grid_info') or component.grid_info is None:
            component.grid_info = {}
        component.grid_info.update({
            'row': row,
            'column': column,
            'columnspan': columnspan,
            'rowspan': rowspan
        })
        self.components.append(component)
        
    def render(self):
        style = f' style="background:{self._background};"' if hasattr(self, '_background') and self._background else ''
        html = f'<div{style}>'
        # Basic grid rendering: wrap each row in a div, use inline-block for columns
        grid_map = {}
        for comp in self.components:
            info = getattr(comp, 'grid_info', None)
            if info:
                row = info.get('row', 0)
                grid_map.setdefault(row, []).append((info.get('column', 0), info.get('columnspan', 1), comp))
            else:
                html += comp.render()
        for row in sorted(grid_map.keys()):
            html += '<div style="display:flex;">'
            for col, colsp, comp in sorted(grid_map[row], key=lambda x: x[0]):
                flex = f'flex:{colsp};' if colsp > 1 else ''
                html += f'<div style="display:inline-block;{flex}">{comp.render()}</div>'
            html += '</div>'
        html += '</div>'
        return html
    
    # Forward route-related calls to app
    def add_entry_route(self, *args, **kwargs):
        return self.app.add_entry_route(*args, **kwargs)
    def add_switch_route(self, *args, **kwargs):
        return self.app.add_switch_route(*args, **kwargs)
    def add_button_route(self, *args, **kwargs):
        return self.app.add_button_route(*args, **kwargs)


class Body(LayoutArea):
    def __init__(self, app, route='/'):
        super().__init__(app, f'body_{route}')
        self.route = route
        app.register_body(self, route)

    def render_page(self):
        # Render a full page with headerbar, nav, body, modal, and footer
        style = f' style="background:{self._background};"' if hasattr(self, '_background') and self._background else ''
        html = [
            f'<!DOCTYPE html>',
            f'<html>',
            f'<head>',
            f'  <title>{self.app.title}</title>',
            f'  <link rel="stylesheet" href="/static/css/button.css">',
            f'  <link rel="stylesheet" href="/static/css/header.css">',
            f'  <link rel="stylesheet" href="/static/css/paragraph.css">',
            f'  <link rel="stylesheet" href="/static/css/entry.css">',
            f'  <link rel="stylesheet" href="/static/css/toggle.css">',
            f'  <link rel="stylesheet" href="/static/css/checkbox.css">',
            f'  <link rel="stylesheet" href="/static/css/layout.css">',
            f'  <link rel="stylesheet" href="/static/css/modal.css">',
            f'  <script src="https://cdn.socket.io/4.5.4/socket.io.min.js"></script>',
            f'</head>',
            f'<body{style}>'
        ]
        if self.app.headerbar:
            html.append(f'<div id="headerbar">{self.app.headerbar.render()}</div>')
        if self.app.nav:
            html.append(f'<nav id="nav">{self.app.nav.render()}</nav>')
        html.append(f'<main id="body">{self.render()}</main>')
        # Inject modal rendering if app.model exists
        if hasattr(self.app, "model") and self.app.model:
            html.append(self.app.model.render())
        if self.app.footer:
            html.append(f'<footer id="footer">{self.app.footer.render()}</footer>')
        html.append('''<script>
        document.addEventListener('DOMContentLoaded', function() {
            var socket = io();
            var modal = document.getElementById('model-modal');
            var modalBox = document.getElementById('model-content-box');
            var iframeContainer = document.getElementById('model-iframe-container');
            var closeBtn = document.getElementById('modal-close-btn');
            function showModal(content) {
                if (iframeContainer) {
                    iframeContainer.innerHTML = content;
                }
                if (modal) {
                    modal.style.display = 'flex';
                }
            }
            function hideModal() {
                if (modal) {
                    modal.style.display = 'none';
                }
                if (iframeContainer) {
                    iframeContainer.innerHTML = '';
                }
            }
            if (closeBtn) {
                closeBtn.onclick = hideModal;
            }
            socket.on('show_modal', function(data) {
                showModal(data.html);
            });
            socket.on('hide_modal', function() {
                hideModal();
            });
            socket.on('modal', function(data) {
                if (data.show) {
                    showModal(data.content);
                } else {
                    hideModal();
                }
            });
        });
        </script>''')
        html.append('</body></html>')
        return '\n'.join(html)

class Footer(LayoutArea):
    def __init__(self, app):
        super().__init__(app, 'footer')
        app.footer = self

class Nav(LayoutArea):
    def __init__(self, app):
        super().__init__(app, 'nav')
        app.nav = self

class HeaderBar(LayoutArea):
    def __init__(self, app):
        super().__init__(app, 'headerbar')
        app.headerbar = self
