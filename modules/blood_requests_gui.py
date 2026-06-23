import customtkinter as ctk

from tkinter import messagebox

from modules.blood_requests import (
    get_compatible_requests,
    accept_request,
    donor_already_accepted,
    donor_has_pending_request
)


class BloodRequestsFrame(ctk.CTkFrame):

    def __init__(
            self,
            master,
            donor_data
    ):

        super().__init__(master)

        self.master = master
        self.donor_data = donor_data

        title = ctk.CTkLabel(

            self,

            text="📢 Blood Requests",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=15
        )

        back_btn = ctk.CTkButton(

            self,

            text="← Back",

            command=lambda:
                self.master.show_donor_dashboard(
                    self.donor_data
                )

        )

        back_btn.pack(
            pady=(0, 10)
        )

        self.count_label = ctk.CTkLabel(
            self,
            text=""
        )

        self.count_label.pack(
            pady=(0, 10)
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

        if self.donor_data.get("medically_fit") == "No":

            self.count_label.configure(
                text="Not eligible to accept requests"
            )

            ctk.CTkLabel(

                self.scroll,

                text="You are currently marked as medically unfit for donation."

            ).pack(
                pady=20
            )

            return

        if donor_has_pending_request(

            self.donor_data[
                "donor_id"
            ]

        ):

            self.count_label.configure(

                text="You already have a pending blood request."

            )

            ctk.CTkLabel(

                self.scroll,

                text=(
                    "You have already accepted a blood request.\n"
                    "Wait until the hospital schedules your donation."
                )

            ).pack(
                pady=20
            )

            return

        requests = get_compatible_requests(

            self.donor_data[
                "blood_group"
            ]

        )

        visible_requests = []

        for request in requests:

            if not donor_already_accepted(

                self.donor_data[
                    "donor_id"
                ],

                request[
                    "request_id"
                ]

            ):

                visible_requests.append(
                    request
                )

        self.count_label.configure(

            text=f"Compatible Requests Found: {len(visible_requests)}"

        )

        if not visible_requests:

            ctk.CTkLabel(

                self.scroll,

                text="No compatible requests found."

            ).pack(
                pady=20
            )

            return

        for request in visible_requests:

            card = ctk.CTkFrame(
                self.scroll
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            remaining_units = (

                request["units_required"]

                -

                request["accepted_units"]

            )

            text = f"""

Request ID: {request['request_id']}

Blood Group Needed:
{request['blood_group_required']}

Units Needed:
{request['units_required']}

Accepted:
{request['accepted_units']}

Remaining:
{remaining_units}

Priority:
{request['priority_level']}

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
                pady=10
            )

            accept_btn = ctk.CTkButton(

                card,

                text="Accept Request",

                command=lambda r=request:
                self.accept_request(
                    r["request_id"]
                )

            )

            accept_btn.pack(
                pady=10
            )

    def accept_request(
            self,
            request_id
    ):

        try:

            accept_request(

                self.donor_data[
                    "donor_id"
                ],

                request_id

            )

            messagebox.showinfo(

                "Success",

                "You have successfully accepted this blood request."

            )

            self.load_requests()

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )
