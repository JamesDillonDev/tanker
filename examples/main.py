# Allow running from examples/ by adjusting sys.path
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# ---Tanker Demo App ---
from tanker import (
    Tanker, Header, Paragraph, Button, Entry, Toggle, Checkbox, Body, Footer, Nav, HeaderBar, Image, Redirect,
    Hyperlink, Dropdown, Table
)
from tanker.components.model import Model

# --- App Setup ---
native = Tanker(__name__)
native.setTitle("Tanker Full Demo")
native.background("#f0f4f8")

# --- Layout Areas ---
headerbar = HeaderBar(native)
footer = Footer(native)
nav = Nav(native)

# --- Page Bodies ---
body_home = Body(native, route="/")
body_about = Body(native, route="/about")
body_all = Body(native, route="/all-components")
body_model = Body(native, route="/model-example")
body_contact = Body(native, route="/contact")
body_gallery = Body(native, route="/gallery")

# --- Area Backgrounds ---
headerbar._background = "#1976d2"   # Blue header
body_home._background = "#fff"      # White home body
body_about._background = "#f9f9f9"  # Light about body
footer._background = "#263238"      # Dark footer
nav._background = "#e3eaf2"         # Light nav


# --- Helper Functions ---
def add_nav_button(area, label, route, width=120, icon=None):
    btn_label = f"{icon} {label}" if icon else label
    # Use getattr to safely get _children or fallback to 0 if not present
    children_count = len(getattr(area, "_children", []))
    Button(area, label=btn_label, color="#fff", background="#34495e", width=width, height=30, onClick=Redirect(route)).grid(row=0, column=children_count, padx=15, pady=8)

def add_section_header(area, text, level=2, color="#34495e", row=0, col=0, colspan=2, pady=12):
    Header(area, text=text, level=level, width=400, color=color).grid(row=row, column=col, columnspan=colspan, padx=8, pady=pady)


# --- Shared Components ---
Header(headerbar, text='React Flask Demo', level=1, width=400, height=60, color="#fff", background="#1976d2").grid(row=0, column=0, padx=8, pady=8)
add_nav_button(nav, 'Home', "/", icon="🏠")
add_nav_button(nav, 'About', "/about", icon="ℹ️")
add_nav_button(nav, 'All Components', "/all-components", width=180, icon="🧩")
add_nav_button(nav, 'Gallery', "/gallery", width=140, icon="🖼️")
add_nav_button(nav, 'Contact', "/contact", width=140, icon="✉️")
add_nav_button(nav, 'Model Example', "/model-example", width=200, icon="🛠️")

# --- Contact Page ---
def build_contact_page():
    add_section_header(body_contact, '✉️ Contact Us', level=2, color="#34495e", row=0)
    Paragraph(body_contact, text='We would love to hear from you! Fill out the form below:', width=400, color="#263238").grid(row=1, column=0, columnspan=2, padx=8, pady=12)
    name_entry = Entry(body_contact, placeholder="Your Name", width=250, height=30, color="#263238", background="#e3eaf2")
    name_entry.grid(row=2, column=0, columnspan=2, padx=8, pady=8)
    email_entry = Entry(body_contact, placeholder="Your Email", width=250, height=30, color="#263238", background="#e3eaf2")
    email_entry.grid(row=3, column=0, columnspan=2, padx=8, pady=8)
    message_entry = Entry(body_contact, placeholder="Your Message", width=350, height=60, color="#263238", background="#e3eaf2")
    message_entry.grid(row=4, column=0, columnspan=2, padx=8, pady=8)

    def on_submit():
        print("Contact form submitted:")
        print("Name:", name_entry.getValue())
        print("Email:", email_entry.getValue())
        print("Message:", message_entry.getValue())

    Button(body_contact, label='📤 Send Message', color="#fff", background="#43a047", width=220, height=44, onClick=on_submit).grid(row=5, column=0, columnspan=2, padx=8, pady=20)

build_contact_page()


# --- Gallery Page ---
def build_gallery_page():
    add_section_header(body_gallery, '🖼️ Gallery', level=2, color="#34495e", row=0)
    Paragraph(body_gallery, text='A showcase of images:', width=400, color="#263238").grid(row=1, column=0, columnspan=3, padx=8, pady=12)
    images = [
        ("https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg", "React Logo"),
        ("https://upload.wikimedia.org/wikipedia/commons/4/4a/Logo_2013_Google.png", "Google Logo"),
        ("https://upload.wikimedia.org/wikipedia/commons/6/6a/JavaScript-logo.png", "JS Logo"),
        ("https://upload.wikimedia.org/wikipedia/commons/0/05/Go_Logo_Blue.svg", "Go Logo"),
        ("https://upload.wikimedia.org/wikipedia/commons/1/18/C_Programming_Language.svg", "C Logo")
    ]
    for idx, (src, alt) in enumerate(images):
        Image(body_gallery, src=src, alt=alt, width=110, height=110).grid(row=2 + idx // 3, column=idx % 3, padx=24, pady=20)

build_gallery_page()

Paragraph(footer, text='© 2025 React Flask Demo', width=380, height=30, color="#fff", background="#263238").grid(row=0, column=0, padx=8, pady=8)
Button(footer, label='Contact', color="#263238", background="#f0f4f8", width=120, height=30).grid(row=0, column=1, padx=8, pady=8)


# --- Home Page ---
def build_home_page():
    Image(body_home, src="https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg", alt="React Logo", width=100, height=100).grid(row=2, column=0, columnspan=2, padx=8, pady=8)
    entry_obj = Entry(body_home, placeholder="Type something...", width=300, height=30, color="#263238", background="#e3eaf2")
    entry_obj.grid(row=3, column=0, padx=8, pady=16)

    def set_entry_value():
        entry_obj.setValue("Hello from button!")

    Button(body_home, label='Set Entry Value', onClick=set_entry_value, color="#fff", background="#34495e", width=200, height=40).grid(row=3, column=1, padx=8, pady=16)

    toggle = Toggle(body_home, label_on="Enabled", label_off="Disabled", show_state=True, color="#fff", background="#43a047", initial=False)
    toggle.grid(row=4, column=0, padx=8, pady=8)

    def on_checkbox_toggle(state):
        print("Checkbox toggled. State:", state)

    Checkbox(body_home, label="Accept Terms", on_toggle=on_checkbox_toggle, initial=False, color="#fff", background="#43a047").grid(row=4, column=1, padx=8, pady=8)

    def on_button_click():
        print("Button was clicked!")
        print("Entry value:", entry_obj.getValue())
        print(f"Toggle is {'ON' if toggle.state else 'OFF'}")

    Button(body_home, label='Submit', onClick=on_button_click, color="#fff", background="#43a047", width=200, height=40).grid(row=5, column=0, columnspan=2, padx=8, pady=8)
    Header(body_home, text='Features', level=3, width=200, color="#1976d2").grid(row=6, column=0, columnspan=2, padx=8, pady=8)

    Paragraph(body_home, text='- Layout areas: header, nav, body, footer', width=320, color="#1976d2").grid(row=7, column=0, columnspan=2, padx=8, pady=4)
    Paragraph(body_home, text='- Interactive buttons, toggles, checkboxes, entries', width=320, color="#1976d2").grid(row=8, column=0, columnspan=2, padx=8, pady=4)
    Paragraph(body_home, text='- Custom backgrounds and tab title', width=320, color="#1976d2").grid(row=9, column=0, columnspan=2, padx=8, pady=4)

build_home_page()


# --- About Page ---
def build_about_page():
    add_section_header(body_about, 'About Page', level=2, color="#263238", row=0)
    Paragraph(body_about, text='This is the about page. You can add more components here.', width=380, height=30, color="#263238").grid(row=1, column=0, columnspan=2, padx=8, pady=8)
    Image(body_about, src="https://upload.wikimedia.org/wikipedia/commons/4/4a/Logo_2013_Google.png", alt="Google Logo", width=100, height=100).grid(row=2, column=0, columnspan=2, padx=8, pady=8)

build_about_page()


# --- All Components Page ---
def build_all_components_page():
    add_section_header(body_all, 'All Components Example', level=2, row=0)
    Paragraph(body_all, text='This page demonstrates every available component in React Flask.', width=400, color="#263238").grid(row=1, column=0, columnspan=2, padx=8, pady=8)
    Button(body_all, label='Button Example', color="#fff", background="#34495e", width=200, height=40, onClick=lambda: print('Button clicked!')).grid(row=2, column=0, columnspan=2, padx=8, pady=8)
    Entry(body_all, placeholder="Entry Example", width=300, height=30, color="#263238", background="#e3eaf2").grid(row=3, column=0, columnspan=2, padx=8, pady=8)
    Toggle(body_all, label_on="On", label_off="Off", show_state=True, color="#fff", background="#43a047", initial=True).grid(row=4, column=0, columnspan=2, padx=8, pady=8)
    Checkbox(body_all, label="Checkbox Example", initial=True, color="#fff", background="#43a047").grid(row=5, column=0, columnspan=2, padx=8, pady=8)
    # Switch example (if available)
    try:
        from tanker.components.switch import Switch
        switch = Switch(body_all, label_on="Switch On", label_off="Switch Off", show_state=True, color="#fff", background="#1976d2", initial=False)
        switch.grid(row=6, column=0, columnspan=2, padx=8, pady=8)
    except Exception:
        pass
    Image(body_all, src="https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg", alt="Image Example", width=100, height=100).grid(row=7, column=0, columnspan=2, padx=8, pady=8)
    Hyperlink(body_all, text="Hyperlink Example", href="https://www.example.com", color="#1976d2").grid(row=8, column=0, columnspan=2, padx=8, pady=8)

    # Dropdown example
    def on_dropdown_change(selected):
        print(f"Dropdown selected: {selected}")

    dropdown_example = Dropdown(body_all, options=["Option 1", "Option 2", "Option 3"], value="Option 2", onChange=on_dropdown_change, width=200)
    dropdown_example.grid(row=9, column=0, columnspan=2, padx=8, pady=8)

    # Multi-select Dropdown example (if available)
    try:
        multi_dropdown = Dropdown(body_all, options=["Red", "Green", "Blue", "Yellow"], value=["Red", "Blue"], onChange=lambda v: print(f"Multi selected: {v}"), width=220, multi=True)
        multi_dropdown.grid(row=10, column=0, columnspan=2, padx=8, pady=8)
    except Exception:
        pass

    # Table example
    table_data = [
        ["Name", "Age", "Country"],
        ["Alice", 30, "USA"],
        ["Bob", 25, "UK"],
        ["Charlie", 35, "Canada"]
    ]
    table_example = Table(body_all, data=table_data, width=400, height=120, color="#34495e", background="#e3eaf2")
    table_example.grid(row=11, column=0, columnspan=2, padx=8, pady=8)

    def add_table_row():
        table_example.add_row(["Diana", 28, "Australia"])

    def remove_table_row():
        if table_example.get_rows():
            table_example.remove_row(len(table_example.get_rows()) - 1)

    Button(body_all, label='Add Table Row', color="#fff", background="#43a047", width=200, height=40, onClick=add_table_row).grid(row=12, column=0, columnspan=2, padx=8, pady=8)
    Button(body_all, label='Remove Table Row', color="#fff", background="#d32f2f", width=200, height=40, onClick=remove_table_row).grid(row=13, column=0, columnspan=2, padx=8, pady=8)

build_all_components_page()


# --- Model Example Page ---
def build_model_page():
    add_section_header(body_model, 'Model Component Example', level=2, row=0)
    Paragraph(body_model, text='This page demonstrates the Model component as a popup/modal.', width=400, color="#263238").grid(row=1, column=0, columnspan=2, padx=8, pady=8)

    # Create a Model instance (modal popup)
    model = Model(native)
    Header(model, text='Popssup Title', level=3, width=300, color="#34495e").grid(row=0, column=0, columnspan=2, padx=8, pady=8)
    Paragraph(model, text='This issdfdf inside the modal popup!', width=300, color="#34495e").grid(row=1, column=0, columnspan=2, padx=8, pady=8)
    def close_modal():
        model.hide()

    Button(model, label='Close', onClick=close_modal, color="#fff", background="#d32f2f", width=120, height=40).grid(row=2, column=0, columnspan=2, padx=8, pady=8)
    Entry(model, placeholder="Type something...", width=250, height=30, color="#263238", background="#e3eaf2").grid(row=3, column=0, columnspan=2, padx=8, pady=8)

    def open_modal():
        model.open()
        
    Button(body_model, label='Open Modal', color="#fff", background="#43a047", width=200, height=40, onClick=open_modal).grid(row=4, column=0, columnspan=2, padx=8, pady=8)
build_model_page()


# --- Start the app ---
if __name__ == "__main__":
    native.start()