import customtkinter as ctk 
from PIL import Image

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
large_font = ctk.CTkFont(family="Mynewhandwriting", size=60)

# widgets
frame1 = ctk.CTkFrame(window, fg_color="#acc2ab", border_color="black", border_width=5).grid(row=0, column=0, columnspan=3, sticky="nsew")
# bride waving
bride_img = ctk.CTkImage(light_image=Image.open("assets/bride_waving.png"), size=(200,200))
bride_img_label = ctk.CTkLabel(frame1, image=bride_img, text="")
bride_img_label.grid(row=0, column=0, padx=20, pady=20)

# welcome message (row 0)
# board
board = ctk.CTkFrame(frame1, width=320, height=200, fg_color="#acc2ab")
board.grid(row=0, column=1, columnspan=2, padx=(0,50))
inner_board =ctk.CTkFrame(board, width=300, height=180, fg_color="#eef3ee")
inner_board.grid(row=0, column=0, padx=(10,50), pady=10)
# message label
welcom_msg = ctk.CTkLabel(inner_board, text="hello", font=small_font)
welcom_msg.place(x=10, y=10)

# hearts image (row 1)
frame2 = ctk.CTkFrame(
        window, 
        width=600, 
        height=100, 
        fg_color="#acc2ab", 
        border_color="black", 
        border_width=5
        ).grid(row=1, column=0, columnspan=3, sticky="nsew")
for col in range(3):
    heart_img = ctk.CTkImage(light_image=Image.open("assets/heart_doodles.png"), size=(64,64))
    ctk.CTkLabel(frame2, image=heart_img, text="").grid(row=1, column=col, padx=0, pady=0)

# question (row 2)
frame3 = ctk.CTkFrame(window, fg_color="#acc2ab", border_color="black", border_width=5).grid(row=2, column=0, columnspan=3, sticky="nsew")
question_msg = ctk.CTkLabel(frame3, text="Will you be my bridesmaid?", font=large_font, wraplength=500, justify="center")
question_msg.grid(row=2,column=0, columnspan=3, padx=5, pady=5)

# buttons
frame4 = ctk.CTkFrame(
        window, 
        width=600, 
        height=100, 
        fg_color="#acc2ab", 
        border_color="black", 
        border_width=5
        )
frame4.grid(row=3, column=0, columnspan=3, sticky="nsew")

yes_button = ctk.CTkButton(
        frame4, 
        text="Yes!", 
        fg_color="#eef3ee", 
        font=small_font, 
        hover_color="#5f7d54", 
        text_color="#0e120c")
yes_button.grid(row=3, column=0, padx=20, pady=20, sticky="ew")

# run app 
window.mainloop()

