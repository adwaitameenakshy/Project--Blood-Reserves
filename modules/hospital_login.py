from modules.database import fetch_one


def hospital_login(
        hospital_id,
        password
):

    hospital_id = hospital_id.strip()

    if not hospital_id:

        return None

    if not password:

        return None

    hospital = fetch_one(

        """
        SELECT *
        FROM hospital_table
        WHERE hospital_id=%s
        AND password=%s
        """,

        (
            hospital_id,
            password
        )

    )

    return hospital
