import tkinter as tk 
import customtkinter as ctk 
from PIL import Image 
from utilities.animators import GifAnimator, TypingAnimator
from utilities.particles_effect import start_confetti
from utilities.helpers import on_resize
from setup import WINDOW, GREENS, WIDGET_INFO, BUTTON

class App(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=GREENS["bg"])

        # window setup
        self.geometry(f"{WINDOW['width']}x{WINDOW['height']}")
        self.title("Hi!")
        
        # grid layout
        self.set_gridlayout(self, 4, 3)
        
        # font
        self.small_font = ctk.CTkFont(family="Mynewhandwriting", size=30)
        self.medium_font = ctk.CTkFont(family="Mynewhandwriting", size=45)
        self.large_font = ctk.CTkFont(family="Mynewhandwriting", size=60)

        # widgets
        self.frame_width = WIDGET_INFO["width"]
        self.frame_height = WIDGET_INFO["height"]
        self.frame_pad = WIDGET_INFO["padding"]

        self.create_widgets()

        # bind outer_board and inner_board with auto_wrap_labels function
        self.bind("<Configure>", lambda e: on_resize(e, window=self))

    def create_frames(self, parent=None, row=0, col=0, cspan=3, padx=0, pady=0, fg_color=GREENS["bg"]):
        if parent is None:
            parent = self
        frame = ctk.CTkFrame(self, fg_color=fg_color)
        frame.grid(
                row=row, 
                column=col, 
                columnspan=cspan, 
                sticky="nsew", 
                padx=padx, 
                pady=pady
                )
        frame.grid_propagate(False)
        return frame

    def set_gridlayout(self, frame, row, col):
        for i in range(row):
            frame.grid_rowconfigure(i, weight=1)

        for ii in range(col):
            frame.grid_columnconfigure(ii, weight=1)

    def create_widgets(self):
        # ---- bride waving ----
        frame1 = self.create_frames(0,0)
        self.set_gridlayout(frame1, 1, 2)
        frame1.configure(width=600, height=250)

        bride_img = ctk.CTkImage(light_image=Image.open("assets/bride_waving.png"), size=(200,200))
        bride_img_label = ctk.CTkLabel(frame1, image=bride_img, text="")
        bride_img_label.grid(row=0, column=0, padx=10, pady=10)

        # ---- welcome message  ----
        # message border 1
        outer_board = ctk.CTkFrame(frame1, fg_color=GREENS["frame3"])
        outer_board.grid(row=0, column=1, columnspan=2, padx=(0,30), pady=30, sticky="nsew")
        self.set_gridlayout(outer_board, 1, 1)

        # message border 2
        inner_board =ctk.CTkFrame(outer_board, fg_color=GREENS["frame2"])
        inner_board.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
        self.set_gridlayout(inner_board, 1, 1)

        # message label
        name = "Tam"
        msg = f"Hi {name}!\n\nWill you be my bridesmaid?"
        welcome_msg = TypingAnimator(inner_board, full_text=msg, font=self.medium_font, width=300, height=150)
        welcome_msg.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        welcome_msg.grid_propagate(False)

        # ---- hearts  ----
        heart_frame = self.create_frames(row=1, col=0)
        self.set_gridlayout(heart_frame, 1, 3)
        heart_frame.configure(width=600, height=50)
        # dynamically add hearts to frame 
        for col in range(3):
            heart_img = ctk.CTkImage(light_image=Image.open("assets/heart_doodles.png"), size=(64,64))
            ctk.CTkLabel(heart_frame, image=heart_img, text="").grid(row=1, column=col, padx=10, pady=10)

        # ---- info ----
        info_frame = self.create_frames(row=2,col=0)
        self.set_gridlayout(info_frame, 1, 1)
        info_frame.configure(width=self.frame_width, height=self.frame_height)

        self.write_info(info_frame)

        # ---- buttons ----
        button_frame = self.create_frames(row=3, pady=(0,20))
        self.set_gridlayout(button_frame, 1, 2)
        button_frame.configure(width=600, height=20)

        yes_button = ctk.CTkButton(
                button_frame, 
                text="Yes!", 
                fg_color=BUTTON["bg"], 
                font=self.small_font, 
                hover_color=BUTTON["hover"], 
                text_color=BUTTON["text"],
                command=lambda: start_confetti(self)
                )
        yes_button.grid(row=3, column=0, padx=20, pady=20, sticky="ew")

        # yes_yes_button = ctk.CTkButton(
        #         button_frame, 
        #         text="Hell Yeah!!!", 
        #         fg_color=BUTTON["bg"], 
        #         font=self.small_font, 
        #         hover_color=BUTTON["hover"], 
        #         text_color=BUTTON["text"],
        #         command=lambda: yes_yes_press(self))
        # yes_yes_button.grid(row=3, column=1, padx=20, pady=20, sticky="ew")

        self.info_button = ctk.CTkButton(
                button_frame, 
                text="More Info", 
                fg_color=BUTTON["bg"], 
                font=self.small_font, 
                hover_color=BUTTON["hover"], 
                text_color=BUTTON["text"],
                command=lambda: self.press_info_btn(info_frame)
                )
        self.info_button.grid(row=3, column=1, padx=20, pady=20, sticky="ew")

    def write_info(self, parent):
        # -- create frame to store information
        inner_info_frame = self.write_frame(parent, text="color: sage green")

        # ---- add bridesmaid image ----
        bridesmaid_img = ctk.CTkImage(light_image=Image.open("assets/bridesmaid1.png"), size=(125,125))
        bridesmaid_img_label = ctk.CTkLabel(inner_info_frame, image=bridesmaid_img, text="")
        bridesmaid_img_label.grid(row=1, column=0, padx=10, pady=10)

    def write_frame(self, parent, text):
        # create the inner frame
        inner_info_frame = ctk.CTkFrame(
                master=parent, 
                fg_color=GREENS["frame3"], 
                width=self.frame_width, 
                height=self.frame_height
                )
        inner_info_frame.grid(row=0, column=0, sticky="nsew", padx=self.frame_pad, pady=self.frame_pad)
        # set grid layout
        self.set_gridlayout(inner_info_frame, 1, 1)
        inner_info_frame.grid_propagate(False)  # lock inner size
        
        # add the message
        info_msg = self.add_msg(inner_info_frame, text=text)
        info_msg.grid(row=0,column=0, padx=0, pady=0)
        return inner_info_frame


    def popup_animate_btn(self, root):
        # create overlay canvas
        overlay = tk.Canvas(self, bg=root.cget("bg"), highlightthickness=0)
        overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

        # create and start animation
        animator = GifAnimator(overlay, "assets/sample_gif.gif", num_cycles=5, delay=50)
        overlay.after(20, animator.start)

    def press_info_btn(self, parent):    
        if not hasattr(parent, "click_count"):
            parent.click_count = 0
        parent.click_count += 1
    
        # clear old content in info_frame
        for widget in parent.winfo_children():
            widget.destroy()

        if parent.click_count % 2 == 1:
            # Odd click → show "More Info"
            self.write_frame(parent, text="more info here")
            self.info_button.configure(text="Back")
        else:
            # Even click → call write_info
            self.write_info(parent)
            self.info_button.configure(text="More Info")

    def add_msg(self, parent, text):
        info_msg = ctk.CTkLabel(
            parent, 
            text=text, 
            font=self.medium_font, 
            wraplength=500, 
            justify="center",
            anchor="center"
            )
        return info_msg





