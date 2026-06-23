from modules.database import (
    fetch_one,
    execute_query
)


def get_donor_profile(
        donor_id
):

    return fetch_one(

        """
        SELECT *
        FROM donor_table
        WHERE donor_id=%s
        """,

        (
            donor_id,
        )

    )


def update_donor_profile(

        donor_id,
        phone_number,
        email,
        address,
        weight,
        medical_conditions

):

    execute_query(

        """
        UPDATE donor_table

        SET

            phone_number=%s,
            email=%s,
            address=%s,
            weight=%s,
            medical_conditions=%s

        WHERE donor_id=%s
        """,

        (

            phone_number,
            email,
            address,
            weight,
            medical_conditions,
            donor_id

        )

    )
