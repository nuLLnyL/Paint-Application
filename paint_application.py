import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox, simpledialog
from PIL import Image, ImageDraw, ImageTk

# =========================
# WINDOW SETTINGS
# =========================

CANVAS_WIDTH = 800
CANVAS_HEIGHT = 600

root = tk.Tk()
root.title("🌈 Rainbow Paint Application")
root.geometry("900x760")
root.configure(bg="#F8F4FF")

# =========================
# IMAGE SETUP
# =========================

image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), "white")
draw = ImageDraw.Draw(image)
history = []

current_color = "black"
brush_size = 5
tool = "brush"

start_x = None
start_y = None
preview_shape = None

# =========================
# RAINBOW COLORS
# =========================

button_colors = [
    "#FF595E",  # Red
    "#FF924C",  # Orange
    "#FFCA3A",  # Yellow
    "#8AC926",  # Green
    "#1982C4",  # Blue
    "#6A4C93"   # Violet
]

# =========================
# FUNCTIONS
# =========================

def refresh_canvas():
    global canvas_photo

    canvas_photo = ImageTk.PhotoImage(image)

    canvas.delete("all")
    canvas.create_image(0, 0, image=canvas_photo, anchor="nw")


def save_state():
    history.append(image.copy())

    if len(history) > 20:
        history.pop(0)


def undo():
    global image, draw

    if history:
        image = history.pop()
        draw = ImageDraw.Draw(image)
        refresh_canvas()


def choose_color():
    global current_color

    chosen = colorchooser.askcolor()[1]

    if chosen:
        current_color = chosen
        color_btn.config(bg=chosen)
       


def quick_color(color):
    global current_color

    current_color = color
    color_btn.config(bg=color)
    


def set_tool(selected_tool):

    global tool

    tool = selected_tool

    


def update_size(value):

    global brush_size

    brush_size = int(value)

    



def select_brush():

    global tool
    global brush_size

    tool = "brush"

    new_size = simpledialog.askinteger(
        "Brush Size",
        "Enter brush size (1-100)",
        initialvalue=brush_size,
        minvalue=1,
        maxvalue=100
    )

    if new_size:

        brush_size = new_size
        size_scale.set(new_size)

      


def clear_canvas():

    answer = messagebox.askyesno(
        "Clear Canvas",
        "Are you sure you want to clear the canvas?"
    )

    if not answer:
        return
    
    save_state()

    global image, draw

    image = Image.new(
        "RGB",
        (CANVAS_WIDTH, CANVAS_HEIGHT),
        "white"
    )

    draw = ImageDraw.Draw(image)
    refresh_canvas()


def save_image():

    filename = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[
            ("PNG Files", "*.png"),
            ("JPEG Files", "*.jpg")
        ]
    )

    if filename:
        image.save(filename)
        messagebox.showinfo(
            "Saved",
            "Image saved successfully!"
        )


# =========================
# DRAWING
# =========================

def start_draw(event):

    global start_x, start_y

    save_state()

    start_x = event.x
    start_y = event.y

    if tool == "brush":

        draw.ellipse(
            (
                event.x - brush_size,
                event.y - brush_size,
                event.x + brush_size,
                event.y + brush_size
            ),
            fill=current_color
        )

        refresh_canvas()

    elif tool == "eraser":

        draw.ellipse(
            (
                event.x - brush_size,
                event.y - brush_size,
                event.x + brush_size,
                event.y + brush_size
            ),
            fill="white"
        )

        refresh_canvas()


def drawing(event):

    global start_x, start_y

    if tool == "brush":

        draw.line(
            (start_x, start_y, event.x, event.y),
            fill=current_color,
            width=brush_size
        )

        start_x = event.x
        start_y = event.y

        refresh_canvas()

    elif tool == "eraser":

        draw.line(
            (start_x, start_y, event.x, event.y),
            fill="white",
            width=brush_size
        )

        start_x = event.x
        start_y = event.y

        refresh_canvas()


def show_preview(event):

    global preview_shape

    if tool in ["brush", "eraser"]:
        return

    if preview_shape:
        canvas.delete(preview_shape)

    if tool == "rectangle":
        preview_shape = canvas.create_rectangle(
            start_x, start_y,
            event.x, event.y,
            outline=current_color,
            width=brush_size
        )
        
    elif tool == "line":
        preview_shape = canvas.create_line(
            start_x, start_y,
            event.x, event.y,
            fill=current_color,
            width=brush_size
        )

    elif tool == "filled_rectangle":
        preview_shape = canvas.create_rectangle(
            start_x, start_y,
            event.x, event.y,
            fill=current_color,
            outline=current_color
        )

    elif tool == "oval":
        preview_shape = canvas.create_oval(
            start_x, start_y,
            event.x, event.y,
            outline=current_color,
            width=brush_size
        )

    elif tool == "filled_oval":
        preview_shape = canvas.create_oval(
            start_x, start_y,
            event.x, event.y,
            fill=current_color,
            outline=current_color
        )    

    elif tool == "triangle":

        points = [
            (start_x + event.x) // 2,
            start_y,
            start_x,
            event.y,
            event.x,
            event.y
        ]

        preview_shape = canvas.create_polygon(
            points,
            outline=current_color,
            fill="",
            width=brush_size
        )
        
    elif tool == "filled_heart":
        width = abs(event.x - start_x)
        height = abs(event.y - start_y)

        x1 = start_x
        y1 = start_y

        points = [
            x1, y1 + height//4,
            x1 + width//4, y1,
            x1 + width//2, y1 + height//4,
            x1 + 3*width//4, y1,
            x1 + width, y1 + height//4,
            x1 + width//2, y1 + height
        ]

        preview_shape = canvas.create_polygon(
            points,
            outline=current_color,
            fill=current_color,
            width=brush_size,
            smooth=True
    )
        
        


def finish_draw(event):

    global preview_shape

    if tool == "rectangle":

        draw.rectangle(
            (start_x, start_y, event.x, event.y),
            outline=current_color,
            width=brush_size
        )

    elif tool == "filled_rectangle":

        draw.rectangle(
            (start_x, start_y, event.x, event.y),
            fill=current_color,
            outline=current_color
        )
        
    
    elif tool == "line":
        draw.line(
            [start_x, start_y, event.x, event.y],
            fill=current_color,
            width=brush_size
        )    

    elif tool == "oval":

        draw.ellipse(
            (start_x, start_y, event.x, event.y),
            outline=current_color,
            width=brush_size
        )

    elif tool == "filled_oval":

        draw.ellipse(
            (start_x, start_y, event.x, event.y),
            fill=current_color,
            outline=current_color
        )

    elif tool == "triangle":

        points = [
            ((start_x + event.x) // 2, start_y),
            (start_x, event.y),
            (event.x, event.y)
        ]

        draw.polygon(
            points,
            outline=current_color,
            width=brush_size
)
    
    elif tool == "filled_heart":
        width = abs(event.x - start_x)
        height = abs(event.y - start_y)

        x1 = min(start_x, event.x)
        y1 = min(start_y, event.y)

        points = [
            (x1, y1 + height//4),
            (x1 + width//4, y1),
            (x1 + width//2, y1 + height//4),
            (x1 + 3*width//4, y1),
            (x1 + width, y1 + height//4),
            (x1 + width//2, y1 + height)
        ]

        draw.polygon(
        points,
        outline=current_color,
        fill=current_color
    )
    
    if preview_shape:
        canvas.delete(preview_shape)
        preview_shape = None

    refresh_canvas()


# =========================
# BUTTON DESIGN
# =========================

color_index = 0

def make_button(parent, text, command):

    global color_index

    color = button_colors[color_index % len(button_colors)]
    color_index += 1

    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg="white",
        font=("Arial", 8, "bold"),
        relief="flat",
        padx=8,
        pady=5
    )

# =========================
# CANVAS BORDER FRAME
# =========================

canvas_frame = tk.Frame(
    root,
    bg="#FF595E",
    padx=3,
    pady=3
)

canvas_frame.pack(
    padx=20,
    pady=20
)

canvas = tk.Canvas(
    canvas_frame,
    width=CANVAS_WIDTH,
    height=CANVAS_HEIGHT,
    bg="white",
    highlightthickness=0
)

canvas.pack()

# =========================
# TOOLBAR
# =========================

toolbar = tk.Frame(
    root,
    bg="#FFE5D9",
    padx=10,
    pady=10
)

toolbar.pack(fill="x", padx=20, pady=(0,15))

make_button(
    toolbar,
    "Brush",
    lambda: set_tool("brush")
).pack(side="left", padx=2)

make_button(
    toolbar,
    "Eraser",
    lambda: set_tool("eraser")
).pack(side="left", padx=2)

make_button(toolbar, "Rectangle",
            lambda: set_tool("rectangle")).pack(side="left", padx=2)

make_button(toolbar, "Line",
            lambda: set_tool("line")).pack(side="left", padx=2)

make_button(toolbar, "Fill Rect",
            lambda: set_tool("filled_rectangle")).pack(side="left", padx=2)

make_button(toolbar, "Oval",
            lambda: set_tool("oval")).pack(side="left", padx=2)

make_button(toolbar, "Fill Oval",
            lambda: set_tool("filled_oval")).pack(side="left", padx=2)

make_button(toolbar, "Triangle",
            lambda: set_tool("triangle")).pack(side="left", padx=2)

make_button(toolbar, "Fill Heart",
            lambda: set_tool("filled_heart")).pack(side="left", padx=2)

make_button(toolbar, "Undo",
            undo).pack(side="left", padx=2)

make_button(toolbar, "Clear",
            clear_canvas).pack(side="left", padx=2)

make_button(toolbar, "Save",
            save_image).pack(side="left", padx=2)

# COLOR PICKER

color_btn = tk.Button(
    toolbar,
    text="Choose Color",
    bg="black",
    fg="white",
    command=choose_color
)

color_btn.pack(side="left", padx=10)

# QUICK COLORS

quick_colors = [
    "black",
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "purple"
]

for c in quick_colors:

    tk.Button(
        toolbar,
        bg=c,
        width=2,
        command=lambda color=c: quick_color(color)
    ).pack(side="left", padx=1)

# =========================
# BRUSH SIZE
# =========================

tk.Label(
    toolbar,
    text="🌈 Brush Size",
    bg="#FFE5D9",
    fg="#6A4C93",
    font=("Arial", 9, "bold")
).pack(side="left", padx=(15,5))

size_scale = tk.Scale(
    toolbar,
    from_=1,
    to=100,
    orient="horizontal",
    command=update_size,
    length=180,
    bg="#FFF0F5",
    fg="#6A4C93",
    troughcolor="#8AC926",
    activebackground="#1982C4",
    highlightthickness=0
)

size_scale.set(5)
size_scale.pack(side="left", padx=5)

# =========================
# EVENTS
# =========================

refresh_canvas()

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", drawing)
canvas.bind("<B1-Motion>", show_preview, add="+")
canvas.bind("<ButtonRelease-1>", finish_draw)

# =========================
# START
# =========================

root.mainloop()