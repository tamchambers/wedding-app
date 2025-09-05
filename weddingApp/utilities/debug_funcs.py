import customtkinter as ctk 

# use cases: 
# window.after(1000, lambda: debug_sizes(outer_board))
# window.after(1000, lambda: debug_children(outer_board))

def debug_sizes(widget):
    print(widget, widget.winfo_width())
    for ch in widget.winfo_children():
        debug_sizes(ch)

def debug_children(widget):
    print(f"widget: {widget}")
    print(f"children:\n{widget.winfo_children()}")
    for child in widget.winfo_children():
        # print(child)
        if isinstance(child, ctk.CTkLabel):
            width = child.winfo_width()
            child.configure(wraplength=width - 20)
            # print("updating wrap length")
        elif child.winfo_children():
            debug_children(child)

