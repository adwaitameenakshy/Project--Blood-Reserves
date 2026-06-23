import customtkinter as ctk

from modules.database import fetch_one


class DonorProfileFrame(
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

            text="👤 My Profile",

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

        scroll = ctk.CTkScrollableFrame(
            self
        )

        scroll.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        schedule = fetch_one(

            """

            SELECT
                donation_date,
                donation_time,
                venue,
                status

            FROM scheduled_donations

            WHERE donor_id=%s

            ORDER BY schedule_id DESC

            LIMIT 1

            """,

            (
                donor_data["donor_id"],
            )

        )

        if schedule:

            schedule_text = f"""

Scheduled Donation:
YES

Donation Date:
{schedule['donation_date']}

Donation Time:
{schedule['donation_time']}

Venue:
{schedule['venue']}

Status:
{schedule['status']}

"""

        else:

            schedule_text = """

Scheduled Donation:
NO

"""

        profile_text = f"""

Donor ID:
{donor_data['donor_id']}

Full Name:
{donor_data['full_name']}

Age:
{donor_data['age']}

Gender:
{donor_data['gender']}

Blood Group:
{donor_data['blood_group']}

Weight:
{donor_data['weight']} kg

Phone Number:
{donor_data['phone_number']}

Email:
{donor_data['email']}

Address:
{donor_data['address']}

Aadhaar Number:
{donor_data.get('aadhaar_number', '')}

Medical Conditions:
{donor_data.get('medical_conditions', '')}

Last Donation Date:
{donor_data.get('last_donation_date', 'N/A')}

Total Donations:
{donor_data.get('total_donations', 0)}

Badge Level:
{donor_data.get('badge_level', 'New Donor')}

Reserved For Donation:
{donor_data.get('reserved_for_donation', 'No')}

{schedule_text}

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
