from modules.database import (
    fetch_all,
    fetch_one,
    execute_query
)


def get_notifications(
        donor_id
):

    query = """

    SELECT *

    FROM notifications

    WHERE donor_id=%s

    ORDER BY notification_id DESC

    """

    return fetch_all(

        query,

        (donor_id,)

    )


def mark_notification_read(
        notification_id
):

    execute_query(

        """

        UPDATE notifications

        SET is_read='Yes'

        WHERE notification_id=%s

        """,

        (notification_id,)

    )


def mark_all_notifications_read(
        donor_id
):

    execute_query(

        """

        UPDATE notifications

        SET is_read='Yes'

        WHERE donor_id=%s

        AND is_read='No'

        """,

        (donor_id,)

    )


def get_unread_notification_count(
        donor_id
):

    result = fetch_one(

        """

        SELECT COUNT(*) AS total

        FROM notifications

        WHERE donor_id=%s

        AND is_read='No'

        """,

        (donor_id,)

    )

    return result["total"]

def create_notification(
        donor_id,
        message,
        notification_type="General",
        request_id=None
):

    execute_query(

        """

        INSERT INTO notifications(

            donor_id,
            notification_message,
            notification_type,
            request_id,
            is_read

        )

        VALUES(

            %s,
            %s,
            %s,
            %s,
            'No'

        )

        """,

        (
            donor_id,
            message,
            notification_type,
            request_id
        )

    )
def create_request_notification(
        donor_id,
        request_id,
        message
):

    create_notification(

        donor_id=donor_id,

        message=message,

        notification_type="Blood Request",

        request_id=request_id

    )
