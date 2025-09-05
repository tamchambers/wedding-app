import customtkinter as ctk 

def auto_wrap_labels(widget):
    """Recursively update wraplength for all CTkLabels"""
    for child in widget.winfo_children():
        # print(f"Checking: {child} ({child.__class__.__name__})")

        # if its a CTkLabel, set wraplength
        if isinstance(child, ctk.CTkLabel):
            parent_width = child.master.winfo_width()
            if parent_width > 1:
                child.configure(wraplength=parent_width - 20)
        
        # if this widget has childen, resume scan
        elif child.winfo_children():
            auto_wrap_labels(child)

def on_resize(event, window):
    auto_wrap_labels(window)
