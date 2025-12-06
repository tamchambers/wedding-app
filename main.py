import customtkinter as ctk
from weddingApp.configs import WINDOW, GREENS, WIDGET_INFO 
from weddingApp.weddingApp import MainWindow, EntryWindow
from weddingApp.utilities.helpers import on_resize
from tkinter import font as tkfont
ctk.set_appearance_mode("light")


class App(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=GREENS["bg"])

        # window setup
        self.geometry(f"{WINDOW['width']}x{WINDOW['height']}")
        self.title("Hi!")
        self.resizable(False, False)
        self.minsize(WINDOW['width'], WINDOW['height'])

        # font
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


if __name__ == "__main__":
    app = App()
    app.mainloop()

