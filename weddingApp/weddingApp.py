import tkinter as tk 
import customtkinter as ctk 
from PIL import Image
import json 
from weddingApp.utilities.animators import GifAnimator, TypingAnimator
from weddingApp.utilities.particles_effect import start_confetti
from weddingApp.configs import GREENS, BUTTON, TEXT
import glob
import os
import random


class EntryWindow(ctk.CTkFrame):
    def __init__(self, master, on_submit, **kwargs):
        super().__init__(master, **kwargs)
        self.on_submit = on_submit
        self.can_continue = True

        # opening hello label
        self.label = TypingAnimator(self, 
                                    full_text="Hi!!\nI have a surprise for you...",
                                    font=self.master.medium_font,
                                    width=300,
                                    height=150,
                                    delay=75)
        self.label.pack(expand=True, fill="both")
        
        # show entry and button widgets
        self.after(5000, self.show_widgets)

    def show_widgets(self):
        # NAME ENTRY WIDGET
        # label
        self.label_name = ctk.CTkLabel(self, text="Please enter your name to see", font=self.master.small_font)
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
                                        delay=75)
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
        # entry validation message for entering bridesmaids names 
        self.label_name.configure(text="Sorry I can't find your name. Please try again.", font=self.master.small_font, text_color="red", wraplength=250)
        self.can_continue = False
        self.entry.bind("<Key>", self.clear_error)

    def clear_error(self, event=None):
        self.label_name.configure(text="Please enter your name to see", text_color="black")
 
    def load_text(self):
        with open('data/bridesmaids.json', 'r') as file:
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

        # search if the entered name is found in the bridesmaids.json file 
        text = self.search(name)
        if text:
            self.can_continue = True
            # ensuring that first letter of name is capitalized before storing for later use
            if len(name.split())>1:
                self.name = name.split()[0][0].upper()+name.split()[0][1:].lower()
            else:
                self.name = name[0].upper()+name[1:].lower()
            return text 
        else:
            # entered name is not found in the bridesmaids.json file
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
        # generalized function that handles creation of frames (basis for this customtkinter project)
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
        frame1 = self.create_frames(0,0)
        self.set_gridlayout(frame1, 1, 2)
        frame1.configure(width=600, height=250)

        # BRIDE WAVING IMAGE
        bride_img = ctk.CTkImage(light_image=Image.open("assets/bride_waving.png"), size=(200,200))
        bride_img_label = ctk.CTkLabel(frame1, image=bride_img, text="")
        bride_img_label.grid(row=0, column=0, padx=10, pady=10)

        # WELCOME MESSAGE 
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
        welcome_msg = TypingAnimator(inner_board, full_text=msg, font=self.master.medium_font, width=300, height=150)
        welcome_msg.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        welcome_msg.grid_propagate(False)

        # HEARTS IMAGES 
        heart_frame = self.create_frames(row=1, col=0)
        self.set_gridlayout(heart_frame, 1, 3)
        heart_frame.configure(width=600, height=50)

        # dynamically add hearts to frame 
        for col in range(3):
            heart_img = ctk.CTkImage(light_image=Image.open("assets/heart_doodles.png"), size=(64,64))
            ctk.CTkLabel(heart_frame, image=heart_img, text="").grid(row=1, column=col, padx=10, pady=10)

        # BRIDESMAIDS INFORMATION FRAME
        info_frame = self.create_frames(row=2,col=0)
        self.set_gridlayout(info_frame, 1, 1)
        info_frame.configure(width=self.master.frame_width, height=self.master.frame_height)

        self.write_info(info_frame)

        # BUTTONS
        button_frame = self.create_frames(row=3, pady=(0,20))
        self.set_gridlayout(button_frame, 1, 2)
        button_frame.configure(width=600, height=20)
        
        # yes button 
        # (NOTE: if would be cool to add a way to notify you after someone clicks yes!)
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

        # button that calls press_info_btn() to display more information for the bridemaids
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
        # This is the default view under the hearts images 
        # create frame to store images
        inner_info_frame = self.write_frame(parent, text="", r=2, c=4, fg_color="transparent")

        # add all bridesmaids images
        # import sprites
        b = glob.glob("assets/bridesmaids/*.png")
        
        # initialize to track sprites info
        self.sprites = []

        for i in range(len(b)):
            # get name from glob.glob filenames
            name = os.path.basename(b[i])[:-4]

            # image size
            # (arbitrary, based on size of images)
            if name == "kortney":
                w = 120
                h = 165
            else:
                w = 120 
                h = 120 

            # image position
            # (arbitrary, based on size of images and frame borders)
            x = 20 + i * 130 
            y = 100
            
            # add bridesmaids image
            bridesmaid_img = ctk.CTkImage(light_image=Image.open(b[i]), size=(w,h))
            bridesmaid_img_label = ctk.CTkLabel(inner_info_frame, image=bridesmaid_img, text="")
            bridesmaid_img_label.place(x=x, y=y)
            
            if name.upper() == self.username.upper():
                # add label next to the image representing the user
                label = ctk.CTkLabel(inner_info_frame, text="You", font=self.master.small_font).place(x=x+(w//2)-10, y=y-50)

            # update self.sprites with information for each bridesmaid image
            self.sprites.append({
                    "widget": bridesmaid_img_label,
                    "x": x,
                    "y": y,
                    "direction": 1,   # 1 = down, -1 = up
                    "speed": random.uniform(0.2, 0.5),   # each can move differently (arbitrary)
                    })
            
            # call animate for bridesmaid
            self.animate_image()

    def animate_image(self):
        # This function "animates" the bridesmaids images by moving them up and down at a random speed. It is a helper to write_info()
        try:
            for sprite in self.sprites:
                # amount image moves up and down (range 90 to 110)
                # this has to be within the border of the frame to look nice
                if sprite["y"] >= 110:
                    sprite["direction"] = -1
                elif sprite["y"] <= 90:
                    sprite["direction"] = 1

                sprite["y"] += sprite["direction"] * sprite["speed"]
                if str(sprite["widget"]):
                    sprite["widget"].place(x=sprite["x"], y=sprite["y"])
            
            # storing in animation_id so that we can kill this operation later if we need to
            self.animation_id = self.after(30, self.animate_image)

        except tk.TclError:
            # widget/frame already destroyed
            pass

    def write_frame(self, parent, text, r=1, c=1, fg_color=GREENS["frame3"]):
        # This is a helper function used by press_info_btn()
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


    def popup_animate_btn(self, root):
        # NOTE: currently not in use but shows how the gif animator can be implemented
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

        # if operation is still running, cancel it so that we can show new information
        if self.animation_id:
            self.after_cancel(self.animation_id)

        if parent.click_count % 2 == 1:
            # odd number clicks show "More Info" for the bridesmaid
            frame=self.write_frame(parent, text="Colors: Sage Green and Ivory\n--------\nExamples:\n1. Example 1\n2. Example 2\n\nThere is no requirement to purchase from these websites. These are merely examples :) Let's get together to finalize things !!")
            self.info_button.configure(text="Back")
        else:
            # even number clicks call the write_info function (default scene with bridesmaids images)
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





