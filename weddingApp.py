import customtkinter as ctk 
import tkinter as tk
from PIL import Image 

from utilities.animators import GifAnimator, TypingAnimator
from utilities.particles_effect import start_confetti
from utilities.helpers import on_resize

from setup import GREENS, BUTTON, WIDGET_INFO, WINDOW

def yes_yes_press(root):
    # create overlay canvas
    overlay = tk.Canvas(window, bg=root.cget("bg"), highlightthickness=0)
    overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

    # create and start animation
    animator = GifAnimator(overlay, "assets/sample_gif.gif", num_cycles=5, delay=50)
    overlay.after(20, animator.start)

def press_info_btn(root):
    width = WIDGET_INFO["width"]
    height = WIDGET_INFO["height"]
    pad = WIDGET_INFO["padding"]
    
    if not hasattr(root, "click_count"):
        root.click_count = 0
    root.click_count += 1
    
    # clear old content in info_frame
    for widget in root.winfo_children():
        widget.destroy()

    if root.click_count % 2 == 1:
        # Odd click → show "More Info"
        inner_info_frame = ctk.CTkFrame(root, fg_color=GREENS["frame3"], width=width, height=height)
        inner_info_frame.grid(row=0, column=0, sticky="nsew", padx=pad, pady=pad)
        inner_info_frame.grid_rowconfigure(0, weight=1)
        inner_info_frame.grid_columnconfigure(0, weight=1)
        inner_info_frame.grid_propagate(False)
        
        info_msg = ctk.CTkLabel(
            inner_info_frame, 
            text="More Info Here", 
            font=medium_font, 
            wraplength=500, 
            justify="center",
            anchor="center")
        info_msg.grid(row=0,column=0, padx=5, pady=5, sticky="nsew")

        info_button.configure(text="Back")
    else:
        # Even click → call write_info
        write_info(root, width, height, pad)
        info_button.configure(text="More Info")


# ---- Build GUI ----
# window
window = ctk.CTk(fg_color=GREENS["bg"])
window.geometry(f"{WINDOW["width"]}x{WINDOW["height"]}")
window.title("Hi!")

# setup
window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=1)
window.grid_columnconfigure(2, weight=1)
window.grid_rowconfigure(0, weight=2)
window.grid_rowconfigure(1, weight=1)
window.grid_rowconfigure(2, weight=2)
window.grid_rowconfigure(3, weight=1)


# font
small_font = ctk.CTkFont(family="Mynewhandwriting", size=30)
medium_font = ctk.CTkFont(family="Mynewhandwriting", size=45)
large_font = ctk.CTkFont(family="Mynewhandwriting", size=60)

# --------------------
#       widgets 
# --------------------
frame1 = ctk.CTkFrame(
        window, 
        fg_color=GREENS["bg"]
        ).grid(row=0, column=0, columnspan=3, sticky="nsew")

# ---- bride waving ----
bride_img = ctk.CTkImage(light_image=Image.open("assets/bride_waving.png"), size=(200,200))
bride_img_label = ctk.CTkLabel(frame1, image=bride_img, text="")
bride_img_label.grid(row=0, column=0, padx=10, pady=10)

# ---- welcome message  ----
# ----  (row 0, col 1)  ----
# outer message frame
outer_board = ctk.CTkFrame(frame1, fg_color=GREENS["frame3"])
outer_board.grid(row=0, column=1, columnspan=2, padx=(0,20), pady=50, sticky="nsew")
outer_board.grid_columnconfigure(0, weight=1)
outer_board.grid_rowconfigure(0, weight=1)

# nested (inner message) frame
inner_board =ctk.CTkFrame(outer_board, fg_color=GREENS["frame2"])
inner_board.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
inner_board.grid_rowconfigure(0, weight=1)
inner_board.grid_columnconfigure(0, weight=1)

# message label
name = "Tam"
msg = f"Hi {name}!\n\nWill you be my bridesmaid?"
welcome_msg = TypingAnimator(inner_board, full_text=msg, font=medium_font, width=300, height=150)
welcome_msg.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
welcome_msg.grid_propagate(False)

# ---- hearts  ----
# ---- (row 1) ----
heart_frame = ctk.CTkFrame(
        window, 
        width=600, 
        height=50, 
        fg_color=GREENS["bg"] 
        )
heart_frame.grid(row=1, column=0, columnspan=3, sticky="nsew")
heart_frame.grid_columnconfigure(0, weight=1)
heart_frame.grid_columnconfigure(1, weight=1)
heart_frame.grid_columnconfigure(2, weight=1)

for col in range(3):
    heart_img = ctk.CTkImage(light_image=Image.open("assets/heart_doodles.png"), size=(64,64))
    ctk.CTkLabel(heart_frame, image=heart_img, text="").grid(row=1, column=col, padx=10, pady=10)

# ---- question ----
# ---- (row 2)  ----
width = WIDGET_INFO["width"]
height = WIDGET_INFO["height"]
pad = WIDGET_INFO["padding"]

info_frame = ctk.CTkFrame(window, fg_color=GREENS["bg"], width=width, height=height)
info_frame.grid(row=2, column=0, columnspan=3, sticky="nsew")
info_frame.grid_columnconfigure(0, weight=1)
# info_frame.grid_columnconfigure(1, weight=1)
# info_frame.grid_columnconfigure(2, weight=1)
info_frame.grid_propagate(False)

def write_info(parent, width, height, pad):
    inner_info_frame = ctk.CTkFrame(parent, fg_color=GREENS["frame3"], width=width, height=height)
    inner_info_frame.grid(row=0, column=0, sticky="nsew", padx=pad, pady=pad)
    inner_info_frame.grid_columnconfigure(0, weight=1)  
    inner_info_frame.grid_propagate(False)  # lock inner size

    info_msg = ctk.CTkLabel(
        inner_info_frame, 
        text="Colors: Sage Green", 
        font=medium_font, 
        wraplength=500, 
        justify="center",
        anchor="center")
    info_msg.grid(row=0,column=0, padx=5, pady=5)

    # ---- bridesmaid image ----
    bridesmaid_img = ctk.CTkImage(light_image=Image.open("assets/bridesmaid1.png"), size=(125,125))
    bridesmaid_img_label = ctk.CTkLabel(inner_info_frame, image=bridesmaid_img, text="")
    bridesmaid_img_label.grid(row=1, column=0, padx=20, pady=20)

write_info(info_frame, width, height, pad)

# ---- buttons ----
# ---- (row 3) ----
button_frame = ctk.CTkFrame(
        window, 
        width=600, 
        height=100, 
        fg_color=GREENS["bg"] 
        )
button_frame.grid(row=3, column=0, columnspan=3, sticky="nsew")
button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)

yes_button = ctk.CTkButton(
        button_frame, 
        text="Yes!", 
        fg_color=BUTTON["bg"], 
        font=small_font, 
        hover_color=BUTTON["hover"], 
        text_color=BUTTON["text"],
        command=lambda: start_confetti(window))
yes_button.grid(row=3, column=0, padx=20, pady=20, sticky="ew")

# yes_yes_button = ctk.CTkButton(
#         button_frame, 
#         text="Hell Yeah!!!", 
#         fg_color=BUTTON["bg"], 
#         font=small_font, 
#         hover_color=BUTTON["hover"], 
#         text_color=BUTTON["text"],
#         command=lambda: yes_yes_press(window))
# yes_yes_button.grid(row=3, column=1, padx=20, pady=20, sticky="ew")

info_button = ctk.CTkButton(
        button_frame, 
        text="More Info", 
        fg_color=BUTTON["bg"], 
        font=small_font, 
        hover_color=BUTTON["hover"], 
        text_color=BUTTON["text"],
        command=lambda: press_info_btn(info_frame))
info_button.grid(row=3, column=1, padx=20, pady=20, sticky="ew")

# bind outer_board and inner_board with auto_wrap_labels function
window.bind("<Configure>", lambda e: on_resize(e, window=window))

# run app 
window.mainloop()
