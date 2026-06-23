# ==========================================
# BLOOD COMPATIBILITY ENGINE
# ==========================================

COMPATIBILITY = {

    "O-": [
        "O-",
        "O+",
        "A-",
        "A+",
        "B-",
        "B+",
        "AB-",
        "AB+"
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
    ],

    "A1+": [
        "A1+",
        "AB+"
    ],

    "A1-": [
        "A1-",
        "A1+",
        "AB-",
        "AB+"
    ],

    "A2+": [
        "A2+",
        "AB+"
    ],

    "A2-": [
        "A2-",
        "A2+",
        "AB-",
        "AB+"
    ],

    "Bombay Blood Group": [
        "Bombay Blood Group"
    ],

    "Rh-null": [
        "Rh-null"
    ]

}


def can_donate(
        donor_group,
        recipient_group
):

    if donor_group not in COMPATIBILITY:

        return False

    return (

        recipient_group

        in

        COMPATIBILITY[donor_group]

    )


def is_valid_blood_group(
        blood_group
):

    return blood_group in COMPATIBILITY
