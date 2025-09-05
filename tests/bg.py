from tkinter import Tk, Canvas

def mouse(event=None):
    x = win.winfo_pointerx()
    y = win.winfo_pointery()
    canvas.create_oval(x-10,y-10,x+10,y+10,fill='red')
    win.after(10,mouse)

win = Tk()
win.overrideredirect(False)
win.state("zoomed")
win.lift()
win.wm_attributes("-topmost", True)
win.wm_attributes("-transparent", True)
canvas = Canvas(win,bg='white')
canvas.pack(side="top", expand=True, fill="both")
mouse()
win.mainloop()
