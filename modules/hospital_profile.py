from modules.database import (
fetch_one
)

def get_hospital_profile(
hospital_id
):

return fetch_one(

    """
    SELECT *
    FROM hospital_table
    WHERE hospital_id=%s
    """,

    (
        hospital_id,
    )

)

