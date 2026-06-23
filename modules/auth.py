from modules.database import (
    execute_query,
    fetch_one
)


# ==========================================
# DONOR LOGIN
# ==========================================

def donor_login(
        donor_id,
        password
):

    query = """
    SELECT *
    FROM donor_table
    WHERE donor_id=%s
    AND password=%s
    """

    return fetch_one(
        query,
        (donor_id, password)
    )


# ==========================================
# HOSPITAL LOGIN
# ==========================================

def hospital_login(
        hospital_id,
        password
):

    query = """
    SELECT *
    FROM hospital_table
    WHERE hospital_id=%s
    AND password=%s
    """

    return fetch_one(
        query,
        (hospital_id, password)
    )
