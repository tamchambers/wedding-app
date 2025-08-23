import customtkinter as ctk 
import tkinter as tk
from PIL import Image 

from utilities.animators import GifAnimator, TypingAnimator
from utilities.particles_effect import start_confetti
from utilities.helpers import on_resize 

def yes_yes_press(root):
    # create overlay canvas
    overlay = tk.Canvas(window, bg=root.cget("bg"), highlightthickness=0)
    overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

    # create and start animation
    animator = GifAnimator(overlay, "assets/sample_gif.gif", num_cycles=5, delay=50)
    overlay.after(20, animator.start)


# ---- Build GUI ----
# window
window = ctk.CTk(fg_color="#8baa89")
window.geometry("600x700")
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
        fg_color="#8baa89"
        ).grid(row=0, column=0, columnspan=3, sticky="nsew")

# ---- bride waving ----
bride_img = ctk.CTkImage(light_image=Image.open("assets/bride_waving.png"), size=(200,200))
bride_img_label = ctk.CTkLabel(frame1, image=bride_img, text="")
bride_img_label.grid(row=0, column=0, padx=20, pady=20)

# ---- welcome message  ----
# ----  (row 0, col 1)  ----
# outer message frame
outer_board = ctk.CTkFrame(frame1, fg_color="#acc2ab")
outer_board.grid(row=0, column=1, columnspan=2, padx=(0,50), pady=50, sticky="nsew")
outer_board.grid_columnconfigure(0, weight=1)
outer_board.grid_rowconfigure(0, weight=1)

# nested (inner message) frame
inner_board =ctk.CTkFrame(outer_board, fg_color="#eef3ee")
inner_board.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
inner_board.grid_rowconfigure(0, weight=1)
inner_board.grid_columnconfigure(0, weight=1)

# message label
name = "Tam"
msg = f"Hi {name}!\n\nWill you be my bridesmaid?"
welcome_msg = TypingAnimator(inner_board, full_text=msg, font=medium_font)
welcome_msg.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

# ---- hearts  ----
# ---- (row 1) ----
heart_frame = ctk.CTkFrame(
        window, 
        width=600, 
        height=100, 
        fg_color="#8baa89" 
        )
heart_frame.grid(row=1, column=0, columnspan=3, sticky="nsew")
heart_frame.grid_columnconfigure(0, weight=1)
heart_frame.grid_columnconfigure(1, weight=1)
heart_frame.grid_columnconfigure(2, weight=1)

for col in range(3):
    heart_img = ctk.CTkImage(light_image=Image.open("assets/heart_doodles.png"), size=(64,64))
    ctk.CTkLabel(heart_frame, image=heart_img, text="").grid(row=1, column=col, padx=0, pady=0)

# ---- question ----
# ---- (row 2)  ----
question_frame = ctk.CTkFrame(
        window, 
        fg_color="#8baa89" 
        )
question_frame.grid(row=2, column=0, columnspan=3, sticky="nsew")
question_frame.grid_columnconfigure(0, weight=1)
question_frame.grid_columnconfigure(1, weight=1)
question_frame.grid_columnconfigure(2, weight=1)
question_msg = ctk.CTkLabel(
        question_frame, 
        text="Colors: Sage Green", 
        font=medium_font, 
        wraplength=500, 
        justify="center",
        anchor="center")
question_msg.grid(row=2,column=0, columnspan=2, padx=5, pady=5)

# ---- bridesmaid image ----
bridesmaid_img = ctk.CTkImage(light_image=Image.open("assets/bridesmaid1.png"), size=(125,125))
bridesmaid_img_label = ctk.CTkLabel(window, image=bridesmaid_img, text="")
bridesmaid_img_label.grid(row=2, column=2, padx=20, pady=20)


# ---- buttons ----
# ---- (row 3) ----
button_frame = ctk.CTkFrame(
        window, 
        width=600, 
        height=100, 
        fg_color="#8baa89" 
        )
button_frame.grid(row=3, column=0, columnspan=3, sticky="nsew")
button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)

yes_button = ctk.CTkButton(
        button_frame, 
        text="Yes!", 
        fg_color="#eef3ee", 
        font=small_font, 
        hover_color="#C5C59C", 
        text_color="#0e120c",
        command=lambda: start_confetti(window))
yes_button.grid(row=3, column=0, padx=20, pady=20, sticky="ew")

yes_yes_button = ctk.CTkButton(
        button_frame, 
        text="Hell Yeah!!!", 
        fg_color="#eef3ee", 
        font=small_font, 
        hover_color="#C5C59C", 
        text_color="#0e120c",
        command=lambda: yes_yes_press(window))
yes_yes_button.grid(row=3, column=1, padx=20, pady=20, sticky="ew")

# bind outer_board and inner_board with auto_wrap_labels function
window.bind("<Configure>", lambda e: on_resize(e, window=window))

# run app 
window.mainloop()
