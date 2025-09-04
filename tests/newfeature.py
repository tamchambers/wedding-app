import customtkinter as ctk

# Entry screen
class BuildWindow(ctk.CTkFrame):
    def __init__(self, master, on_submit, **kwargs):
        super().__init__(master, **kwargs)
        self.on_submit = on_submit

        self.label = ctk.CTkLabel(self, text="Enter your name:")
        self.label.pack(pady=10)

        self.entry = ctk.CTkEntry(self)
        self.entry.pack(pady=10)

        self.button = ctk.CTkButton(self, text="Submit", command=self.submit_name)
        self.button.pack(pady=10)

    def submit_name(self):
        name = self.entry.get()
        if self.on_submit:
            self.on_submit(name)


# Your existing app with multiple frames
class App(ctk.CTkFrame):
    def __init__(self, master, username, **kwargs):
        super().__init__(master, **kwargs)
        self.username = username

        # Example: multiple frames that behave differently
        self.frames = {}

        # Frame 1
        frame1 = ctk.CTkFrame(self)
        label1 = ctk.CTkLabel(frame1, text=f"Hello {self.username}, this is Frame 1")
        label1.pack(pady=20)
        self.frames["frame1"] = frame1

        # Frame 2
        frame2 = ctk.CTkFrame(self)
        label2 = ctk.CTkLabel(frame2, text="This is Frame 2")
        label2.pack(pady=20)
        self.frames["frame2"] = frame2

        # Navigation
        nav = ctk.CTkFrame(self)
        nav.pack(side="bottom", fill="x")
        ctk.CTkButton(nav, text="Show Frame 1", command=lambda: self.show_frame("frame1")).pack(side="left")
        ctk.CTkButton(nav, text="Show Frame 2", command=lambda: self.show_frame("frame2")).pack(side="left")

        # Start with frame1
        self.show_frame("frame1")

    def show_frame(self, name):
        for f in self.frames.values():
            f.pack_forget()
        self.frames[name].pack(expand=True, fill="both")


# The root window that orchestrates flow
class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Dynamic CTk App")
        self.geometry("500x400")

        # Start with the entry screen
        self.show_build_window()

    def show_build_window(self):
        self.clear_window()
        self.build_frame = BuildWindow(self, on_submit=self.show_app)
        self.build_frame.pack(expand=True, fill="both")

    def show_app(self, username):
        self.clear_window()
        self.app_frame = App(self, username)
        self.app_frame.pack(expand=True, fill="both")

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = MainApp()
    root.mainloop()
