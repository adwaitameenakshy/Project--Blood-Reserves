from datetime import datetime

from modules.database import (
    fetch_all,
    fetch_one,
    execute_query
)

from modules.blood_compatibility import (
    can_donate
)


def get_compatible_requests(donor_group):

    requests = fetch_all(

        """
        SELECT *
        FROM blood_requests
        WHERE request_status='Open'
        """
    )

    compatible = []

    for request in requests:

        if request["accepted_units"] >= request["units_required"]:
            continue

        if can_donate(
            donor_group,
            request["blood_group_required"]
        ):
            compatible.append(
                request
            )

    return compatible


def donor_already_accepted(
        donor_id,
        request_id
):

    existing = fetch_one(

        """
        SELECT acceptance_id
        FROM request_acceptances
        WHERE donor_id=%s
        AND request_id=%s
        """,

        (
            donor_id,
            request_id
        )
    )

    return existing is not None


def accept_request(
        donor_id,
        request_id
):

    if donor_already_accepted(
        donor_id,
        request_id
    ):

        raise Exception(
            "You have already accepted this request."
        )

    request = fetch_one(

        """
        SELECT *
        FROM blood_requests
        WHERE request_id=%s
        """,

        (request_id,)
    )

    if not request:

        raise Exception(
            "Request not found."
        )

    if request["accepted_units"] >= request["units_required"]:

        raise Exception(
            "Request already fulfilled."
        )

    execute_query(

        """
        INSERT INTO request_acceptances(

            request_id,
            donor_id,
            units_pledged,
            acceptance_date

        )

        VALUES(

            %s,
            %s,
            1,
            %s

        )
        """,

        (
            request_id,
            donor_id,
            datetime.now()
        )
    )

    new_units = (
        request["accepted_units"] + 1
    )

    status = "Open"

    if new_units >= request["units_required"]:

        status = "Completed"

    execute_query(

        """
        UPDATE blood_requests

        SET

        accepted_units=%s,
        request_status=%s

        WHERE request_id=%s
        """,

        (
            new_units,
            status,
            request_id
        )
    )


def donor_has_pending_request(
        donor_id
):

    existing = fetch_one(

        """
        SELECT sd.schedule_id

        FROM scheduled_donations sd

        WHERE sd.donor_id=%s
        AND sd.status='Scheduled'

        LIMIT 1
        """,

        (donor_id,)
    )

    return existing is not None
