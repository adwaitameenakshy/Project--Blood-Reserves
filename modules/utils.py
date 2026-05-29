import hashlib
import random
import string
import socket

from datetime import datetime


# =========================
# HASH PASSWORD
# =========================

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# =========================
# VERIFY PASSWORD
# =========================

def verify_password(password, hashed_password):
    return hash_password(password) == hashed_password


# =========================
# GENERATE DONOR ID
# =========================

def generate_donor_id():
    number = random.randint(10000, 99999)
    return f"DONOR{number}"


# =========================
# GENERATE HOSPITAL ID
# =========================

def generate_hospital_id():
    number = random.randint(10000, 99999)
    return f"HOSP{number}"


# =========================
# CHECK INTERNET CONNECTION
# =========================

def check_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False


# =========================
# BLOOD COMPATIBILITY
# =========================

COMPATIBILITY = {

    "O-": [
        "O-", "O+", "A-", "A+",
        "B-", "B+", "AB-", "AB+"
    ],

    "O+": [
        "O+", "A+", "B+", "AB+"
    ],

    "A-": [
        "A-", "A+", "AB-", "AB+"
    ],

    "A+": [
        "A+", "AB+"
    ],

    "B-": [
        "B-", "B+", "AB-", "AB+"
    ],

    "B+": [
        "B+", "AB+"
    ],

    "AB-": [
        "AB-", "AB+"
    ],

    "AB+": [
        "AB+"
    ]
}


# =========================
# CHECK BLOOD COMPATIBILITY
# =========================

def is_compatible(donor_group, requested_group):
    compatible_groups = COMPATIBILITY.get(donor_group, [])

    return requested_group in compatible_groups


# =========================
# CHECK DONATION ELIGIBILITY
# =========================

def is_eligible(last_donation_date, gender):

    if not last_donation_date:
        return True

    today = datetime.today().date()

    difference = (today - last_donation_date).days

    if gender.lower() == "male":
        return difference >= 90

    return difference >= 120
