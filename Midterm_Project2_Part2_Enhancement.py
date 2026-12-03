from pathlib import Path
import ctypes
import sys

import pandas as pd
from PIL import Image, ImageTk
from tkinter import Tk, Label, Button, Text, END, DISABLED, NORMAL
from tkinter.messagebox import showerror


# Keep the supporting files beside this program so it can be launched from any folder.
APP_FOLDER = Path(__file__).resolve().parent
CALENDAR_FILE = APP_FOLDER / "CCSU_Fall_2026_Academic_Calendar.csv"
LOGO_FILE = APP_FOLDER / "logo1.png"

# Application background and button colors
BACKGROUND = "light blue"
BUTTON_COLOR = "dark blue"
TEXT_COLOR = "black"
TITLE_BAR_COLOR = "#EAF7E5"

# Create a list of school majors

SCHOOL_OF_BUSINESS = [
    "Accounting",
    "Finance",
    "Management & Organization",
    "Marketing",
    "Management Information Systems (MIS)",
    "Business Analytics",
]

# List of MIS courses

MIS_COURSES = [
    "Intro to MIS",
    "Database Management",
    "Systems Analysis & Design",
    "Business Analytics / Data Visualization",
    "Networks & Information Security",
    "Project Management",
    "Python for Business Applications",
]

def load_calendar():
    try:
        return pd.read_csv(CALENDAR_FILE)
    except FileNotFoundError:
        showerror(
            "Calendar file not found",
            f"Place CCSU_Fall_2026_Academic_Calendar.csv beside this program.\n\n{CALENDAR_FILE}",
        )
        return pd.DataFrame()
    except Exception as error:
        showerror("Unable to load calendar", str(error))
        return pd.DataFrame()


def show_list(title, items):
    output.config(state=NORMAL)
    output.delete("1.0", END)
    output.insert(END, title + "\n\n")
    output.insert(END, "\n".join(f"- {item}" for item in items))
    output.config(state=DISABLED)


def show_column(column, title):
    if column not in calendar.columns:
        show_list(title, [f"The '{column}' column is not available in the calendar file."])
        return
    values = calendar[column].dropna().astype(str).tolist()
    show_list(title, values if values else ["No entries found."])


window = Tk()
window.title("CCSU Mobile App")
window.geometry("610x820")
window.resizable(False, False)
window.configure(bg=BACKGROUND)

#define calendar
calendar = load_calendar()

# Display the school logo, making pure white pixels transparent.
try:
    with Image.open(LOGO_FILE) as source:
        logo_image = source.convert("RGBA")
    logo_image.thumbnail((125, 125), Image.Resampling.LANCZOS)
    pixels = logo_image.load()
    for y in range(logo_image.height):
        for x in range(logo_image.width):
            red, green, blue, alpha = pixels[x, y]
            if (red, green, blue) == (255, 255, 255):
                pixels[x, y] = (red, green, blue, 0)
    logo = ImageTk.PhotoImage(logo_image)
    Label(window, image=logo, bg=BACKGROUND).place(x=10, y=8)
except FileNotFoundError:
    logo = None

# Define button
def add_button(label, x, y, action):
    Button(
        window,
        text=label,
        command=action,
        bg=BUTTON_COLOR,
        fg="white",
        relief="raised",
        padx=8,
        pady=5,
        font=("Arial", 10),
    ).place(x=x, y=y)

# Create 5 main button for the menu selection

add_button("Calendar", 60, 185, lambda: show_column("CalendarDate", "Academic Calendar:"))
add_button("Buildings", 185, 185, lambda: show_column("Buildings", "Buildings:"))
add_button("Faculty", 320, 185, lambda: show_column("FacultyName", "Faculty:"))
add_button("School of Business", 60, 245, lambda: show_list("School of Business Departments:", SCHOOL_OF_BUSINESS))
add_button("MIS Department", 330, 245, lambda: show_list("MIS Department Core Courses:", MIS_COURSES))

# Output window

output = Text(window, width=58, height=40, wrap="word", bg=BACKGROUND, fg=TEXT_COLOR, relief="flat", font=("Arial", 11), padx=4, pady=4)
output.place(x=150, y=300)
show_list("Select a button to view information.", [])

window.mainloop()
