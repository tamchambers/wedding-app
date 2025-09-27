import customtkinter as ctk
import json 
import glob
import os
import sys
import random
import tkinter as tk 
from PIL import Image
from tkinter import font as tkfont
import pyglet
ctk.set_appearance_mode("light")

GREENS = {
        "bg": "#a3b899",
        "dark_bg": "#667b68",
        "frame1": "#8baa89",
        "frame2": "#eef3ee",
        "frame3": "#BAC8BA",
        }

TEXT = {
        "dark1": "#1b2418",
        "dark2": "#0e120c",
        "light": "#D1E0D1",
        }

BUTTON = {
        "bg": "#eef3ee",
        "hover": "#C5C59C",
        "text": "#0e120c",
        }

PARTICLES = {
        "pale_pink": "#fceee9",
        "peach": "#f8d3c5",
        "whisp_sage": "#D1E0D1",
        "light_sage": "#B2C2B2",
        "cool_sage": "#BAC8BA",
        "olive_sage": "#A9BFA0",
        "dusty_sage": "#a3b899",
        "warm_sage": "#A5BFA6",
        "dark_sage": "#6D765B"
        }
WINDOW = {
        "width": 600,
        "height": 800
        }
WIDGET_INFO = {
        "height": 350,
        "width": 600,
        "padding": 20
        }

import warnings
warnings.filterwarnings("ignore", message="CTkLabel Warning: Given image is not CTkImage*")

# def resource_path(relative_path):
#     """Get absolute path to resource, works for dev and PyInstaller bundle."""
#     base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
#     return os.path.join(base_path, relative_path)
def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        # Running in a PyInstaller bundle
        base_path = sys._MEIPASS
    else:
        # Running in normal Python
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def auto_wrap_labels(widget):
    """Recursively update wraplength for all CTkLabels"""
    for child in widget.winfo_children():
        # print(f"Checking: {child} ({child.__class__.__name__})")

        # if its a CTkLabel, set wraplength
        if isinstance(child, ctk.CTkLabel):
            parent_width = child.master.winfo_width()
            if parent_width > 1:
                child.configure(wraplength=parent_width - 20)
        
        # if this widget has childen, resume scan
        elif child.winfo_children():
            auto_wrap_labels(child)

def on_resize(event, window):
    auto_wrap_labels(window)

def start_confetti(window):
    # create overlay canvas
    overlay = tk.Canvas(window, bg=window.cget("fg_color"), highlightthickness=0)
    overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
    
    # drop in confetti
    particles = []

    class Particle:
        def __init__(self, x, y, size, color):
            self.x = x
            self.y = y
            self.size = size 
            self.color = color 
            self.speed_x = random.uniform(-1.5, 1.5)
            self.speed_y = random.uniform(2, 4)
            self.id = overlay.create_rectangle(x, y, x+size, y+size, fill=color, outline="")
        
        def move(self):
            self.x += self.speed_x
            self.y += self.speed_y
            self.speed_y += 0.05 # gravity
            overlay.move(self.id, self.speed_x, self.speed_y)
        
            if self.y > overlay.winfo_height() + 10:
                overlay.delete(self.id)
                return False
            return True

    def start_particles():
        width = overlay.winfo_width()
        
        # make confetti burst 
        colors = ["#FF5E5B", "#FFBA08", "#3A86FF", "#8338EC", "#FB5607", "#FF006E"]

        for _ in range(25):
            x = random.randint(20, max(width - 20, 20))
            size = random.randint(5, 10)
            color = random.choice(colors)
            particles.append(Particle(x, 0, size, color))

        def animate():
            alive = []
            for p in particles:
                if p.move():
                    alive.append(p)
            particles[:] = alive
            if particles:
                overlay.after(20, animate)
            else:
                overlay.destroy()

        animate()

    overlay.after(50, start_particles)


class TypingAnimator(ctk.CTkLabel):
    def __init__(self, master, full_text="", delay=50, **kwargs):
        super().__init__(master, text="", **kwargs)
        self.full_text = full_text
        self.delay = delay
        self._char_index = 0
        self.typing_job = None
        self.start()

    def start(self):
        self.configure(text="")
        self._char_index = 0 
        self._type_next_char()

    def _type_next_char(self):
        if self._char_index < len(self.full_text):
            self.configure(text=self.cget("text") + self.full_text[self._char_index])
            next_char = self.full_text[self._char_index]

            if next_char == "\n":
                pause = 300
            else:
                pause = self.delay

            self._char_index += 1
            self.typing_job = self.after(pause, self._type_next_char)
        else:
            return

    def stop(self):
        if self.typing_job:
            self.after_cancel(self.typing_job)
            self.typing_job = None


class App(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=GREENS["bg"])
        # window setup
        self.geometry(f"{WINDOW['width']}x{WINDOW['height']}")
        self.title("Hi!")
        self.resizable(False, False)
        
        self.minsize(WINDOW['width'], WINDOW['height'])

        # font
        # Path to bundled font
        # font_path = resource_path("assets/Mynewhandwriting-Regular.ttf")
        # ctk.FontManager.load_font(font_path)

        if 'Georgia' in tkfont.families():
            font_name = 'Georgia'
            default_size = 20
        elif 'Helvetica Neue' in tkfont.families():
            font_name = 'Helvetica Neue'
            default_size = 20
        else:
            font_name = 'Helvetica'
            default_size = 18

        self.small_font = ctk.CTkFont(family=font_name, size=default_size)
        self.medium_font = ctk.CTkFont(family=font_name, size=default_size+10)
        self.large_font = ctk.CTkFont(family=font_name, size=default_size+20)

        # self.small_font = ctk.CTkFont(family="Mynewhandwriting", size=30)
        # self.medium_font = ctk.CTkFont(family="Mynewhandwriting", size=45)
        # self.large_font = ctk.CTkFont(family="Mynewhandwriting", size=60)

        # widgets info
        self.frame_width = WIDGET_INFO["width"]
        self.frame_height = WIDGET_INFO["height"]
        self.frame_pad = WIDGET_INFO["padding"]
        
        # start with entry screen
        self.setup()

        # bind outer_board and inner_board with auto_wrap_labels function
        self.bind("<Configure>", lambda e: on_resize(e, window=self))

    def setup(self):
       self.clear_window()
       self.build_frame = EntryWindow(self, on_submit=self.show_app, fg_color=GREENS["bg"])
       self.build_frame.pack(expand=True, fill='both')

    def show_app(self, username):
        self.clear_window()
        self.main_frame = MainWindow(self, username, fg_color=GREENS["bg"])
        self.main_frame.pack(expand=True, fill='both')

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()


class EntryWindow(ctk.CTkFrame):
    def __init__(self, master, on_submit, **kwargs):
        super().__init__(master, **kwargs)
        self.on_submit = on_submit
        self.can_continue = True

        # self.grid_columnconfigure(0, weight=1)
        # self.grid_rowconfigure((0,1,2,3), weight=1)
        
        # --- enter name ---
        # label
        self.label = TypingAnimator(self, 
                                    full_text="Hi from Tam! \nI have a surprise for you...",
                                    font=self.master.medium_font,
                                    width=300,
                                    height=150,
                                    delay=75,
                                    text_color='black')
        self.label.pack(expand=True, fill="both")
        
        # show entry and button widgets
        self.after(5000, self.show_widgets)

    def show_widgets(self):
        # --- entry widget ---
        # label
        self.label_name = ctk.CTkLabel(self, text="Please enter your name to see", font=self.master.small_font, text_color='black')
        self.label_name.pack(anchor="w", padx=30)
        
        # entry 
        self.entry = ctk.CTkEntry(self, font=self.master.small_font, text_color=TEXT["dark1"])
        self.entry.pack(padx=30, fill="x")

        # button 
        self.button = ctk.CTkButton(
                self, 
                text="Submit", 
                fg_color=BUTTON["bg"], 
                font=self.master.small_font, 
                hover_color=BUTTON["hover"], 
                text_color=BUTTON["text"],
                command=self.more_info,
                )
        self.button.pack(pady=10, padx=30, fill="x")
    
    def more_info(self):
        # grab name from entry widget
        self.name = self.entry.get()

        # input validation
        nice_text = self.validate_name() 

        if self.can_continue:
            # clean up space
            self.entry.destroy()
            self.label_name.destroy()
            self.button.destroy()

            # give more nice text 
            self.label_more = TypingAnimator(self, 
                                        full_text=nice_text+" And so, I would like to ask...",
                                        font=self.master.medium_font,
                                        width=300,
                                        height=150,
                                        delay=75,
                                        text_color='black')
            self.label_more.pack(pady=10)

            self.after(5000, self.display_button)


    def display_button(self):
        # include button to continue to question screen
        self.continue_button = ctk.CTkButton(
                self, 
                text="continue", 
                fg_color=BUTTON["bg"], 
                font=self.master.small_font, 
                hover_color=BUTTON["hover"], 
                text_color=BUTTON["text"],
                command=lambda n=self.name: self.submit_name(n))
        self.continue_button.pack(pady=10, padx=30, fill="x")


    def submit_name(self, name):
        if self.on_submit:
            self.on_submit(name)

    def error_name(self, event=None):
        self.label_name.configure(text="Sorry I can't find your name. Please try again.", font=self.master.small_font, text_color="red", wraplength=250)
        self.can_continue = False
        self.entry.bind("<Key>", self.clear_error)

    def clear_error(self, event=None):
        self.label_name.configure(text="Please enter your name to see", text_color="black")
        # print("clear")

    def load_text(self):
        path = resource_path("data/bridesmaids.json")
        with open(path) as file:
            data = json.load(file)
        return data

    def search(self, name):
        # load text 
        data = self.load_text()
        # search by name 
        brides = data.get('Bridesmaids', [])

        for bride in brides:
            if name.lower() == bride['first_name'].lower():
                return bride['words']
            elif name.lower() == bride['last_name'].lower():
                return bride['words']
            elif name.lower() == " ".join([bride['first_name'].lower(), bride['last_name'].lower()]):
                return bride['words']


        return None 

    def validate_name(self):
        self.can_continue = False

        name = self.entry.get().strip()
        
        if name == "":
            self.error_name()
            return None
        # else:
        #     self.clear_error()

        text = self.search(name)
        if text:
            self.can_continue = True
            if len(name.split())>1:
                self.name = name.split()[0][0].upper()+name.split()[0][1:].lower()
            else:
                self.name = name[0].upper()+name[1:].lower()
            return text 
        else:
            self.error_name()
            return None 

class MainWindow(ctk.CTkFrame):
    def __init__(self, master, username, **kwargs):
        super().__init__(master, **kwargs)
        self.username = username
        
        # grid layout
        self.set_gridlayout(self, 4, 3) 
        self.create_widgets()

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

        png_path = resource_path("assets/bride_waving.png")
        bride_img = ctk.CTkImage(light_image=Image.open(png_path), size=(200,200))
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
        name = self.username
        msg = f"{name}!\n\nWill you be my bridesmaid?!"
        welcome_msg = TypingAnimator(inner_board, full_text=msg, font=self.master.medium_font, width=300, height=150, text_color='black')
        welcome_msg.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        welcome_msg.grid_propagate(False)

        # ---- hearts  ----
        heart_frame = self.create_frames(row=1, col=0)
        self.set_gridlayout(heart_frame, 1, 3)
        heart_frame.configure(width=600, height=50)

        # dynamically add hearts to frame 
        for col in range(3):
            heart_path = resource_path("assets/heart_doodles.png")
            heart_img = ctk.CTkImage(light_image=Image.open(heart_path), size=(64,64))
            ctk.CTkLabel(heart_frame, image=heart_img, text="").grid(row=1, column=col, padx=10, pady=10)

        # ---- info ----
        info_frame = self.create_frames(row=2,col=0)
        self.set_gridlayout(info_frame, 1, 1)
        info_frame.configure(width=self.master.frame_width, height=self.master.frame_height)

        self.write_info(info_frame)

        # ---- buttons ----
        button_frame = self.create_frames(row=3, pady=(0,20))
        self.set_gridlayout(button_frame, 1, 2)
        button_frame.configure(width=600, height=20)

        yes_button = ctk.CTkButton(
                button_frame, 
                text="Yes!", 
                fg_color=BUTTON["bg"], 
                font=self.master.small_font, 
                hover_color=BUTTON["hover"], 
                text_color=BUTTON["text"],
                command=lambda: start_confetti(self)
                )
        yes_button.grid(row=3, column=0, padx=20, pady=0, sticky="ew")

        self.info_button = ctk.CTkButton(
                button_frame, 
                text="More Info", 
                fg_color=BUTTON["bg"], 
                font=self.master.small_font, 
                hover_color=BUTTON["hover"], 
                text_color=BUTTON["text"],
                command=lambda: self.press_info_btn(info_frame)
                )
        self.info_button.grid(row=3, column=1, padx=20, pady=0, sticky="ew")

    def write_info(self, parent):
        # -- create frame to store information
        inner_info_frame = self.write_frame(parent, text="", r=2, c=4, fg_color="transparent")

        # ---- add bridesmaid image ----
        # import sprites
        brides_path = resource_path("assets/bridesmaids/*.png")
        b = glob.glob(brides_path)
        
        # track sprites 
        self.sprites = []

        for i in range(len(b)):
            # name 
            name = os.path.basename(b[i])[:-4]

            # image size
            if name == "kortney":
                w = 120
                h = 165
            else:
                w = 120 
                h = 120 

            # image position
            x = 20 + i * 130 
            y = 100

            bridesmaid_img = ctk.CTkImage(light_image=Image.open(b[i]), size=(w,h))
            bridesmaid_img_label = ctk.CTkLabel(inner_info_frame, image=bridesmaid_img, text="")
            # bridesmaid_img_label.grid(row=0, column=i, padx=5, pady=(75,0))
            bridesmaid_img_label.place(x=x, y=y)
            
            if name.upper() == self.username.upper():
                # ctk.CTkLabel(inner_info_frame, text="You", font=self.master.small_font).grid(row=1, column=i, pady=(0,75))
                label = ctk.CTkLabel(inner_info_frame, text="You", font=self.master.small_font).place(x=x+(w//2)-10, y=y-50)

            # Each sprite gets its own state
            self.sprites.append({
                    "widget": bridesmaid_img_label,
                    "x": x,
                    "y": y,
                    "direction": 1,   # 1 = down, -1 = up
                    "speed": random.uniform(0.2, 0.5),   # each can move differently
                    })
            
            self.animate_image()

    def animate_image(self):
        try:
            for sprite in self.sprites:
                # range 90 and 110
                if sprite["y"] >= 110:
                    sprite["direction"] = -1
                elif sprite["y"] <= 90:
                    sprite["direction"] = 1

                sprite["y"] += sprite["direction"] * sprite["speed"]
                if str(sprite["widget"]):
                    sprite["widget"].place(x=sprite["x"], y=sprite["y"])

            self.animation_id = self.after(30, self.animate_image)

        except tk.TclError:
            # widget/frame already destroyed
            pass

    def write_frame(self, parent, text, r=1, c=1, fg_color=GREENS["frame3"]):
        # create the inner frame
        inner_info_frame = ctk.CTkFrame(
                master=parent, 
                fg_color=fg_color, 
                width=self.master.frame_width, 
                height=self.master.frame_height
                )
        inner_info_frame.grid(row=0, column=0, sticky="nsew", padx=self.master.frame_pad, pady=self.master.frame_pad)
        # set grid layout
        self.set_gridlayout(inner_info_frame, r, c)
        inner_info_frame.grid_propagate(False)  # lock inner size
        
        # add the message
        info_msg = self.add_msg(inner_info_frame, text=text)
        info_msg.grid(row=0,column=0, padx=0, pady=0)
        return inner_info_frame

    def press_info_btn(self, parent):    
        if not hasattr(parent, "click_count"):
            parent.click_count = 0
        parent.click_count += 1
    
        # clear old content in info_frame
        for widget in parent.winfo_children():
            widget.destroy()

        if self.animation_id:
            self.after_cancel(self.animation_id)

        if parent.click_count % 2 == 1:
            # Odd click → show "More Info"
            frame=self.write_frame(parent, text="Colors: Sage Green and Ivory\n--------\nExamples:\n1. BABARONI: Dusty Sage (Chiffon)\n2. Kennedy Blue: Sage (Chiffon)\n\nThere is no requirement to purchase from these websites. These are merely examples :) Let's get together to finalize things !!")
            
            self.info_button.configure(text="Back")
        else:
            # Even click → call write_info
            self.write_info(parent)
            self.info_button.configure(text="More Info")

    def add_msg(self, parent, text):
        info_msg = ctk.CTkLabel(
            parent, 
            text=text, 
            font=self.master.small_font, 
            wraplength=500, 
            justify="center",
            anchor="center"
            )
        return info_msg


if __name__ == "__main__":
    app = App()
    app.mainloop()

