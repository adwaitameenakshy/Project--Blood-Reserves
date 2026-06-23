from modules.database import (
    fetch_all,
    fetch_one,
    execute_query
)

from modules.blood_notifications import (
    create_notification
)


def get_hospital_requests(
        hospital_id
):

    query = """

    SELECT *

    FROM blood_requests

    WHERE hospital_id=%s

    ORDER BY

        CASE
            WHEN request_status='Open'
            THEN 0
            ELSE 1
        END,

        request_date DESC

    """

    return fetch_all(

        query,

        (hospital_id,)

    )


def is_request_completed(
        request_id
):

    request = fetch_one(

        """

        SELECT

            units_required,
            accepted_units

        FROM blood_requests

        WHERE request_id=%s

        """,

        (request_id,)

    )

    if not request:

        return False

    return (

        request["accepted_units"]

        >=

        request["units_required"]

    )


def get_request_acceptances(
        request_id
):

    query = """

    SELECT

        ra.acceptance_id,
        ra.request_id,
        ra.acceptance_date,

        d.donor_id,
        d.full_name,
        d.age,
        d.gender,
        d.blood_group,
        d.phone_number,
        d.last_donation_date

    FROM request_acceptances ra

    JOIN donor_table d

    ON ra.donor_id = d.donor_id

    WHERE ra.request_id=%s

    ORDER BY ra.acceptance_date DESC

    """

    return fetch_all(

        query,

        (request_id,)

    )


def get_acceptance_count(
        request_id
):

    result = fetch_one(

        """

        SELECT COUNT(*) AS total

        FROM request_acceptances

        WHERE request_id=%s

        """,

        (request_id,)

    )

    return result["total"]


def donor_already_scheduled(
        request_id,
        donor_id
):

    existing = fetch_one(

        """

        SELECT schedule_id

        FROM scheduled_donations

        WHERE request_id=%s
        AND donor_id=%s

        """,

        (
            request_id,
            donor_id
        )

    )

    return existing is not None


def schedule_donation(

        request_id,
        donor_id,
        hospital_id,
        donation_date,
        donation_time,
        venue

):

    if donor_already_scheduled(

            request_id,
            donor_id

    ):

        raise Exception(
            "Donation already scheduled for this donor."
        )

    execute_query(

        """

        INSERT INTO scheduled_donations(

            request_id,
            donor_id,
            hospital_id,
            donation_date,
            donation_time,
            venue

        )

        VALUES(

            %s,
            %s,
            %s,
            %s,
            %s,
            %s

        )

        """,

        (

            request_id,
            donor_id,
            hospital_id,
            donation_date,
            donation_time,
            venue

        )

    )

    execute_query(

        """

        UPDATE donor_table

        SET reserved_for_donation='Yes'

        WHERE donor_id=%s

        """,

        (donor_id,)

    )

    # Remove donor from all camp registrations
    execute_query(

        """

        DELETE FROM camp_registrations

        WHERE donor_id=%s

        """,

        (donor_id,)

    )

    # Remove donor from all request acceptances
    # so they can accept future requests after donation
    execute_query(

        """

        DELETE FROM request_acceptances

        WHERE donor_id=%s

        """,

        (donor_id,)

    )

    hospital = fetch_one(

        """

        SELECT

            hospital_name,
            address

        FROM hospital_table

        WHERE hospital_id=%s

        """,

        (hospital_id,)

    )

    message = f"""

Your blood donation has been scheduled.

Date: {donation_date}

Time: {donation_time}

Venue: {venue}

Hospital ID: {hospital_id}

Hospital Name: {hospital['hospital_name']}

Address: {hospital['address']}

"""

    create_notification(

        donor_id=donor_id,

        message=message,

        notification_type="General",

        request_id=request_id

    )
