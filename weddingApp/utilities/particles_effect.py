import random
import tkinter as tk 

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

