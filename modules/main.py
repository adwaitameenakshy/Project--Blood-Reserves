import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from auth import login
from donor_dashboard import open_donor_dashboard
from hospital_dashboard import open_hospital_dashboard


root = tk.Tk()
root.title("Blood Bank")
root.geometry("600x500")
root.configure(bg="white")


# =========================
# HEADER
# =========================

title = tk.Label(
    root,
    text="BLOOD BANK",
    font=("Arial", 24, "bold"),
    bg="white"
)
title.pack(pady=10)

desc = tk.Label(
    root,
    text="A system for managing blood donation between donors and hospitals.",
    font=("Arial", 12),
    bg="white"
)
desc.pack(pady=5)


# =========================
# BUTTON ACTIONS
# =========================

def open_login():
    login_window = tk.Toplevel(root)
    login_window.title("Login")
    login_window.geometry("400x300")

    tk.Label(login_window, text="LOGIN", font=("Arial", 18, "bold")).pack(pady=10)

    tk.Label(login_window, text="ID").pack()
    entry_id = tk.Entry(login_window)
    entry_id.pack()

    tk.Label(login_window, text="Type").pack()

    user_type = tk.StringVar(value="donor")

    tk.Radiobutton(login_window, text="Donor", variable=user_type, value="donor").pack()
    tk.Radiobutton(login_window, text="Hospital", variable=user_type, value="hospital").pack()

    def do_login():
        user = login(user_type.get(), entry_id.get())

        if not user:
            messagebox.showerror("Error", "Invalid ID")
            return

        login_window.destroy()
        root.withdraw()

        if user_type.get() == "donor":
            open_donor_dashboard(user)
        else:
            open_hospital_dashboard(user)

    tk.Button(login_window, text="LOGIN", command=do_login).pack(pady=10)


def open_signup():
    signup_window = tk.Toplevel(root)
    signup_window.title("Signup")
    signup_window.geometry("400x300")

    def donor():
        signup_window.destroy()
        messagebox.showinfo("Info", "Use donor signup form module")

    def hospital():
        signup_window.destroy()
        messagebox.showinfo("Info", "Use hospital signup form module")

    tk.Button(signup_window, text="DONOR SIGN UP", command=donor).pack(pady=10)
    tk.Button(signup_window, text="HOSPITAL SIGN UP", command=hospital).pack(pady=10)


# =========================
# BUTTONS
# =========================

tk.Button(root, text="LOGIN", font=("Arial", 14), width=15, command=open_login).pack(pady=10)
tk.Button(root, text="SIGN UP", font=("Arial", 14), width=15, command=open_signup).pack(pady=10)


root.mainloop()
