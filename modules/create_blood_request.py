from datetime import datetime

from modules.database import (
    execute_query
)


BLOOD_GROUPS = [

    "A+",
    "A-",
    "A1+",
    "A1-",
    "A2+",
    "A2-",
    "B+",
    "B-",
    "AB+",
    "AB-",
    "O+",
    "O-",
    "Bombay Blood Group",
    "Rh-null"

]


def create_blood_request(

        hospital_id,
        blood_group,
        units_required,
        priority,
        message

):

    if blood_group not in BLOOD_GROUPS:

        raise ValueError(
            "Invalid blood group."
        )

    if int(units_required) <= 0:

        raise ValueError(
            "Units required must be greater than zero."
        )

    if priority not in [

        "Low",
        "Medium",
        "High",
        "Critical"

    ]:

        priority = "Medium"

    query = """

    INSERT INTO blood_requests(

        hospital_id,
        blood_group_required,
        units_required,
        accepted_units,
        priority_level,
        request_message,
        request_date,
        request_status

    )

    VALUES(

        %s,%s,%s,%s,
        %s,%s,%s,%s

    )

    """

    execute_query(

        query,

        (

            hospital_id,
            blood_group,
            int(units_required),
            0,
            priority,
            message.strip() if message else None,
            datetime.now(),
            "Open"

        )

    )
