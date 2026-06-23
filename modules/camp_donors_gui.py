import customtkinter as ctk

from modules.blood_camps import (
    get_registered_donors
)




class CampDonorsFrame(
    ctk.CTkFrame
):

    def __init__(
            self,
            master,
            camp_id,
            hospital_data
    ):

        super().__init__(master)

        self.master = master
        self.camp_id = camp_id
        self.hospital_data = hospital_data

        title = ctk.CTkLabel(

            self,

            text="🩸 Registered Donors",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=20
        )

        back_btn = ctk.CTkButton(

            self,

            text="← Back",

            command=lambda:
            def go_back(self):

                from modules.view_camps_gui import (
                    ViewCampsFrame
                )

                self.master.switch_frame(

                    ViewCampsFrame,

                    self.hospital_data

                )

        back_btn.pack(
            pady=(0, 10)
        )

        donors = get_registered_donors(
            camp_id
        )

        count_label = ctk.CTkLabel(

            self,

            text=f"Total Registered Donors: {len(donors)}"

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

        if not donors:

            ctk.CTkLabel(

                scroll,

                text="No registrations yet."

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

Name:
{donor['full_name']}

Blood Group:
{donor['blood_group']}

Phone:
{donor['phone_number']}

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
