import customtkinter as ctk

from modules.hospital_dashboard import (
HospitalDashboard
)

class HospitalProfileFrame(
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

        text="🏥 Hospital Profile",

        font=("Segoe UI", 28, "bold")

    )

    title.pack(
        pady=15
    )

    back_btn = ctk.CTkButton(

        self,

        text="← Back",

        command=lambda:
        self.master.switch_frame(

            HospitalDashboard,

            self.hospital_data

        )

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

    profile_text = f"""


Hospital ID:
{hospital_data['hospital_id']}

Hospital Name:
{hospital_data['hospital_name']}

Registration ID:
{hospital_data['registration_id']}

Hospital Type:
{hospital_data.get('hospital_type', '')}

Year Established:
{hospital_data.get('year_established', '')}

Phone Number:
{hospital_data['phone_number']}

Email:
{hospital_data['email']}

Address:
{hospital_data['address']}

Has Blood Bank:
{hospital_data.get('has_blood_bank', 'No')}

Blood Bank License Number:
{hospital_data.get('blood_bank_license_number', '')}

Blood Storage Capacity:
{hospital_data.get('blood_storage_capacity', '')}

"""


    ctk.CTkLabel(

        scroll,

        text=profile_text,

        justify="left",

        anchor="w"

    ).pack(
        padx=15,
        pady=15,
        anchor="w"
    )

