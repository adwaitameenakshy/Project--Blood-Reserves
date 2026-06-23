import customtkinter as ctk

from modules.blood_camps import (
    get_registered_camps
)


class MyRegisteredCampsFrame(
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

            text="📋 My Registered Camps",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=20
        )

        ctk.CTkButton(

            self,

            text="← Back",

            command=lambda:
            self.master.show_donor_dashboard(
                self.donor_data
            )

        ).pack(
            pady=5
        )

        camps = get_registered_camps(

            self.donor_data[
                "donor_id"
            ]

        )

        self.count_label = ctk.CTkLabel(

            self,

            text=f"Registered Camps: {len(camps)}"

        )

        self.count_label.pack(
            pady=5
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

                text=(
                    "You are not currently registered "
                    "for any upcoming blood camps."
                )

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

Camp Name:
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
                pady=15
            )

        ctk.CTkButton(

            self,

            text="🔄 Refresh",

            command=lambda:
            self.master.switch_frame(

                MyRegisteredCampsFrame,

                self.donor_data

            )

        ).pack(
            pady=10
        )
