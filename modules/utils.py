import random
import socket

from datetime import date


# ==========================================
# DONOR ID GENERATION
# ==========================================

def generate_donor_id():

    return f"DONOR{random.randint(10000,99999)}"


# ==========================================
# HOSPITAL ID GENERATION
# ==========================================

def generate_hospital_id():

    return f"HOSP{random.randint(10000,99999)}"


# ==========================================
# INTERNET CHECK
# ==========================================

def internet_available():

    try:

        socket.create_connection(
            ("8.8.8.8", 53),
            timeout=3
        )

        return True

    except:

        return False


# ==========================================
# DONATION ELIGIBILITY
# ==========================================

def is_eligible(last_donation_date, gender):

    if last_donation_date is None:
        return True

    days_passed = (
        date.today() - last_donation_date
    ).days

    if gender.lower() == "male":

        return days_passed >= 90

    elif gender.lower() == "female":

        return days_passed >= 120

    return False


# ==========================================
# BLOOD COMPATIBILITY
# ==========================================

COMPATIBILITY = {

    "O-": [
        "O-","O+",
        "A-","A+",
        "B-","B+",
        "AB-","AB+"
    ],

    "O+": [
        "O+",
        "A+",
        "B+",
        "AB+"
    ],

    "A-": [
        "A-",
        "A+",
        "AB-",
        "AB+"
    ],

    "A+": [
        "A+",
        "AB+"
    ],

    "B-": [
        "B-",
        "B+",
        "AB-",
        "AB+"
    ],

    "B+": [
        "B+",
        "AB+"
    ],

    "AB-": [
        "AB-",
        "AB+"
    ],

    "AB+": [
        "AB+"
    ]
}


def is_compatible(
        donor_group,
        required_group
):

    compatible = COMPATIBILITY.get(
        donor_group,
        []
    )

    return required_group in compatible
