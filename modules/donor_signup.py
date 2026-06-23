import random
from datetime import datetime

from modules.database import (
    execute_query,
    fetch_one
)


BLOOD_GROUPS = [

    "A+","A-",
    "A1+","A1-",
    "A2+","A2-",
    "B+","B-",
    "AB+","AB-",
    "O+","O-",
    "Bombay Blood Group",
    "Rh-null"

]


def generate_donor_id():

    while True:

        donor_id = f"DONOR{random.randint(10000,99999)}"

        existing = fetch_one(

            """

            SELECT donor_id

            FROM donor_table

            WHERE donor_id=%s

            """,

            (donor_id,)

        )

        if not existing:
            return donor_id


def calculate_age(dob):

    today = datetime.today()

    age = (

        today.year
        - dob.year

        - (

            (today.month, today.day)

            <

            (dob.month, dob.day)

        )

    )

    return age


def register_donor(

        full_name,
        dob,
        gender,
        blood_group,
        weight,
        phone,
        email,
        password,
        address,
        aadhaar,  # OPTIONAL
        medical_conditions,
        last_donation_date

):

    existing = fetch_one(

        """

        SELECT donor_id

        FROM donor_table

        WHERE email=%s

        """,

        (email,)

    )

    if existing:

        raise Exception(
            "Email already registered."
        )

    age = calculate_age(dob)

    # ==========================
    # AGE VALIDATION
    # ==========================

    if age < 18:

        raise Exception(
            "Donor must be at least 18 years old."
        )

    if age > 65:

        raise Exception(
            "Donor age cannot exceed 65 years."
        )

    # ==========================
    # WEIGHT VALIDATION
    # ==========================

    try:

        weight = float(weight)

    except:

        raise Exception(
            "Invalid weight."
        )

    if weight < 45:

        raise Exception(
            "Minimum weight required is 45 kg."
        )

    # ==========================
    # PHONE VALIDATION
    # ==========================

    phone = str(phone).strip()

    if not phone.isdigit():

        raise Exception(
            "Phone number must contain only digits."
        )

    if len(phone) != 10:

        raise Exception(
            "Phone number must be exactly 10 digits."
        )

    donor_id = generate_donor_id()

    query = """

    INSERT INTO donor_table(

        donor_id,
        full_name,
        date_of_birth,
        age,
        gender,
        blood_group,
        weight,
        phone_number,
        email,
        password,
        address,
        aadhaar_number,
        medical_conditions,
        last_donation_date

    )

    VALUES(

        %s,%s,%s,%s,%s,%s,%s,
        %s,%s,%s,%s,%s,%s,%s

    )

    """

    execute_query(

        query,

        (

            donor_id,
            full_name,
            dob,
            age,
            gender,
            blood_group,
            weight,
            phone,
            email,
            password,
            address,
            aadhaar,
            medical_conditions,
            last_donation_date

        )

    )

    return donor_id


def get_donor_by_id(donor_id):

    return fetch_one(

        """

        SELECT *

        FROM donor_table

        WHERE donor_id=%s

        """,

        (donor_id,)

    )
