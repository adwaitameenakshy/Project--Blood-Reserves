import customtkinter as ctk

from modules.blood_notifications import (
    get_notifications,
    mark_notification_read
)


class NotificationsFrame(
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

            text="🔔 Notifications",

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

        self.count_label = ctk.CTkLabel(

            self,

            text="",

            font=("Segoe UI", 14)

        )

        self.count_label.pack(
            pady=5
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

        self.load_notifications()

    def load_notifications(self):

        for widget in self.scroll.winfo_children():
            widget.destroy()

        notifications = get_notifications(

            self.donor_data[
                "donor_id"
            ]

        )

        unread = sum(

            1

            for n in notifications

            if n["is_read"] == "No"

        )

        self.count_label.configure(

            text=(
                f"Total Notifications: {len(notifications)}"
                f" | Unread: {unread}"
            )

        )

        if not notifications:

            ctk.CTkLabel(

                self.scroll,

                text="No Notifications"

            ).pack(
                pady=20
            )

            return

        for n in notifications:

            card = ctk.CTkFrame(
                self.scroll
            )

            card.pack(
                fill="x",
                padx=10,
                pady=10
            )

            status_icon = "🟢"

            if n["is_read"] == "Yes":
                status_icon = "⚪"

            notification_type = n["notification_type"]

            if notification_type == "Donation Schedule":
                icon = "🩸"

            elif notification_type == "Camp Cancellation":
                icon = "🏕"

            elif notification_type == "Blood Request":
                icon = "📢"

            else:
                icon = "🔔"

            text = f"""

{icon} {notification_type}

Message:
{n['notification_message']}

Status:
{status_icon} {n['is_read']}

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

            if n["is_read"] == "No":

                ctk.CTkButton(

                    card,

                    text="Mark as Read",

                    command=lambda notif=n:
                    self.mark_read(

                        notif[
                            "notification_id"
                        ]

                    )

                ).pack(
                    pady=(0, 10)
                )

    def mark_read(
        self,
        notification_id
    ):

        mark_notification_read(
            notification_id
        )

        self.load_notifications()
