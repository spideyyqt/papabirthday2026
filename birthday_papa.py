import tkinter as tk
from PIL import Image, ImageTk, ImageFilter, ImageDraw
import random
import sys
import os

# ================= RESOURCE PATH =================
def resource_path(filename):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.abspath("."), filename)

# ================= WINDOW =================
root = tk.Tk()
root.title("Happy Birthday Papa")
root.geometry("900x600")
root.configure(bg="#c0d6e4")
root.resizable(False, False)

# ================= IMAGE =================
img_frame_height = 300
bg_img = Image.open(resource_path("papa.jpg")).resize((900, img_frame_height))
bg_photo = ImageTk.PhotoImage(bg_img)

canvas_img = tk.Canvas(root, width=900, height=img_frame_height, highlightthickness=0)
canvas_img.pack()
canvas_img.create_image(0, 0, image=bg_photo, anchor="nw")

# ================= PANEL BELOW IMAGE =================
panel_height = 300
canvas_panel = tk.Canvas(root, width=900, height=panel_height, highlightthickness=0)
canvas_panel.pack()

# Create frosted glass panel using blurred image
def create_glass_panel(img, panel_width, panel_height):
    # Crop the part behind the panel
    cropped = img.crop((0, 0, panel_width, panel_height))
    blurred = cropped.filter(ImageFilter.GaussianBlur(radius=8))
    # Overlay semi-transparent white
    overlay = Image.new("RGBA", (panel_width, panel_height), (255, 255, 255, 120))
    blurred.paste(overlay, (0, 0), overlay)
    return ImageTk.PhotoImage(blurred)

glass_panel_img = create_glass_panel(bg_img, 900, panel_height)
canvas_panel.create_image(0, 0, image=glass_panel_img, anchor="nw")

# Panel rectangle border
canvas_panel.create_rectangle(
    150, 20, 750, 280,
    outline="#808080",
    width=2
)

# ================= TITLE =================
canvas_panel.create_text(
    450, 50,
    text="HAPPY BIRTHDAY PAPA",
    fill="#0b3d91",
    font=("Tahoma", 22, "bold")
)

# ================= MESSAGE =================
message = canvas_panel.create_text(
    450, 110,
    text="not so old yet",
    fill="#1a1a1a",
    font=("Tahoma", 13),
    justify="center"
)

# ================= CANDLE =================
canvas_panel.create_rectangle(435, 160, 465, 230, fill="#ffffff", outline="#808080")
flame = canvas_panel.create_oval(447, 135, 453, 150, fill="#ffdd66", outline="")

def flicker():
    canvas_panel.move(flame, random.randint(-1,1), random.randint(-1,1))
    canvas_panel.itemconfig(flame, fill=random.choice(["#ffdd66","#ffe27f","#ffc347"]))
    root.after(150, flicker)

flicker()

# ================= XP AERO BUTTON =================
def xp_glossy_button(text, x, y, command):
    # Create gradient button image
    width, height = 100, 30
    btn_img = Image.new("RGBA", (width, height))
    draw = ImageDraw.Draw(btn_img)
    for i in range(height):
        # Gradient from light blue to deeper blue
        ratio = i / height
        r = int(204 * (1 - ratio) + 153 * ratio)
        g = int(231 * (1 - ratio) + 194 * ratio)
        b = int(255 * (1 - ratio) + 255 * ratio)
        draw.line([(0, i), (width, i)], fill=(r, g, b, 255))
    tk_btn_img = ImageTk.PhotoImage(btn_img)

    btn = tk.Label(root, image=tk_btn_img, text=text, compound="center",
                   fg="#000000", font=("Tahoma", 10, "bold"),
                   bd=2, relief="raised")
    btn.image = tk_btn_img  # keep reference

    def press(e):
        btn.config(relief="sunken")
        command()

    def release(e):
        btn.config(relief="raised")

    btn.bind("<Button-1>", press)
    btn.bind("<ButtonRelease-1>", release)
    canvas_panel.create_window(x, y, window=btn)
    return btn

# ================= BUTTON ACTIONS =================
def reveal():
    canvas_panel.itemconfig(message, text="HAPPY BIRTHDAY PAPA 🎉")

xp_glossy_button("Message", 450, 200, reveal)

# ================= FOOTER =================
canvas_panel.create_text(
    450, 280,
    text="avlink 2026",
    fill="#404040",
    font=("Tahoma", 9)
)

root.mainloop()
