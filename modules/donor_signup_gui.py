import customtkinter as ctk

from tkinter import messagebox

from tkcalendar import DateEntry
from datetime import date

from modules.database import fetch_one

from modules.donor_signup import (
    BLOOD_GROUPS,
    register_donor,
    calculate_age
)


class DonorSignupFrame(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.master = master

        title = ctk.CTkLabel(
            self,
            text="Donor Registration",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(pady=15)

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

        add_label("Full Name")

        self.name_entry = ctk.CTkEntry(
            self.scroll,
            width=350
        )

        self.name_entry.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Date Of Birth")

        self.dob_picker = DateEntry(
            self.scroll,
            width=20
        )

        self.dob_picker.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Gender")

        self.gender_combo = ctk.CTkOptionMenu(
            self.scroll,
            values=[
                "Male",
                "Female",
                "Other"
            ]
        )

        self.gender_combo.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Blood Group")

        self.bg_combo = ctk.CTkOptionMenu(
            self.scroll,
            values=BLOOD_GROUPS
        )

        self.bg_combo.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Weight (kg)")

        self.weight_entry = ctk.CTkEntry(
            self.scroll
        )

        self.weight_entry.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Phone Number")

        self.phone_entry = ctk.CTkEntry(
            self.scroll
        )

        self.phone_entry.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Email")

        self.email_entry = ctk.CTkEntry(
            self.scroll
        )

        self.email_entry.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Password")

        self.password_entry = ctk.CTkEntry(
            self.scroll,
            show="*"
        )

        self.password_entry.grid(
            row=row,
            column=1,
            pady=8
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
            column=1,
            pady=8
        )

        next_row()

        add_label("Aadhaar (Optional)")

        self.aadhaar_entry = ctk.CTkEntry(
            self.scroll
        )

        self.aadhaar_entry.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        add_label("Medical Conditions")

        self.medical_box = ctk.CTkTextbox(
            self.scroll,
            width=350,
            height=80
        )

        self.medical_box.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

        self.first_time_var = ctk.BooleanVar()

        self.first_time_checkbox = ctk.CTkCheckBox(
            self.scroll,
            text="I have never donated blood before",
            variable=self.first_time_var
        )

        self.first_time_checkbox.grid(
            row=row,
            column=1,
            pady=8,
            sticky="w"
        )

        next_row()

        add_label("Last Donation Date")

        self.last_donation_picker = DateEntry(
            self.scroll,
            width=20
        )

        self.last_donation_picker.grid(
            row=row,
            column=1,
            pady=8
        )

        next_row()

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

    def register(self):

        try:

            full_name = self.name_entry.get().strip()

            if not full_name:

                raise Exception(
                    "Full name is required."
                )

            dob = self.dob_picker.get_date()

            age = calculate_age(dob)

            if age < 18 or age > 65:

                raise Exception(
                    "Age must be between 18 and 65."
                )

            weight = float(
                self.weight_entry.get()
            )

            if weight <= 0:

                raise Exception(
                    "Enter a valid weight."
                )

            if weight < 45:

                raise Exception(
                    "Minimum weight is 45 kg."
                )

            phone = self.phone_entry.get().strip()

            if not phone.isdigit():

                raise Exception(
                    "Phone number must contain digits only."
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

            aadhaar = self.aadhaar_entry.get().strip()

            if aadhaar:

                if not aadhaar.isdigit():

                    raise Exception(
                        "Aadhaar must contain digits only."
                    )

                if len(aadhaar) != 12:

                    raise Exception(
                        "Aadhaar must contain exactly 12 digits."
                    )

            if self.first_time_var.get():

                last_donation_date = None

            else:

                last_donation_date = (
                    self.last_donation_picker.get_date()
                )

                if last_donation_date > date.today():

                    raise Exception(
                        "Last donation date cannot be in the future."
                    )

            donor_id = register_donor(

                full_name,

                dob,

                self.gender_combo.get(),

                self.bg_combo.get(),

                weight,

                phone,

                email,

                password,

                address,

                aadhaar,

                self.medical_box.get(
                    "1.0",
                    "end"
                ).strip(),

                last_donation_date

            )

            messagebox.showinfo(
                "Success",
                f"Registered Successfully\n\n{donor_id}"
            )

            donor_data = fetch_one(

                """
                SELECT *
                FROM donor_table
                WHERE donor_id=%s
                """,

                (donor_id,)
            )

            self.master.show_donor_dashboard(
                donor_data
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )
