from modules.database import fetch_one


def donor_login(
        donor_id,
        password
):

    donor_id = donor_id.strip()

    if not donor_id:

        return None

    if not password:

        return None

    donor = fetch_one(

        """
        SELECT *
        FROM donor_table
        WHERE donor_id=%s
        AND password=%s
        """,

        (
            donor_id,
            password
        )

    )

    return donor
