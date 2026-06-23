import customtkinter as ctk

from datetime import date

from modules.blood_requests_gui import (
    BloodRequestsFrame
)

from modules.donor_camps_gui import (
    DonorCampsFrame
)

from modules.my_registered_camps_gui import (
    MyRegisteredCampsFrame
)

from modules.notifications_gui import (
    NotificationsFrame
)

from modules.donor_profile_gui import (
    DonorProfileFrame
)

from modules.blood_notifications import (
    get_unread_notification_count
)

from modules.sessions_manager import (
    clear_session
)


class DonorDashboard(ctk.CTkFrame):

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

            text=f"Welcome, {donor_data['full_name']}",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=(30, 10)
        )

        subtitle = ctk.CTkLabel(

            self,

            text="Donor Dashboard",

            font=("Segoe UI", 18)

        )

        subtitle.pack()

        unread_count = get_unread_notification_count(

            donor_data["donor_id"]

        )

        stats_text = f"""

Blood Group: {donor_data['blood_group']}

Total Donations: {donor_data['total_donations']}

Badge Level: {donor_data['badge_level']}

Unread Notifications: {unread_count}

"""

        ctk.CTkLabel(

            self,

            text=stats_text,

            justify="left"

        ).pack(
            pady=10
        )

        eligible_text = self.get_eligibility_status()

        ctk.CTkLabel(

            self,

            text=eligible_text,

            font=("Segoe UI", 14, "bold")

        ).pack(
            pady=5
        )

        requests_btn = ctk.CTkButton(

            self,

            text="📢 Blood Requests",

            width=250,

            command=lambda:
            master.switch_frame(

                BloodRequestsFrame,

                donor_data

            )

        )

        requests_btn.pack(
            pady=20
        )

        camps_btn = ctk.CTkButton(

            self,

            text="🏕 Blood Camps",

            width=250,

            command=lambda:
            master.switch_frame(

                DonorCampsFrame,

                donor_data

            )

        )

        camps_btn.pack(
            pady=10
        )

        registered_camps_btn = ctk.CTkButton(

            self,

            text="📋 My Registered Camps",

            width=250,

            command=lambda:
            master.switch_frame(

                MyRegisteredCampsFrame,

                donor_data

            )

        )

        registered_camps_btn.pack(
            pady=10
        )

        notifications_btn = ctk.CTkButton(

            self,

            text=f"🔔 Notifications ({unread_count})",

            width=250,

            command=lambda:
            master.switch_frame(

                NotificationsFrame,

                donor_data

            )

        )

        notifications_btn.pack(
            pady=10
        )

        profile_btn = ctk.CTkButton(

            self,

            text="👤 My Profile",

            width=250,

            command=lambda:
            master.switch_frame(

                DonorProfileFrame,

                donor_data

            )

        )

        profile_btn.pack(
            pady=10
        )

        logout_btn = ctk.CTkButton(

            self,

            text="🚪 Logout",

            width=250,

            command=self.logout

        )

        logout_btn.pack(
            pady=20
        )

    def logout(self):

        clear_session()

        self.master.show_home_page()

    def get_eligibility_status(self):

        last_donation = self.donor_data[
            "last_donation_date"
        ]

        if not last_donation:

            return "✅ Eligible to Donate"

        try:

            days_since = (

                date.today()

                - last_donation

            ).days

        except Exception:

            return "✅ Eligible to Donate"

        if days_since >= 90:

            return "✅ Eligible to Donate"

        remaining = 90 - days_since

        return (

            f"⏳ Eligible in {remaining} day(s)"

        )   