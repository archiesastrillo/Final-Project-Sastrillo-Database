import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import db_utils
from gui_dashboard import open_dashboard

def start_login(root):
    root.title("Barangay Profiling System")
    root.geometry("900x560")
    root.resizable(False, False)
    ok = db_utils.init_db()
    if not ok:
        messagebox.showerror("Error", "Database initialization failed.")
        root.destroy()
        return

    left = tk.Frame(root, width=420, height=560)
    left.pack(side="left", fill="both")
    img_path = os.path.join(os.path.dirname(__file__), "barangayhall.webp")
    if os.path.exists(img_path):
        img = Image.open(img_path).resize((420,560))
        bg = ImageTk.PhotoImage(img)
        tk.Label(left, image=bg).pack(fill="both", expand=True)
        tk.Label.left_img = bg
    else:
        tk.Label(left, text="Barangay Profiling System", font=("Arial",22,"bold"),
                 fg="white", bg="#2c3e50").pack(fill="both", expand=True)

    right = tk.Frame(root, bg="#3d6738")
    right.pack(side="right", fill="both", expand=True)

    tk.Label(right, text="Login", font=("Arial",20,"bold"), bg="#3d6738").pack(pady=20)
    tk.Label(right, text="Username", bg="#3d6738").pack()
    username = tk.Entry(right, width=30)
    username.pack(pady=5)
    tk.Label(right, text="Password", bg="#3d6738").pack()
    password = tk.Entry(right, width=30, show="*")
    password.pack(pady=5)

    def login():
        if db_utils.verify_user(username.get(), db_utils.hash_password(password.get())):
            messagebox.showinfo("Login","Login successful!")
            root.withdraw()
            open_dashboard(root, username.get())
        else:
            messagebox.showerror("Error","Invalid username or password!")

    tk.Button(right, text="Login", bg="#4CAF50", fg="white", width=15, command=login).pack(pady=20)