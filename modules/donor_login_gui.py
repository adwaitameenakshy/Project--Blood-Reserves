import customtkinter as ctk

from tkinter import messagebox

from modules.donor_login import (
    donor_login
)

from modules.sessions_manager import (
    save_session
)


class DonorLoginFrame(
    ctk.CTkFrame
):

    def __init__(
            self,
            master
    ):

        super().__init__(master)

        self.master = master

        title = ctk.CTkLabel(

            self,

            text="👤 Donor Login",

            font=("Segoe UI", 32, "bold")

        )

        title.pack(
            pady=(30, 10)
        )

        subtitle = ctk.CTkLabel(

            self,

            text="Welcome back to BloodBridge",

            font=("Segoe UI", 14)

        )

        subtitle.pack(
            pady=(0, 20)
        )

        login_card = ctk.CTkFrame(
            self,
            width=420,
            corner_radius=15
        )

        login_card.pack(
            pady=20
        )

        ctk.CTkLabel(

            login_card,

            text="Donor ID"

        ).pack(
            pady=(25, 5)
        )

        self.id_entry = ctk.CTkEntry(

            login_card,

            width=300

        )

        self.id_entry.pack()

        ctk.CTkLabel(

            login_card,

            text="Password"

        ).pack(
            pady=(15, 5)
        )

        self.password_entry = ctk.CTkEntry(

            login_card,

            width=300,

            show="*"

        )

        self.password_entry.pack()

        self.show_password_var = ctk.StringVar(
            value="off"
        )

        show_password = ctk.CTkCheckBox(

            login_card,

            text="Show Password",

            variable=self.show_password_var,

            onvalue="on",

            offvalue="off",

            command=self.toggle_password

        )

        show_password.pack(
            pady=(10, 0)
        )

        self.remember_var = ctk.StringVar(
            value="Yes"
        )

        remember_checkbox = ctk.CTkCheckBox(

            login_card,

            text="Keep me logged in",

            variable=self.remember_var,

            onvalue="Yes",

            offvalue="No"

        )

        remember_checkbox.pack(
            pady=(10, 15)
        )

        login_btn = ctk.CTkButton(

            login_card,

            text="LOGIN",

            width=250,

            height=40,

            command=self.login

        )

        login_btn.pack(
            pady=(0, 20)
        )

        self.password_entry.bind(

            "<Return>",

            lambda event:
            self.login()

        )

        back_btn = ctk.CTkButton(

            self,

            text="← Back",

            command=master.show_login_page

        )

        back_btn.pack(
            pady=15
        )

        self.id_entry.focus()

    def toggle_password(self):

        if self.show_password_var.get() == "on":

            self.password_entry.configure(
                show=""
            )

        else:

            self.password_entry.configure(
                show="*"
            )

    def login(self):

        try:

            donor_id = self.id_entry.get().strip()

            password = self.password_entry.get().strip()

            if not donor_id:

                messagebox.showerror(

                    "Error",

                    "Please enter your Donor ID."

                )

                return

            if not password:

                messagebox.showerror(

                    "Error",

                    "Please enter your password."

                )

                return

            donor = donor_login(

                donor_id,

                password

            )

            if not donor:

                messagebox.showerror(

                    "Login Failed",

                    "Invalid Donor ID or Password."

                )

                return

            if self.remember_var.get() == "Yes":

                save_session(

                    "donor",

                    donor["donor_id"]

                )

            self.master.show_donor_dashboard(
                donor
            )

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )