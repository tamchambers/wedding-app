import customtkinter as ctk 
import tkinter as tk
from PIL import Image 
import random

def start_confetti(root):
    # create overlay canvas
    overlay = tk.Canvas(window, bg=root.cget("bg"), highlightthickness=0)
    overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
    
    # drop in confetti
    print('initializing particles')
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
            print('moving...')
            self.x += self.speed_x
            self.y += self.speed_y
            self.speed_y += 0.05 # gravity
            overlay.move(self.id, self.speed_x, self.speed_y)
        
            if self.y > overlay.winfo_height() + 10:
                overlay.delete(self.id)
                return False
            return True

    def start_particles():
        print('making particles...')
        width = overlay.winfo_width()
        
        # make confetti burst 
        colors = ["#FF5E5B", "#FFBA08", "#3A86FF", "#8338EC", "#FB5607", "#FF006E"]

        for _ in range(25):
            x = random.randint(20, max(width - 20, 20))
            size = random.randint(5, 10)
            color = random.choice(colors)
            particles.append(Particle(x, 0, size, color))

        def animate():
            print('animating...')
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
        print("Frames loaded:", len(self.frames))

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
        
        print(f"current frame = {self.current_frame}")
        print(f"counter = {self.counter}")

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
        print("animation stopped")

def yes_yes_press(root):
    # create overlay canvas
    overlay = tk.Canvas(window, bg=root.cget("bg"), highlightthickness=0)
    overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

    # create and start animation
    animator = GifAnimator(overlay, "assets/sample_gif.gif", num_cycles=5, delay=50)
    overlay.after(20, animator.start)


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

# top level canvas


# widgets
frame1 = ctk.CTkFrame(
        window, 
        fg_color="#8baa89"
        ).grid(row=0, column=0, columnspan=3, sticky="nsew")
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
heart_frame = ctk.CTkFrame(
        window, 
        width=600, 
        height=100, 
        fg_color="#8baa89" 
        )
heart_frame.grid(row=1, column=0, columnspan=3, sticky="nsew")
heart_frame.grid_columnconfigure(0, weight=1)
heart_frame.grid_columnconfigure(1, weight=1)
heart_frame.grid_columnconfigure(2, weight=1)

for col in range(3):
    heart_img = ctk.CTkImage(light_image=Image.open("assets/heart_doodles.png"), size=(64,64))
    ctk.CTkLabel(heart_frame, image=heart_img, text="").grid(row=1, column=col, padx=0, pady=0)

# question (row 2)
question_frame = ctk.CTkFrame(
        window, 
        fg_color="#8baa89" 
        )
question_frame.grid(row=2, column=0, columnspan=3, sticky="nsew")
question_frame.grid_columnconfigure(0, weight=1)
question_frame.grid_columnconfigure(1, weight=1)
question_frame.grid_columnconfigure(2, weight=1)
question_msg = ctk.CTkLabel(
        question_frame, 
        text="Will you be my bridesmaid?", 
        font=large_font, 
        wraplength=500, 
        justify="center",
        anchor="center")
question_msg.grid(row=2,column=0, columnspan=3, padx=5, pady=5)

# buttons
button_frame = ctk.CTkFrame(
        window, 
        width=600, 
        height=100, 
        fg_color="#8baa89" 
        )
button_frame.grid(row=3, column=0, columnspan=3, sticky="nsew")
button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)

yes_button = ctk.CTkButton(
        button_frame, 
        text="Yes!", 
        fg_color="#eef3ee", 
        font=small_font, 
        hover_color="#5f7d54", 
        text_color="#0e120c",
        command=lambda: start_confetti(window))
yes_button.grid(row=3, column=0, padx=20, pady=20, sticky="ew")

yes_yes_button = ctk.CTkButton(
        button_frame, 
        text="Hell Yeah!!!", 
        fg_color="#eef3ee", 
        font=small_font, 
        hover_color="#5f7d54", 
        text_color="#0e120c",
        command=lambda: yes_yes_press(window))
yes_yes_button.grid(row=3, column=1, padx=20, pady=20, sticky="ew")

# run app 
window.mainloop()

