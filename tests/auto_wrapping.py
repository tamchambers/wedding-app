
import customtkinter as ctk

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

def auto_wrap_labels(widget):
    """Recursively update wraplength for all CTkLabels based on their parent frame width."""
    for child in widget.winfo_children():
        if isinstance(child, ctk.CTkLabel):
            parent_width = child.master.winfo_width()
            if parent_width > 1:  # Avoid wraplength=0 before rendering
                child.configure(wraplength=parent_width - 20)
        elif child.winfo_children():
            auto_wrap_labels(child)

def on_resize(event):
    auto_wrap_labels(root)  # Always start recursion from root

# ---- Build GUI ----
root = ctk.CTk()
root.title("CustomTkinter Auto-Wrapping Labels")
root.geometry("700x500")
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

# Outer frame
outer_frame = ctk.CTkFrame(root, fg_color="#8baa89")
outer_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
outer_frame.grid_rowconfigure(0, weight=1)
outer_frame.grid_columnconfigure(0, weight=1)

# Inner frame
inner_frame = ctk.CTkFrame(outer_frame, fg_color="#acc2ab")
inner_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
inner_frame.grid_rowconfigure(0, weight=1)
inner_frame.grid_columnconfigure((0, 1), weight=1)

# Nested frame on left
left_frame = ctk.CTkFrame(inner_frame, fg_color="#eef3ee")
left_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

label1 = ctk.CTkLabel(left_frame, text="This is a very long sentence inside the left frame that should automatically wrap when you resize the window.")
label1.grid(row=0, column=0, sticky="w", padx=5, pady=5)

# Nested frame on right
right_frame = ctk.CTkFrame(inner_frame, fg_color="#eef3ee")
right_frame.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

label2 = ctk.CTkLabel(right_frame, text="Another long piece of text inside the right frame, also auto-wrapping based on the frame width.")
label2.grid(row=0, column=0, sticky="w", padx=5, pady=5)

# Even deeper nested frame inside right_frame
deep_frame = ctk.CTkFrame(right_frame, fg_color="#5f7d54")
deep_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)

label3 = ctk.CTkLabel(deep_frame, text="This label is inside a deeply nested frame and still wraps correctly.")
label3.grid(row=0, column=0, sticky="w", padx=5, pady=5)

# Bind resize event
root.bind("<Configure>", on_resize)

root.mainloop()
