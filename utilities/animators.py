import tkinter as tk 
import customtkinter as ctk 
from PIL import Image

import warnings
warnings.filterwarnings("ignore", message="CTkLabel Warning: Given image is not CTkImage*")

class GifAnimator:
    def __init__(self, root, gif_path, num_cycles=3, delay=50):
        self.root = root
        self.gif_path = gif_path
        self.num_cycles = num_cycles
        self.delay = delay

        self.frames = []
        self.current_frame = 0
        self.counter = 0
        self.loop = None

        self._load_frames()

        # gif label
        self.gif_label = ctk.CTkLabel(root, text="")
        # self.gif_label.grid(row=0, column=0, padx=20, pady=20)
        self.gif_label.place(relx=0.5, rely=0.5, anchor="center")
        # self.gif_label.lift() # bring above
    
    def _load_frames(self, width=None, height=None):
        """Load gif frames into memory"""
        gif_img = Image.open(self.gif_path)
        total_frames = gif_img.n_frames

        for i in range(total_frames):
            frame = tk.PhotoImage(file=self.gif_path, format= f"gif -index {i}")
            self.frames.append(frame)
    
    def start(self):
        self.animate()
    
    def animate(self):
        # show current frame
        self.gif_label.configure(image=self.frames[self.current_frame])
        self.current_frame += 1

        # end of cycle
        if self.current_frame == len(self.frames):
            self.current_frame = 0
            self.counter += 1
        
        # stop if reached cycle limit
        if self.counter >= self.num_cycles:
            self.stop()
            return
        # schedule next frame
        self.loop = self.root.after(self.delay, self.animate)

    def stop(self):
        if self.loop:
            self.root.after_cancel(self.loop)
        self.root.destroy()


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



