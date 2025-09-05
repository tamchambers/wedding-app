import customtkinter as ctk
from weddingApp.configs import WINDOW, GREENS, WIDGET_INFO 
from weddingApp.weddingApp import MainWindow, EntryWindow
from weddingApp.utilities.helpers import on_resize

class App(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=GREENS["bg"])

        # window setup
        self.geometry(f"{WINDOW['width']}x{WINDOW['height']}")
        self.title("Hi!")
        self.resizable(False, False)
        
        # font
        self.small_font = ctk.CTkFont(family="Mynewhandwriting", size=30)
        self.medium_font = ctk.CTkFont(family="Mynewhandwriting", size=45)
        self.large_font = ctk.CTkFont(family="Mynewhandwriting", size=60)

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

