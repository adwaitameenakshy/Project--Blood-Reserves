import customtkinter as ctk

from tkinter import messagebox

from modules.blood_camps import (
    get_all_camps,
    register_for_camp
)

from modules.utils import (
    is_eligible
)

from modules.blood_requests import (
    donor_has_pending_request
)


class DonorCampsFrame(
    ctk.CTkFrame
):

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

            text="🏕 Available Blood Camps",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=15
        )

        ctk.CTkButton(

            self,

            text="← Back",

            command=lambda:
            self.master.show_donor_dashboard(
                self.donor_data
            )

        ).pack(
            pady=(0, 10)
        )

        camps = get_all_camps()

        count_label = ctk.CTkLabel(

            self,

            text=f"Available Camps: {len(camps)}"

        )

        count_label.pack(
            pady=(0, 10)
        )

        scroll = ctk.CTkScrollableFrame(
            self
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        if not camps:

            ctk.CTkLabel(

                scroll,

                text="No Camps Available"

            ).pack(
                pady=20
            )

            return

        for camp in camps:

            card = ctk.CTkFrame(
                scroll
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            text = f"""

Camp:
{camp['camp_name']}

Date:
{camp['camp_date']}

Time:
{camp['camp_time']}

Address:
{camp['camp_address']}

Description:
{camp['camp_description']}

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

                text="Register",

                command=lambda c=camp:
                self.register(
                    c["camp_id"]
                )

            ).pack(
                pady=10
            )

    def register(
            self,
            camp_id
    ):

        if donor_has_pending_request(

                self.donor_data[
                    "donor_id"
                ]

        ):

            messagebox.showerror(

                "Not Allowed",

                (
                    "You have already accepted a blood request.\n\n"
                    "You cannot register for a blood camp until "
                    "the hospital schedules or closes your donation."
                )

            )

            return

        if not is_eligible(

            self.donor_data[
                "last_donation_date"
            ],

            self.donor_data[
                "gender"
            ]

        ):

            messagebox.showerror(

                "Not Eligible",

                "You are currently not eligible to donate blood."

            )

            return

        try:

            register_for_camp(

                camp_id,

                self.donor_data[
                    "donor_id"
                ]

            )

            messagebox.showinfo(

                "Success",

                "Camp Registration Successful"

            )

            self.master.switch_frame(

                DonorCampsFrame,

                self.donor_data

            )

        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )
