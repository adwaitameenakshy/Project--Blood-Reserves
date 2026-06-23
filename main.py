import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

from modules.utils import internet_available
from modules.config import *
from modules.donor_dashboard import DonorDashboard
from modules.donor_signup_gui import DonorSignupFrame
from modules.database import fetch_one
from modules.hospital_dashboard import HospitalDashboard
from modules.hospital_signup_gui import HospitalSignupFrame
from modules.donor_login_gui import DonorLoginFrame
from modules.hospital_login_gui import HospitalLoginFrame

# ==========================================
# APP SETTINGS
# ==========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

HEADER_RED = "#C62828"


# ==========================================
# MAIN APPLICATION
# ==========================================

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

        self.current_frame = None

        self.check_internet()
        self.monitor_internet()

        self.show_home_page()

    # ======================================
    # INTERNET CHECK
    # ======================================

    def check_internet(self):

        if not internet_available():

            messagebox.showerror(
                "Internet Required",
                "BloodBridge requires internet connection."
            )

            self.destroy()

    # ======================================
    # FRAME SWITCHING
    # ======================================

    def switch_frame(self, frame_class, *args, **kwargs):

        if self.current_frame is not None:
            self.current_frame.destroy()

        self.current_frame = frame_class(
            self,
            *args,
            **kwargs
        )

        self.current_frame.pack(
            fill="both",
            expand=True
            )
    # ======================================
    # NAVIGATION
    # ======================================

    def show_home_page(self):
        self.switch_frame(HomeFrame)

    def show_signup_page(self):
        self.switch_frame(SignupSelectionFrame)

    def show_login_page(self):
        self.switch_frame(LoginSelectionFrame)
        
    def show_donor_dashboard(
        self,
        donor_data
    ):

        fresh_data = fetch_one(

            """
            SELECT *
            FROM donor_table
            WHERE donor_id=%s
            """,

            (

                donor_data["donor_id"],

            )

        )

        self.switch_frame(

            DonorDashboard,

            fresh_data
    
        )
    def show_hospital_dashboard(
        self,
        hospital_data
    ):

        fresh_data = fetch_one(

            """
            SELECT *
            FROM hospital_table
            WHERE hospital_id=%s
            """,

            (

                hospital_data["hospital_id"],

            )

        )

        self.switch_frame(
    
            HospitalDashboard,

            fresh_data

        )
    def monitor_internet(self):

        if not internet_available():

            messagebox.showwarning(

                "Connection Lost",

                "Internet connection lost."
    
            )

        self.after(

            30000,

            self.monitor_internet

        )


# ==========================================
# COMMON HEADER
# ==========================================

class Header(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            height=70,
            fg_color=HEADER_RED,
            corner_radius=0
        )

        self.pack_propagate(False)

        try:

            logo_img = ctk.CTkImage(
                light_image=Image.open(LOGO_PATH),
                size=(45, 45)
            )

            logo = ctk.CTkLabel(
                self,
                image=logo_img,
                text=""
            )

            logo.pack(
                side="left",
                padx=15
            )

        except Exception:
            pass

        title = ctk.CTkLabel(
            self,
            text="BloodBridge",
            text_color="white",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(
            side="left",
            padx=5
        )


# ==========================================
# PART A
# HOME PAGE
# ==========================================

class HomeFrame(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        main_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        main_frame.pack(
            fill="both",
            expand=True
        )

        # LOGO

        try:

            logo_img = ctk.CTkImage(
                light_image=Image.open(LOGO_PATH),
                size=(180, 180)
            )

            logo = ctk.CTkLabel(
                main_frame,
                image=logo_img,
                text=""
            )

            logo.pack(
                pady=(30, 10)
            )

        except Exception:
            pass

        # TITLE

        title = ctk.CTkLabel(
            main_frame,
            text="BloodBridge",
            font=("Segoe UI", 34, "bold")
        )

        title.pack()

        # TAGLINE

        tagline = ctk.CTkLabel(
            main_frame,
            text="Bridging Blood, Saving Lives.",
            font=("Segoe UI", 16, "italic")
        )

        tagline.pack(
            pady=(0, 20)
        )

        # DESCRIPTION

        try:

            with open(
                DESCRIPTION_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                desc = file.read()

        except:

            desc = "BloodBridge"

        desc_label = ctk.CTkLabel(
            main_frame,
            text=desc,
            wraplength=900,
            justify="center"
        )

        desc_label.pack(
            padx=20,
            pady=10
        )

        # BUTTONS

        signup_btn = ctk.CTkButton(
            main_frame,
            text="SIGN UP",
            width=250,
            height=50,
            command=master.show_signup_page
        )

        signup_btn.pack(
            pady=(25, 10)
        )

        login_btn = ctk.CTkButton(
            main_frame,
            text="LOGIN",
            width=250,
            height=50,
            command=master.show_login_page
        )

        login_btn.pack()


# ==========================================
# PART B
# SIGNUP PAGE
# ==========================================

class SignupSelectionFrame(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        header = Header(self)
        header.pack(
            fill="x"
        )

        body = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        body.pack(
            expand=True
        )

        title = ctk.CTkLabel(
            body,
            text="SIGN UP",
            font=("Segoe UI", 30, "bold")
        )

        title.pack(
            pady=(40, 30)
        )

        hospital_btn = ctk.CTkButton(
            body,
            text="🏥 Hospital Sign Up",
            width=320,
            height=55,
            command=self.hospital_signup
        )

        hospital_btn.pack(
            pady=10
        )

        donor_btn = ctk.CTkButton(
            body,
            text="👤 Donor Sign Up",
            width=320,
            height=55,
            command=self.donor_signup
        )

        donor_btn.pack(
            pady=10
        )

        home_btn = ctk.CTkButton(
            body,
            text="🏠 Home",
            width=220,
            command=master.show_home_page
        )

        home_btn.pack(
            pady=35
        )

    def hospital_signup(self):

        self.master.switch_frame(
            HospitalSignupFrame
        )

    def donor_signup(self):

        self.master.switch_frame(
            DonorSignupFrame
        )


# ==========================================
# PART C
# LOGIN PAGE
# ==========================================

class LoginSelectionFrame(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        header = Header(self)
        header.pack(
            fill="x"
        )

        body = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        body.pack(
            expand=True
        )

        title = ctk.CTkLabel(
            body,
            text="LOGIN",
            font=("Segoe UI", 30, "bold")
        )

        title.pack(
            pady=(40, 30)
        )

        hospital_btn = ctk.CTkButton(
            body,
            text="🏥 Hospital Login",
            width=320,
            height=55,
            command=self.hospital_login
        )

        hospital_btn.pack(
            pady=10
        )

        donor_btn = ctk.CTkButton(
            body,
            text="👤 Donor Login",
            width=320,
            height=55,
            command=self.donor_login
        )

        donor_btn.pack(
            pady=10
        )

        home_btn = ctk.CTkButton(
            body,
            text="🏠 Home",
            width=220,
            command=master.show_home_page
        )

        home_btn.pack(
            pady=35
        )

    def hospital_login(self):

        self.master.switch_frame(
            HospitalLoginFrame
        )

    def donor_login(self):

        self.master.switch_frame(
            DonorLoginFrame
        )


# ==========================================
# RUN APP
# ==========================================

if __name__ == "__main__":

    app = BloodBridgeApp()

    app.mainloop()
