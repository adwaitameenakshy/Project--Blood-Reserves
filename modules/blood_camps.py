from datetime import datetime

from modules.database import (
    execute_query,
    fetch_all,
    fetch_one
)


def create_camp(

        hospital_id,
        camp_name,
        camp_date,
        start_time,
        end_time,
        address,
        description

):

    query = """

    INSERT INTO blood_camps(

        hospital_id,
        camp_name,
        camp_date,
        camp_time,
        camp_address,
        camp_description

    )

    VALUES(

        %s,%s,%s,%s,%s,%s

    )

    """

    execute_query(

        query,

        (

            hospital_id,
            camp_name,
            camp_date,
            f"{start_time} - {end_time}",
            address,
            description

        )

    )


def get_hospital_camps(

        hospital_id

):

    query = """

    SELECT *

    FROM blood_camps

    WHERE hospital_id=%s
    AND is_deleted='No'

    ORDER BY camp_date DESC

    """

    return fetch_all(

        query,

        (hospital_id,)

    )


def get_all_camps():

    query = """

    SELECT *

    FROM blood_camps

    WHERE is_deleted='No'

    ORDER BY camp_date ASC

    """

    return fetch_all(query)


def register_for_camp(

        camp_id,
        donor_id

):

    from modules.blood_requests import (
        donor_has_pending_request
    )

    if donor_has_pending_request(
        donor_id
    ):

        raise Exception(
            "You have already accepted a blood request. Complete that process before registering for a camp."
        )

    camp = fetch_one(

        """

        SELECT is_deleted

        FROM blood_camps

        WHERE camp_id=%s

        """,

        (camp_id,)

    )

    if not camp:

        raise Exception(
            "Camp not found."
        )

    if camp["is_deleted"] == "Yes":

        raise Exception(
            "This camp has been cancelled."
        )

    existing = fetch_one(

        """

        SELECT registration_id

        FROM camp_registrations

        WHERE camp_id=%s
        AND donor_id=%s

        """,

        (

            camp_id,
            donor_id

        )

    )

    if existing:

        raise Exception(
            "Already registered."
        )

    execute_query(

        """

        INSERT INTO camp_registrations(

            camp_id,
            donor_id,
            registration_date

        )

        VALUES(

            %s,%s,%s

        )

        """,

        (

            camp_id,
            donor_id,
            datetime.now()

        )

    )

def get_registered_donors(

        camp_id

):

    query = """

    SELECT

        donor_table.full_name,
        donor_table.blood_group,
        donor_table.phone_number

    FROM camp_registrations

    JOIN donor_table

    ON

    camp_registrations.donor_id
    =
    donor_table.donor_id

    WHERE camp_registrations.camp_id=%s

    """

    return fetch_all(

        query,

        (camp_id,)

    )


def cancel_camp(camp_id):

    camp = fetch_one(

        """

        SELECT is_deleted

        FROM blood_camps

        WHERE camp_id=%s

        """,

        (camp_id,)

    )

    if not camp:

        raise Exception(
            "Camp not found."
        )

    if camp["is_deleted"] == "Yes":

        return

    execute_query(

        """

        UPDATE blood_camps

        SET is_deleted='Yes'

        WHERE camp_id=%s

        """,

        (camp_id,)

    )

    donors = fetch_all(

        """

        SELECT donor_id

        FROM camp_registrations

        WHERE camp_id=%s

        """,

        (camp_id,)

    )

    for donor in donors:

        execute_query(

            """

            INSERT INTO notifications(

                donor_id,
                camp_id,
                notification_message,
                notification_type

            )

            VALUES(

                %s,%s,%s,%s

            )

            """,

            (

                donor["donor_id"],

                camp_id,

                "A blood donation camp you registered for has been cancelled.",

                "Camp Cancellation"

            )

        )


def get_registered_camps(
        donor_id
):

    query = """

    SELECT
        bc.*

    FROM blood_camps bc

    JOIN camp_registrations cr

    ON bc.camp_id = cr.camp_id

    WHERE cr.donor_id=%s

    AND bc.is_deleted='No'

    ORDER BY bc.camp_date ASC

    """

    return fetch_all(

        query,

        (donor_id,)

    )


def get_total_camp_registrations(
        hospital_id
):

    query = """

    SELECT COUNT(*) AS total

    FROM camp_registrations cr

    JOIN blood_camps bc

    ON cr.camp_id = bc.camp_id

    WHERE bc.hospital_id=%s

    """

    result = fetch_one(

        query,

        (hospital_id,)

    )

    return result["total"]


def get_camp_registration_count(
        camp_id
):

    result = fetch_one(

        """

        SELECT COUNT(*) AS total

        FROM camp_registrations

        WHERE camp_id=%s

        """,

        (camp_id,)

    )

    return result["total"]
