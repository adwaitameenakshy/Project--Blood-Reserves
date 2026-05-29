import tkinter as tk
from notifications import create_notification

def open_hospital_dashboard(user):
    win = tk.Toplevel()
    win.title("Hospital Dashboard")
    win.geometry("600x400")
    win.configure(bg="lightgreen")

    tk.Label(win, text=f"HOSPITAL: {user['name']}", font=("Arial", 16, "bold")).pack()

    def request_blood():
        def send():
            blood = entry.get()
            create_notification("ALL_DONORS", f"Hospital {user['name']} needs {blood} blood")
            top.destroy()

        top = tk.Toplevel(win)
        tk.Label(top, text="Blood Group").pack()
        entry = tk.Entry(top)
        entry.pack()
        tk.Button(top, text="SEND", command=send).pack()

    tk.Button(win, text="Request Blood", command=request_blood).pack(pady=5)
    tk.Button(win, text="Sign Out", command=win.destroy).pack(pady=5)
