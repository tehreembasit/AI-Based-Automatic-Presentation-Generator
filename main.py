import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
from config import THEMES
from ai_generator import generate_slide_content
from ppt_creator import create_ppt_from_content

def handle_generate():
    title = title_entry.get()
    num = slide_entry.get()
    theme = theme_var.get()

    if not title or not num.isdigit():
        messagebox.showerror("Input Error", "Please enter a valid title and number of slides.")
        return

    num_slides = int(num)
    slides = generate_slide_content(title, num_slides)
    create_ppt_from_content(title, slides, theme)

root = tk.Tk()
root.title("AI-Based PPT Generator")
root.geometry("500x400")  # Increased height to fit title

# ✅ Load and display background image
bg_image = Image.open("bg.jpg") 
bg_image = bg_image.resize((500, 400))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ✅ Title at top
title_label = tk.Label(
    root,
    text="AI-Based Automatic Presentation Generator",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#003366",  # Dark blue block behind text
    pady=10
)
title_label.pack(fill='x')

# ✅ Styled input frame below title
frame = tk.Frame(root, bg='#003366', bd=4, relief='ridge')
frame.pack(pady=20)

label_style = {'bg': '#003366', 'fg': 'white', 'font': ('Arial', 10, 'bold')}
entry_style = {'bg': 'white', 'fg': 'black', 'font': ('Arial', 10)}

tk.Label(frame, text="Enter Title:", **label_style).pack(pady=(10, 0))
title_entry = tk.Entry(frame, width=40, **entry_style)
title_entry.pack()

tk.Label(frame, text="Number of Slides:", **label_style).pack(pady=(10, 0))
slide_entry = tk.Entry(frame, width=10, **entry_style)
slide_entry.pack()

tk.Label(frame, text="Select Theme:", **label_style).pack(pady=(10, 0))
theme_var = tk.StringVar(value="Classic")
theme_dropdown = ttk.Combobox(frame, textvariable=theme_var, values=list(THEMES.keys()), state="readonly")
theme_dropdown.pack()

tk.Button(frame, text="Generate PPT", command=handle_generate, bg='white', fg='#003366', font=('Arial', 10, 'bold')).pack(pady=15)

root.mainloop()
