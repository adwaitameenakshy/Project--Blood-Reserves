import tkinter as tk


def fade_in(window, step=0.05):
    alpha = window.attributes("-alpha")
    if alpha < 1:
        alpha += step
        window.attributes("-alpha", alpha)
        window.after(30, lambda: fade_in(window, step))


def shake(window, count=0):
    if count > 10:
        return

    x = window.winfo_x()
    y = window.winfo_y()

    offset = 5 if count % 2 == 0 else -5
    window.geometry(f"+{x + offset}+{y}")

    window.after(50, lambda: shake(window, count + 1))
