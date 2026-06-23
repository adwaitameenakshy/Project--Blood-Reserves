import customtkinter as ctk

from tkinter import messagebox

from modules.blood_camps import (
    get_hospital_camps,
    cancel_camp as cancel_camp_db
)


class ViewCampsFrame(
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

            text="🏕 My Camps",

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

        scroll = ctk.CTkScrollableFrame(
            self
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        camps = get_hospital_camps(

            self.hospital_data[
                "hospital_id"
            ]

        )

        if not camps:

            ctk.CTkLabel(

                scroll,

                text="No Camps Found"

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

Camp ID:
{camp['camp_id']}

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

                card,

                text="View Registered Donors",

                command=lambda c=camp:
                self.view_donors(
                    c["camp_id"]
                )

            ).pack(
                pady=5
            )

            ctk.CTkButton(

                card,

                text="❌ Cancel Camp",

                command=lambda c=camp:
                self.cancel_camp(
                    c["camp_id"]
                )

            ).pack(
                pady=5
            )

    def view_donors(
            self,
            camp_id
    ):

        from modules.camp_donors_gui import (
            CampDonorsFrame
        )

        self.master.switch_frame(

            CampDonorsFrame,

            camp_id,

            self.hospital_data

        )

    def go_back(self):

        from modules.blood_camps_dashboard import (
            BloodCampsDashboard
        )

        self.master.switch_frame(

            BloodCampsDashboard,

            self.hospital_data

        )

    def cancel_camp(
            self,
            camp_id
    ):

        confirm = messagebox.askyesno(

            "Cancel Camp",

            f"Are you sure you want to cancel camp\n{camp_id} ?"

        )

        if not confirm:

            return

        cancel_camp_db(
            camp_id
        )

        messagebox.showinfo(

            "Success",

            "Camp Cancelled Successfully"

        )

        self.master.switch_frame(

            ViewCampsFrame,

            self.hospital_data

        )
