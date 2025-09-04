import customtkinter as ctk
from setup import WINDOW, GREENS, WIDGET_INFO, BUTTON

class BuildWindow(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=GREENS["bg"])

        # window setup
        self.geometry(f"{WINDOW['width']}x{WINDOW['height']}")
        self.title("Hi!")
        
        # font
        self.small_font = ctk.CTkFont(family="Mynewhandwriting", size=30)
        self.medium_font = ctk.CTkFont(family="Mynewhandwriting", size=45)
        self.large_font = ctk.CTkFont(family="Mynewhandwriting", size=60)

        # widgets
        self.frame_width = WIDGET_INFO["width"]
        self.frame_height = WIDGET_INFO["height"]
        self.frame_pad = WIDGET_INFO["padding"]

        self.setup()
        self.create_widgets()

    def setup(self):
       pass 

    def create_widgets(self):
        pass

