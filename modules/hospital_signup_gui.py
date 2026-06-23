import customtkinter as ctk

from tkinter import messagebox
from datetime import datetime

from modules.hospital_signup import (
    register_hospital
)

from modules.database import (
    fetch_one
)


class HospitalSignupFrame(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.master = master

        title = ctk.CTkLabel(

            self,

            text="Hospital Registration",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=15
        )

        self.scroll = ctk.CTkScrollableFrame(
            self,
            width=900,
            height=500
        )

        self.scroll.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.build_form()

    def build_form(self):

        row = 0

        def add_label(text):

            nonlocal row

            label = ctk.CTkLabel(
                self.scroll,
                text=text
            )

            label.grid(
                row=row,
                column=0,
                sticky="w",
                padx=10,
                pady=8
            )

        def next_row():

            nonlocal row
            row += 1

        add_label("Hospital Name")

        self.name_entry = ctk.CTkEntry(
            self.scroll,
            width=350
        )

        self.name_entry.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Registration ID")

        self.registration_entry = ctk.CTkEntry(
            self.scroll,
            width=350
        )

        self.registration_entry.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Hospital Type")

        self.type_combo = ctk.CTkOptionMenu(

            self.scroll,

            values=[
                "Government",
                "Private",
                "Multi Speciality",
                "Teaching",
                "Trust",
                "Blood Bank",
            ]

        )

        self.type_combo.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Year Established")

        self.year_entry = ctk.CTkEntry(
            self.scroll
        )

        self.year_entry.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Phone Number")

        self.phone_entry = ctk.CTkEntry(
            self.scroll
        )

        self.phone_entry.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Email")

        self.email_entry = ctk.CTkEntry(
            self.scroll
        )

        self.email_entry.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Password")

        self.password_entry = ctk.CTkEntry(
            self.scroll,
            show="*"
        )

        self.password_entry.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Address")

        self.address_box = ctk.CTkTextbox(
            self.scroll,
            width=350,
            height=100
        )

        self.address_box.grid(
            row=row,
            column=1
        )

        next_row()

        self.blood_bank_var = ctk.BooleanVar()

        self.bank_checkbox = ctk.CTkCheckBox(

            self.scroll,

            text="Hospital Has Blood Bank",

            variable=self.blood_bank_var,

            command=self.toggle_blood_bank

        )

        self.bank_checkbox.grid(
            row=row,
            column=1,
            sticky="w"
        )

        next_row()

        add_label("Blood Bank License Number")

        self.license_entry = ctk.CTkEntry(
            self.scroll
        )

        self.license_entry.grid(
            row=row,
            column=1
        )

        next_row()

        add_label("Blood Storage Capacity")

        self.capacity_entry = ctk.CTkEntry(
            self.scroll
        )

        self.capacity_entry.grid(
            row=row,
            column=1
        )

        next_row()

        self.toggle_blood_bank()

        register_btn = ctk.CTkButton(

            self.scroll,

            text="REGISTER",

            width=250,

            height=45,

            command=self.register

        )

        register_btn.grid(
            row=row,
            column=1,
            pady=25
        )

    def toggle_blood_bank(self):

        if self.blood_bank_var.get():

            self.license_entry.configure(
                state="normal"
            )

            self.capacity_entry.configure(
                state="normal"
            )

        else:

            self.license_entry.delete(
                0,
                "end"
            )

            self.capacity_entry.delete(
                0,
                "end"
            )

            self.license_entry.configure(
                state="disabled"
            )

            self.capacity_entry.configure(
                state="disabled"
            )

    def register(self):

        try:

            hospital_name = self.name_entry.get().strip()

            if not hospital_name:
                raise Exception("Hospital name is required.")

            registration_id = self.registration_entry.get().strip()

            if not registration_id:
                raise Exception("Registration ID is required.")

            phone = self.phone_entry.get().strip()

            if not phone.isdigit():
                raise Exception(
                    "Phone must contain digits only."
                )

            if len(phone) != 10:
                raise Exception(
                    "Phone number must contain exactly 10 digits."
                )

            email = self.email_entry.get().strip()

            if not email:
                raise Exception(
                    "Email is required."
                )

            if "@" not in email or "." not in email:
                raise Exception(
                    "Enter a valid email address."
                )

            password = self.password_entry.get()

            if len(password) < 6:
                raise Exception(
                    "Password must contain at least 6 characters."
                )

            address = self.address_box.get(
                "1.0",
                "end"
            ).strip()

            if not address:
                raise Exception(
                    "Address is required."
                )

            year = int(
                self.year_entry.get()
            )

            current_year = datetime.now().year

            if year < 1800 or year > current_year:
                raise Exception(
                    f"Year must be between 1800 and {current_year}."
                )

            hospital_type = self.type_combo.get()

            if self.blood_bank_var.get():

                license_number = self.license_entry.get().strip()

                if not license_number:
                    raise Exception(
                        "Blood bank license number is required."
                    )

                try:
                    capacity = int(
                        self.capacity_entry.get()
                    )
                except:
                    raise Exception(
                        "Storage capacity must be a number."
                    )

                if capacity <= 0:
                    raise Exception(
                        "Storage capacity must be greater than 0."
                    )

            else:

                license_number = ""
                capacity = 0

            hospital_id = register_hospital(

                hospital_name,

                registration_id,

                hospital_type,

                year,

                phone,

                email,

                password,

                address,

                "Yes"
                if self.blood_bank_var.get()
                else "No",

                license_number,

                capacity

            )

            hospital_data = fetch_one(

                """
                SELECT *
                FROM hospital_table
                WHERE hospital_id=%s
                """,

                (hospital_id,)

            )

            messagebox.showinfo(

                "Success",

                f"Hospital Registered\n\n{hospital_id}"

            )

            self.master.show_hospital_dashboard(
                hospital_data
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )
