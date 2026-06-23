import customtkinter as ctk

from tkinter import messagebox

from modules.hospital_requests import (
    get_hospital_requests,
    get_request_acceptances,
    schedule_donation
)


class HospitalRequestsFrame(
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

            text="📋 Blood Requests",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=15
        )

        top_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        top_frame.pack(
            fill="x",
            padx=20
        )

        back_btn = ctk.CTkButton(

            top_frame,

            text="← Back",

            command=lambda:
                self.master.show_hospital_dashboard(
                    self.hospital_data
                )

        )

        back_btn.pack(
            side="left"
        )

        refresh_btn = ctk.CTkButton(

            top_frame,

            text="🔄 Refresh",

            command=self.load_requests

        )

        refresh_btn.pack(
            side="right"
        )

        self.count_label = ctk.CTkLabel(
            self,
            text=""
        )

        self.count_label.pack(
            pady=(10, 10)
        )

        self.scroll = ctk.CTkScrollableFrame(
            self
        )

        self.scroll.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.load_requests()

    def load_requests(self):

        for widget in self.scroll.winfo_children():

            widget.destroy()

        requests = get_hospital_requests(

            self.hospital_data[
                "hospital_id"
            ]

        )

        open_count = sum(

            1

            for request in requests

            if request["request_status"] == "Open"

        )

        closed_count = len(requests) - open_count

        self.count_label.configure(

            text=(

                f"Total: {len(requests)}    "
                f"Open: {open_count}    "
                f"Closed: {closed_count}"

            )

        )

        if not requests:

            ctk.CTkLabel(

                self.scroll,

                text="No Requests Found"

            ).pack(
                pady=20
            )

            return

        for request in requests:

            card = ctk.CTkFrame(
                self.scroll
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            percentage = 0

            if request["units_required"] > 0:

                percentage = round(

                    (
                        request["accepted_units"]
                        /
                        request["units_required"]
                    ) * 100

                )

            status_icon = "🟢"

            if request["request_status"] != "Open":

                status_icon = "🔴"

            text = f"""

Request ID:
{request['request_id']}

Blood Group Required:
{request['blood_group_required']}

Units Needed:
{request['units_required']}

Accepted Units:
{request['accepted_units']}

Progress:
{percentage}%

Priority:
{request['priority_level']}

Status:
{status_icon} {request['request_status']}

Message:
{request['request_message']}

"""

            ctk.CTkLabel(

                card,

                text=text,

                justify="left"

            ).pack(
                anchor="w",
                padx=15,
                pady=15
            )

            ctk.CTkButton(

                card,

                text="👥 View Accepted Donors",

                command=lambda r=request:
                self.view_acceptances(
                    r["request_id"]
                )

            ).pack(
                pady=(0, 10)
            )

    def view_acceptances(
            self,
            request_id
    ):

        donors = get_request_acceptances(
            request_id
        )

        win = ctk.CTkToplevel(
            self
        )

        win.title(
            f"Accepted Donors - Request {request_id}"
        )

        win.geometry(
            "900x600"
        )

        scroll = ctk.CTkScrollableFrame(
            win
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        if not donors:

            ctk.CTkLabel(

                scroll,

                text="No donors have accepted this request yet."

            ).pack(
                pady=20
            )

            return

        for donor in donors:

            card = ctk.CTkFrame(
                scroll
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            text = f"""

Donor Name:
{donor['full_name']}

Donor ID:
{donor['donor_id']}

Age:
{donor['age']}

Gender:
{donor['gender']}

Blood Group:
{donor['blood_group']}

Phone:
{donor['phone_number']}

Last Donation:
{donor['last_donation_date']}

Accepted On:
{donor['acceptance_date']}

"""

            ctk.CTkLabel(

                card,

                text=text,

                justify="left"

            ).pack(
                anchor="w",
                padx=15,
                pady=10
            )

            ctk.CTkButton(

                card,

                text="📅 Schedule Donation",

                command=lambda d=donor:
                self.open_schedule_window(
                    request_id,
                    d
                )

            ).pack(
                pady=(0, 10)
            )

    def open_schedule_window(
            self,
            request_id,
            donor
    ):

        win = ctk.CTkToplevel(
            self
        )

        win.title(
            "Schedule Donation"
        )

        win.geometry(
            "450x350"
        )

        ctk.CTkLabel(

            win,

            text=f"Schedule for {donor['full_name']}"

        ).pack(
            pady=10
        )

        date_entry = ctk.CTkEntry(
            win,
            placeholder_text="YYYY-MM-DD"
        )

        date_entry.pack(
            pady=10
        )

        time_entry = ctk.CTkEntry(
            win,
            placeholder_text="HH:MM"
        )

        time_entry.pack(
            pady=10
        )

        venue_entry = ctk.CTkEntry(
            win,
            placeholder_text="Venue"
        )

        venue_entry.pack(
            pady=10
        )

        ctk.CTkButton(

            win,

            text="Schedule",

            command=lambda:
            self.schedule_donor(

                request_id,

                donor["donor_id"],

                date_entry.get(),

                time_entry.get(),

                venue_entry.get(),

                win

            )

        ).pack(
            pady=20
        )

    def schedule_donor(

            self,
            request_id,
            donor_id,
            donation_date,
            donation_time,
            venue,
            window

    ):

        try:

            schedule_donation(

                request_id,

                donor_id,

                self.hospital_data[
                    "hospital_id"
                ],

                donation_date,

                donation_time,

                venue

            )

            messagebox.showinfo(

                "Success",

                "Donation scheduled successfully."

            )

            window.destroy()

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )
