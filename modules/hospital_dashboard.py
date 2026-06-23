import customtkinter as ctk

from modules.create_blood_request_gui import (
    CreateBloodRequestFrame
)

from modules.hospital_requests_gui import (
    HospitalRequestsFrame
)

from modules.blood_camps_dashboard import (
    BloodCampsDashboard
)

from modules.hospital_requests import (
    get_hospital_requests
)

from modules.blood_camps import (
    get_hospital_camps,
    get_total_camp_registrations
)

from modules.sessions_manager import (
    clear_session
)


class HospitalDashboard(ctk.CTkFrame):

    def __init__(
        self,
        master,
        hospital_data
    ):

        super().__init__(master)

        self.master = master
        self.hospital_data = hospital_data

        scroll = ctk.CTkScrollableFrame(self)

        scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        title = ctk.CTkLabel(

            scroll,

            text=f"🏥 {hospital_data['hospital_name']}",

            font=("Segoe UI", 28, "bold")

        )

        title.pack(
            pady=(25, 10)
        )

        hospital_id = ctk.CTkLabel(

            scroll,

            text=f"Hospital ID: {hospital_data['hospital_id']}",

            font=("Segoe UI", 16)

        )

        hospital_id.pack(
            pady=5
        )

        requests = get_hospital_requests(

            hospital_data[
                "hospital_id"
            ]

        )

        camps = get_hospital_camps(

            hospital_data[
                "hospital_id"
            ]

        )

        total_requests = len(requests)

        active_requests = sum(

            1

            for request in requests

            if request[
                "request_status"
            ] == "Open"

        )

        closed_requests = sum(

            1

            for request in requests

            if request[
                "request_status"
            ] == "Closed"

        )

        total_camps = len(camps)

        total_registrations = get_total_camp_registrations(

            hospital_data[
                "hospital_id"
            ]

        )

        blood_bank_status = hospital_data.get(
            "has_blood_bank",
            "No"
        )

        stats_frame = ctk.CTkFrame(
            scroll
        )

        stats_frame.pack(
            pady=15,
            padx=20,
            fill="x"
        )

        stats_text = f"""

Total Blood Requests: {total_requests}

Open Requests: {active_requests}

Closed Requests: {closed_requests}

Total Camps: {total_camps}

Total Camp Registrations: {total_registrations}

Blood Bank Available: {blood_bank_status}

"""

        ctk.CTkLabel(

            stats_frame,

            text=stats_text,

            justify="left",

            font=("Segoe UI", 15)

        ).pack(
            padx=20,
            pady=15,
            anchor="w"
        )

        create_request_btn = ctk.CTkButton(

            scroll,

            text="🩸 Create Blood Request",

            width=300,

            height=50,

            command=self.create_request

        )

        create_request_btn.pack(
            pady=10
        )

        view_requests_btn = ctk.CTkButton(

            scroll,

            text="📋 View Requests",

            width=300,

            height=50,

            command=self.view_requests

        )

        view_requests_btn.pack(
            pady=10
        )

        camps_btn = ctk.CTkButton(

            scroll,

            text="🏕 Blood Camps",

            width=300,

            height=50,

            command=self.manage_camps

        )

        camps_btn.pack(
            pady=10
        )

        refresh_btn = ctk.CTkButton(

            scroll,

            text="🔄 Refresh Dashboard",

            width=300,

            height=50,

            command=lambda:
            self.master.show_hospital_dashboard(
                self.hospital_data
            )

        )

        refresh_btn.pack(
            pady=10
        )

        logout_btn = ctk.CTkButton(

            scroll,

            text="🚪 Logout",

            width=300,

            height=50,

            command=self.logout

        )

        logout_btn.pack(
            pady=25
        )

    def logout(self):

        clear_session()

        self.master.show_home_page()

    def create_request(self):

        self.master.switch_frame(

            CreateBloodRequestFrame,

            self.hospital_data

        )

    def view_requests(self):

        self.master.switch_frame(

            HospitalRequestsFrame,

            self.hospital_data

        )

    def manage_camps(self):

        self.master.switch_frame(

            BloodCampsDashboard,

            self.hospital_data

        )