import customtkinter as ctk

from tkinter import messagebox

from tkcalendar import DateEntry

from modules.blood_camps import (
    create_camp
)


class CreateCampFrame(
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

            text="🏕 Create Camp",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=20
        )

        back_btn = ctk.CTkButton(

            self,

            text="← Back",

            width=150,

            command=self.go_back

        )

        back_btn.pack(
            pady=(0, 10)
        )

        form = ctk.CTkFrame(self)

        form.pack(
            pady=20
        )

        # CAMP NAME

        ctk.CTkLabel(
            form,
            text="Camp Name"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )

        self.name_entry = ctk.CTkEntry(
            form,
            width=300
        )

        self.name_entry.grid(
            row=0,
            column=1
        )

        # DATE

        ctk.CTkLabel(
            form,
            text="Camp Date"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=10
        )

        self.date_picker = DateEntry(
            form
        )

        self.date_picker.grid(
            row=1,
            column=1
        )

        # START TIME

        ctk.CTkLabel(
            form,
            text="Start Time"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=10
        )

        self.start_entry = ctk.CTkEntry(
            form
        )

        self.start_entry.grid(
            row=2,
            column=1
        )

        # END TIME

        ctk.CTkLabel(
            form,
            text="End Time"
        ).grid(
            row=3,
            column=0,
            padx=10,
            pady=10
        )

        self.end_entry = ctk.CTkEntry(
            form
        )

        self.end_entry.grid(
            row=3,
            column=1
        )

        # ADDRESS

        ctk.CTkLabel(
            form,
            text="Address"
        ).grid(
            row=4,
            column=0,
            padx=10,
            pady=10
        )

        self.address_box = ctk.CTkTextbox(

            form,

            width=300,

            height=100

        )

        self.address_box.grid(
            row=4,
            column=1
        )

        # DESCRIPTION

        ctk.CTkLabel(
            form,
            text="Description"
        ).grid(
            row=5,
            column=0,
            padx=10,
            pady=10
        )

        self.desc_box = ctk.CTkTextbox(

            form,

            width=300,

            height=100

        )

        self.desc_box.grid(
            row=5,
            column=1
        )

        ctk.CTkButton(

            self,

            text="Create Camp",

            width=250,

            height=45,

            command=self.create

        ).pack(
            pady=20
        )

    def go_back(self):

        from modules.blood_camps_dashboard import (
            BloodCampsDashboard
        )

        self.master.switch_frame(

            BloodCampsDashboard,

            self.hospital_data

        )

    def create(self):

        try:

            camp_name = self.name_entry.get().strip()

            start_time = self.start_entry.get().strip()

            end_time = self.end_entry.get().strip()

            address = self.address_box.get(
                "1.0",
                "end"
            ).strip()

            description = self.desc_box.get(
                "1.0",
                "end"
            ).strip()

            if not camp_name:
                raise Exception(
                    "Camp name is required."
                )

            if not start_time:
                raise Exception(
                    "Start time is required."
                )

            if not end_time:
                raise Exception(
                    "End time is required."
                )

            if start_time == end_time:
                raise Exception(
                    "Start time and end time cannot be the same."
                )

            if not address:
                raise Exception(
                    "Address is required."
                )

            create_camp(

                self.hospital_data[
                    "hospital_id"
                ],

                camp_name,

                self.date_picker.get_date(),

                start_time,

                end_time,

                address,

                description

            )

            messagebox.showinfo(

                "Success",

                "Blood Camp Created Successfully"

            )

            
            self.master.show_hospital_dashboard(self.hospital_data)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )
