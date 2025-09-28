import tkinter as tk 
import customtkinter as ctk 
from PIL import Image

import warnings
warnings.filterwarnings("ignore", message="CTkLabel Warning: Given image is not CTkImage*")

class GifAnimator:
    def __init__(self, root, gif_path, num_cycles=3, delay=50):
        self.root = root                # root canvas 
        self.gif_path = gif_path        # path to gif
        self.num_cycles = num_cycles    # number of times to loop gif
        self.delay = delay              # gif delay

        self.frames = []
        self.current_frame = 0
        self.counter = 0                # used to counter number of times gif has played
        self.loop = None

        self.load_frames()

        # gif label
        self.gif_label = ctk.CTkLabel(root, text="")
        self.gif_label.place(relx=0.5, rely=0.5, anchor="center")
    
    def load_frames(self, width=None, height=None):
        # load gif frames
        gif_img = Image.open(self.gif_path)
        total_frames = gif_img.n_frames

        for i in range(total_frames):
            frame = tk.PhotoImage(file=self.gif_path, format= f"gif -index {i}")
            self.frames.append(frame)
    
    def start(self):
        self.animate()
    
    def animate(self):
        # gifs have to be displayed frame by frame in order to create the animation
        # show current frame and update it
        self.gif_label.configure(image=self.frames[self.current_frame])
        self.current_frame += 1

        # if at the end of the frames
        if self.current_frame == len(self.frames):
            # reset current_frame and update the counter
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
        self.full_text = full_text      # all text to animate
        self.delay = delay              # typing delay
        self.char_index = 0             # index for text
        self.typing_job = None          # helps control typing 
        self.start()

    def start(self):
        # label starts out blank
        self.configure(text="")
        self.char_index = 0 
        # add next character (add the start, its the first letter)
        self.type_next_char()

    def type_next_char(self):
        # if there is still more text to type
        if self.char_index < len(self.full_text):
            # update label with next character in the text
            self.configure(text=self.cget("text") + self.full_text[self.char_index])
            
            next_char = self.full_text[self.char_index]
            # pause longer at breakpoints in text
            if next_char == "\n":
                pause = 300
            else:
                pause = self.delay

            # update the char_index to get the next letter
            self.char_index += 1
            # update typing_job to continue add next character
            self.typing_job = self.after(pause, self.type_next_char)
        else:
            return

    def stop(self):
        if self.typing_job:
            self.after_cancel(self.typing_job)
            self.typing_job = None



