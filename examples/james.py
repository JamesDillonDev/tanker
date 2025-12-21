# Allow running from examples/ by adjusting sys.path
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


# --- James Dillon Portfolio using Tanker ---
from tanker import (
    Tanker, Header, Paragraph, Button, Entry, Body, Footer, Nav, HeaderBar, Image, Redirect, Model
)

# --- App Setup ---
native = Tanker(__name__)
native.setTitle("James Dillon Portfolio")
native.background("#f5f7fa")

# --- Layout Areas ---
headerbar = HeaderBar(native)
footer = Footer(native)
nav = Nav(native)

# --- Page Bodies ---
body_home = Body(native, route="/")

body_projects = Body(native, route="/projects")
body_qualifications = Body(native, route="/qualifications")
body_contact = Body(native, route="/contact")

# --- Area Backgrounds ---
headerbar._background = "#22223b"
footer._background = "#4a4e69"
nav._background = "#c9ada7"
body_home._background = "#fff"
body_projects._background = "#f8f8f8"
body_contact._background = "#f8f8f8"

# --- Navigation ---
def add_nav_button(area, label, route, width=140, icon=None):
    btn_label = f"{icon} {label}" if icon else label
    Button(area, label=btn_label, color="#fff", background="#22223b", width=width, height=30, onClick=Redirect(route)).grid(row=0, column=len(getattr(area, "_children", [])), padx=15, pady=8)

Header(headerbar, text='James Dillon', level=1, width=400, height=60, color="#fff", background="#22223b").grid(row=0, column=0, padx=8, pady=8)
add_nav_button(nav, 'Home', "/",)
add_nav_button(nav, 'Projects', "/projects", )
add_nav_button(nav, 'Qualifications', "/qualifications")

# --- Contact Modal ---

def on_submit():
    print("Contact form submitted:")
    print("Name:", name_entry.getValue())
    print("Email:", email_entry.getValue())
    print("Message:", message_entry.getValue())
    
contact_modal = Model(native)
Header(contact_modal, text='Contact Me', level=2, color="#22223b").grid(row=0, column=0, columnspan=2, padx=8, pady=8)
Paragraph(contact_modal, text='Feel free to reach out via the form below:', width=400, color="#22223b").grid(row=1, column=0, columnspan=2, padx=8, pady=8)
name_entry = Entry(contact_modal, placeholder="Your Name", width=250, height=30, color="#22223b", background="#e0e0e0")
name_entry.grid(row=2, column=0, columnspan=2, padx=8, pady=8)
email_entry = Entry(contact_modal, placeholder="Your Email", width=250, height=30, color="#22223b", background="#e0e0e0")
email_entry.grid(row=3, column=0, columnspan=2, padx=8, pady=8)
message_entry = Entry(contact_modal, placeholder="Your Message", width=350, height=60, color="#22223b", background="#e0e0e0")
message_entry.grid(row=4, column=0, columnspan=2, padx=8, pady=8)
submit_entry = Button(contact_modal, label='Submit', color="#fff", background="#4a90e2", width=120, height=40, onClick=on_submit)
submit_entry.grid(row=5, column=0, columnspan=2, padx=8, pady=12)



# --- Home Page ---
Header(body_home, text='Welcome to My Portfolio', level=2, color="#22223b").grid(row=0, column=0, columnspan=2, padx=8, pady=12)
Paragraph(body_home, text="I'm James Dillon, a software developer passionate about Python, web development, and creative coding. Explore my work and get in touch!", width=400, color="#22223b").grid(row=1, column=0, columnspan=2, padx=8, pady=8)
Image(body_home, src="https://avatars.githubusercontent.com/u/your-github-id", alt="James Dillon", width=120, height=120).grid(row=2, column=0, columnspan=2, padx=8, pady=16)

# --- Skills Section ---
Header(body_home, text='Skills', level=3, color="#22223b").grid(row=3, column=0, columnspan=2, padx=8, pady=8)
Paragraph(body_home, text="- Python\n- JavaScript\n- Flask\n- React\n- SQL\n- UI/UX Design", width=300, color="#22223b").grid(row=4, column=0, columnspan=2, padx=8, pady=4)

# --- Social Links ---
Header(body_home, text='Find me online', level=3, color="#22223b").grid(row=5, column=0, columnspan=2, padx=8, pady=8)
Button(body_home, label='GitHub', color="#fff", background="#333", width=120, height=36, onClick=Redirect("https://github.com/JamesDillonDev")).grid(row=6, column=0, padx=8, pady=4)
Button(body_home, label='LinkedIn', color="#fff", background="#0077b5", width=120, height=36, onClick=Redirect("https://linkedin.com/in/jamesdillondev")).grid(row=6, column=1, padx=8, pady=4)

# --- Fun Fact ---
Header(body_home, text='Fun Fact', level=3, color="#22223b").grid(row=7, column=0, columnspan=2, padx=8, pady=8)
Paragraph(body_home, text="I once built a game in 48 hours for a hackathon!", width=300, color="#22223b").grid(row=8, column=0, columnspan=2, padx=8, pady=4)


# --- Projects Page ---
from tanker import Table
Header(body_projects, text='Projects', level=2, color="#22223b").grid(row=0, column=0, columnspan=2, padx=8, pady=12)
projects_data = [
    ["Project Name", "Description", "Tech Stack"],
    ["React Flask Integration", "Framework for building modern web apps with Python and React-style components.", "Python, Flask, JS"],
    ["Portfolio Website", "This site, built with React Flask, showcases my work and skills.", "Python, React Flask"],
    ["Weather App", "Real-time weather dashboard using Flask and OpenWeatherMap API.", "Python, Flask, API"],
    ["Task Manager", "A productivity tool built with React Flask.", "Python, React Flask"],
    ["Game Jam Entry", "2D platformer made in 48 hours.", "Python, Pygame"]
]
projects_table = Table(body_projects, data=projects_data, width=600, height=200, color="#22223b", background="#f8f8f8")
projects_table.grid(row=1, column=0, columnspan=2, padx=8, pady=8)


# --- Gallery ---
Header(body_projects, text='Gallery', level=3, color="#22223b").grid(row=6, column=0, columnspan=2, padx=8, pady=8)
gallery_images = [
    ("https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg", "React Logo"),
    ("https://upload.wikimedia.org/wikipedia/commons/4/4a/Logo_2013_Google.png", "Google Logo"),
    ("https://upload.wikimedia.org/wikipedia/commons/6/6a/JavaScript-logo.png", "JS Logo"),
    ("https://upload.wikimedia.org/wikipedia/commons/0/05/Go_Logo_Blue.svg", "Go Logo"),
    ("https://upload.wikimedia.org/wikipedia/commons/1/18/C_Programming_Language.svg", "C Logo")
]
for idx, (src, alt) in enumerate(gallery_images):
    Image(body_projects, src=src, alt=alt, width=80, height=80).grid(row=7 + idx // 3, column=idx % 3, padx=12, pady=8)
# --- Qualifications Page ---
Header(body_qualifications, text='Qualifications', level=2, color="#22223b").grid(row=0, column=0, columnspan=2, padx=8, pady=12)
Paragraph(body_qualifications, text="BSc Computer Science, University of Example, 2022", width=400, color="#22223b").grid(row=1, column=0, columnspan=2, padx=8, pady=8)
Paragraph(body_qualifications, text="A-Levels: Mathematics (A), Computer Science (A), Physics (B)", width=400, color="#22223b").grid(row=2, column=0, columnspan=2, padx=8, pady=8)
Paragraph(body_qualifications, text="Certifications: AWS Certified Cloud Practitioner, Google IT Support", width=400, color="#22223b").grid(row=3, column=0, columnspan=2, padx=8, pady=8)

# --- Footer ---
Paragraph(footer, text='© 2025 James Dillon', width=380, height=30, color="#fff", background="#4a4e69").grid(row=0, column=0, padx=8, pady=8)
contact_btn = Button(footer, label='Contact', color="#22223b", background="#f5f7fa", width=120, height=30, onClick=contact_modal.open)
contact_btn.grid(row=0, column=1, padx=8, pady=8)

# --- Start the app ---
if __name__ == "__main__":
    native.start()
