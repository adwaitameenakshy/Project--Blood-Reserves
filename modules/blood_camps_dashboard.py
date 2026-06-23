import customtkinter as ctk

from modules.create_camp_gui import (
    CreateCampFrame
)

from modules.view_camps_gui import (
    ViewCampsFrame
)



from modules.blood_camps import (
    get_hospital_camps,
    get_total_camp_registrations
)


class BloodCampsDashboard(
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

            text="🏕 Blood Camps",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=(30, 10)
        )

        camps = get_hospital_camps(

            hospital_data[
                "hospital_id"
            ]

        )

        registrations = get_total_camp_registrations(

            hospital_data[
                "hospital_id"
            ]

        )

        stats = f"""

Total Camps: {len(camps)}

Total Registrations: {registrations}

"""

        ctk.CTkLabel(

            self,

            text=stats,

            justify="left"

        ).pack(
            pady=10
        )

        ctk.CTkButton(

            self,

            text="➕ Create Camp",

            width=300,

            height=50,

            command=lambda:
            master.switch_frame(
                CreateCampFrame,
                hospital_data
            )

        ).pack(
            pady=15
        )

        ctk.CTkButton(

            self,

            text="📋 View Camps",

            width=300,

            height=50,

            command=lambda:
            master.switch_frame(
                ViewCampsFrame,
                hospital_data
            )

        ).pack(
            pady=15
        )

        ctk.CTkButton(

            self,

            text="🔄 Refresh",

            width=300,

            height=50,

            command=lambda:
            master.switch_frame(
                BloodCampsDashboard,
                hospital_data
            )

        ).pack(
            pady=15
        )

        ctk.CTkButton(

            self,

            text="← Back to Dashboard",

            width=300,

            height=50,

        command=lambda:
             master.show_hospital_dashboard(
                hospital_data
            )

        ).pack(
            pady=15
        )
