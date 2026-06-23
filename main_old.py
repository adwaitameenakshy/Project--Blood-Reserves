import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

from modules.utils import internet_available
from modules.config import *

# ==========================================
# APP SETUP
# ==========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class BloodBridgeApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(APP_NAME)

        self.geometry(
            f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
        )

        self.minsize(1000, 600)

        self.configure(
            fg_color=BACKGROUND
        )

        self.check_internet()

        self.create_home_page()

    # ======================================
    # INTERNET CHECK
    # ======================================

    def check_internet(self):

        if not internet_available():

            messagebox.showerror(
                "Internet Required",
                "BloodBridge requires an internet connection to start."
            )

            self.destroy()

    # ======================================
    # HOME PAGE
    # ======================================

    def create_home_page(self):

        main_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # -------------------------------
        # LOGO
        # -------------------------------

        logo_image = ctk.CTkImage(
            light_image=Image.open(LOGO_PATH),
            size=(180, 180)
        )

        logo_label = ctk.CTkLabel(
            main_frame,
            image=logo_image,
            text=""
        )

        logo_label.pack(
            pady=(10, 10)
        )

        # -------------------------------
        # TITLE
        # -------------------------------

        title_label = ctk.CTkLabel(
            main_frame,
            text=APP_NAME,
            font=("Segoe UI", 34, "bold")
        )

        title_label.pack(
            pady=(5, 10)
        )

        # -------------------------------
        # DESCRIPTION
        # -------------------------------

        try:

            with open(
                DESCRIPTION_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                description = file.read()

        except:

            description = (
                "BloodBridge connects hospitals "
                "and donors efficiently."
            )

        desc_label = ctk.CTkLabel(
            main_frame,
            text=description,
            wraplength=850,
            justify="center",
            font=("Segoe UI", 15)
        )

        desc_label.pack(
            pady=(0, 30)
        )

        # -------------------------------
        # BUTTONS
        # -------------------------------

        button_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        button_frame.pack()

        signup_btn = ctk.CTkButton(
            button_frame,
            text="SIGN UP",
            width=220,
            height=50,
            font=("Segoe UI", 18, "bold"),
            command=self.signup_page
        )

        signup_btn.grid(
            row=0,
            column=0,
            padx=20
        )

        login_btn = ctk.CTkButton(
            button_frame,
            text="LOGIN",
            width=220,
            height=50,
            font=("Segoe UI", 18, "bold"),
            command=self.login_page
        )

        login_btn.grid(
            row=0,
            column=1,
            padx=20
        )

    # ======================================
    # TEMP PAGES
    # ======================================

    def signup_page(self):

        messagebox.showinfo(
            "BloodBridge",
            "Signup Page Coming Next"
        )

    def login_page(self):

        messagebox.showinfo(
            "BloodBridge",
            "Login Page Coming Next"
        )


if __name__ == "__main__":

    app = BloodBridgeApp()

    app.mainloop()
