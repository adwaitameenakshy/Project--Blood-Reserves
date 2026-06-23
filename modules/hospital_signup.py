import random
from datetime import datetime

from modules.database import (
    execute_query,
    fetch_one
)


def generate_hospital_id():

    while True:

        hospital_id = f"HOSP{random.randint(10000,99999)}"

        existing = fetch_one(

            """

            SELECT hospital_id

            FROM hospital_table

            WHERE hospital_id=%s

            """,

            (hospital_id,)

        )

        if not existing:
            return hospital_id


def register_hospital(

        hospital_name,
        registration_id,
        hospital_type,
        year_established,
        phone_number,
        email,
        password,
        address,
        has_blood_bank,
        blood_bank_license_number,
        blood_storage_capacity

):

    existing_email = fetch_one(

        """
        SELECT hospital_id
        FROM hospital_table
        WHERE email=%s
        """,

        (email,)
    )

    if existing_email:

        raise Exception(
            "Email already registered."
        )

    existing_registration = fetch_one(

        """
        SELECT hospital_id
        FROM hospital_table
        WHERE registration_id=%s
        """,

        (registration_id,)
    )

    if existing_registration:

        raise Exception(
            "Registration ID already exists."
        )

    # ==========================
    # PHONE VALIDATION
    # ==========================

    phone_number = str(phone_number).strip()

    if not phone_number.isdigit():

        raise Exception(
            "Phone number must contain only digits."
        )

    if len(phone_number) != 10:

        raise Exception(
            "Phone number must be exactly 10 digits."
        )

    # ==========================
    # YEAR VALIDATION
    # ==========================

    current_year = datetime.now().year

    try:

        year_established = int(
            year_established
        )

    except:

        raise Exception(
            "Invalid year established."
        )

    if year_established < 1800:

        raise Exception(
            "Year established is invalid."
        )

    if year_established > current_year:

        raise Exception(
            "Year established cannot be in the future."
        )

    # ==========================
    # BLOOD BANK VALIDATION
    # ==========================

    if has_blood_bank == "Yes":

        if not blood_bank_license_number.strip():

            raise Exception(
                "Blood bank license number is required."
            )

        try:

            blood_storage_capacity = int(
                blood_storage_capacity
            )

        except:

            raise Exception(
                "Invalid blood storage capacity."
            )

        if blood_storage_capacity <= 0:

            raise Exception(
                "Blood storage capacity must be greater than 0."
            )

    else:

        blood_bank_license_number = ""

        blood_storage_capacity = 0

    hospital_id = generate_hospital_id()

    query = """

    INSERT INTO hospital_table(

        hospital_id,
        hospital_name,
        registration_id,
        hospital_type,
        year_established,
        phone_number,
        email,
        password,
        address,
        has_blood_bank,
        blood_bank_license_number,
        blood_storage_capacity

    )

    VALUES(

        %s,%s,%s,%s,%s,%s,
        %s,%s,%s,%s,%s,%s

    )

    """

    execute_query(

        query,

        (

            hospital_id,
            hospital_name,
            registration_id,
            hospital_type,
            year_established,
            phone_number,
            email,
            password,
            address,
            has_blood_bank,
            blood_bank_license_number,
            blood_storage_capacity

        )

    )

    return hospital_id
