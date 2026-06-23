import customtkinter as ctk

from tkinter import messagebox

from modules.hospital_login import (
    hospital_login
)

from modules.sessions_manager import (
    save_session
)


class HospitalLoginFrame(
    ctk.CTkFrame
):

    def __init__(
            self,
            master
    ):

        super().__init__(master)

        self.master = master

        container = ctk.CTkFrame(
            self,
            width=500,
            corner_radius=20
        )

        container.pack(
            expand=True
        )

        title = ctk.CTkLabel(

            container,

            text="🏥 Hospital Login",

            font=("Segoe UI", 30, "bold")

        )

        title.pack(
            pady=(25, 20)
        )

        ctk.CTkLabel(
            container,
            text="Hospital ID"
        ).pack(
            pady=(10, 5)
        )

        self.id_entry = ctk.CTkEntry(
            container,
            width=320
        )

        self.id_entry.pack()

        ctk.CTkLabel(
            container,
            text="Password"
        ).pack(
            pady=(15, 5)
        )

        self.password_entry = ctk.CTkEntry(
            container,
            width=320,
            show="*"
        )

        self.password_entry.pack()

        self.show_password_var = ctk.StringVar(
            value="off"
        )

        show_password = ctk.CTkCheckBox(

            container,

            text="Show Password",

            variable=self.show_password_var,

            onvalue="on",

            offvalue="off",

            command=self.toggle_password

        )

        show_password.pack(
            pady=(10, 0)
        )

        self.password_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.remember_var = ctk.StringVar(
            value="Yes"
        )

        remember_box = ctk.CTkCheckBox(

            container,

            text="Remember Me",

            variable=self.remember_var,

            onvalue="Yes",

            offvalue="No"

        )

        remember_box.pack(
            pady=10
        )

        login_btn = ctk.CTkButton(

            container,

            text="LOGIN",

            width=250,

            height=45,

            command=self.login

        )

        login_btn.pack(
            pady=15
        )

        back_btn = ctk.CTkButton(

            container,

            text="← Back",

            width=180,

            command=master.show_login_page

        )

        back_btn.pack(
            pady=(0, 20)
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

            hospital_id = self.id_entry.get().strip()

            password = self.password_entry.get().strip()

            if not hospital_id:

                messagebox.showerror(
                    "Error",
                    "Please enter your Hospital ID."
                )

                return

            if not password:

                messagebox.showerror(
                    "Error",
                    "Please enter your password."
                )

                return

            hospital = hospital_login(

                hospital_id,

                password

            )

            if not hospital:

                messagebox.showerror(

                    "Login Failed",

                    "Invalid Hospital ID or Password."

                )

                return

            if self.remember_var.get() == "Yes":

                save_session(

                    "hospital",

                    hospital["hospital_id"]

                )

            self.master.show_hospital_dashboard(
                hospital
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )