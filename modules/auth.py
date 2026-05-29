from database import execute_query, fetch_one
import uuid

def generate_id(prefix):
    return prefix + str(uuid.uuid4())[:8]

def donor_signup(name, email, password, gender, blood_group):
    donor_id = generate_id("D")

    query = """
    INSERT INTO donor_table (donor_id, name, email, password, gender, blood_group)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    execute_query(query, (donor_id, name, email, password, gender, blood_group))
    return donor_id

def hospital_signup(name, email, password, address):
    hospital_id = generate_id("H")

    query = """
    INSERT INTO hospital (hospital_id, name, email, password, address)
    VALUES (%s, %s, %s, %s, %s)
    """

    execute_query(query, (hospital_id, name, email, password, address))
    return hospital_id


def login(table, user_id):
    if table == "donor":
        return fetch_one("SELECT * FROM donor_table WHERE donor_id=%s", (user_id,))
    else:
        return fetch_one("SELECT * FROM hospital WHERE hospital_id=%s", (user_id,))
