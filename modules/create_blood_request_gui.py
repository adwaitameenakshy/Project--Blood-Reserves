import customtkinter as ctk

from tkinter import messagebox

from modules.create_blood_request import (
    BLOOD_GROUPS,
    create_blood_request
)


class CreateBloodRequestFrame(
    ctk.CTkFrame
):

    def __init__(
            self,
            master,
            hospital_data
    ):

        super().__init__(master)

        self.master = master
        self.hospital_data = hospital_data

        title = ctk.CTkLabel(

            self,

            text="🩸 Create Blood Request",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=20
        )

        back_btn = ctk.CTkButton(

            self,

            text="← Back",

            command=self.go_back

        )

        back_btn.pack(
            pady=(0, 10)
        )

        form = ctk.CTkFrame(
            self
        )

        form.pack(
            pady=20
        )

        ctk.CTkLabel(
            form,
            text="Blood Group"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )

        self.bg_combo = ctk.CTkOptionMenu(

            form,

            values=BLOOD_GROUPS

        )

        self.bg_combo.grid(
            row=0,
            column=1
        )

        ctk.CTkLabel(
            form,
            text="Units Required"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=10
        )

        self.units_entry = ctk.CTkEntry(
            form
        )

        self.units_entry.grid(
            row=1,
            column=1
        )

        ctk.CTkLabel(
            form,
            text="Priority"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=10
        )

        self.priority_combo = ctk.CTkOptionMenu(

            form,

            values=[
                "Low",
                "Medium",
                "High",
                "Critical"
            ]

        )

        self.priority_combo.grid(
            row=2,
            column=1
        )

        ctk.CTkLabel(
            form,
            text="Message"
        ).grid(
            row=3,
            column=0,
            padx=10,
            pady=10
        )

        self.message_box = ctk.CTkTextbox(

            form,

            width=350,

            height=120

        )

        self.message_box.grid(
            row=3,
            column=1
        )

        submit_btn = ctk.CTkButton(

            self,

            text="Create Request",

            command=self.submit

        )

        submit_btn.pack(
            pady=20
        )

    def go_back(self):

        

        self.master.show_hospital_dashboard(self.hospital_data)

    def submit(self):

        try:

            create_blood_request(

                self.hospital_data[
                    "hospital_id"
                ],

                self.bg_combo.get(),

                int(
                    self.units_entry.get()
                ),

                self.priority_combo.get(),

                self.message_box.get(
                    "1.0",
                    "end"
                ).strip()

            )

            messagebox.showinfo(

                "Success",

                "Blood Request Created"

            )

            self.go_back()

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )
