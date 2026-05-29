import tkinter as tk
from notifications import get_notifications

def open_donor_dashboard(user):
    win = tk.Toplevel()
    win.title("Donor Dashboard")
    win.geometry("600x400")
    win.configure(bg="lightcoral")

    tk.Label(win, text=f"DONOR: {user['name']}", font=("Arial", 16, "bold")).pack()

    def show_notifications():
        notes = get_notifications(user["donor_id"])

        top = tk.Toplevel(win)

        for n in notes:
            tk.Label(top, text=n["message"]).pack()

    tk.Button(win, text="Notifications", command=show_notifications).pack(pady=5)
    tk.Button(win, text="Sign Out", command=win.destroy).pack(pady=5)
