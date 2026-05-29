from database import fetch_query, execute_query
from utils import is_compatible
from datetime import datetime


# =========================
# FIND MATCHING DONORS
# =========================

def get_matching_donors(required_blood_group):
    donors = fetch_query("SELECT * FROM donor_table")

    matches = []

    for donor in donors:
        if is_compatible(donor["blood_group"], required_blood_group):
            matches.append(donor)

    return matches


# =========================
# PROCESS BLOOD REQUESTS
# =========================

def process_requests():
    requests = fetch_query("SELECT * FROM blood_requests WHERE status = 'pending'")

    for req in requests:
        blood_group = req["blood_group"]
        request_id = req["id"]

        matched_donors = get_matching_donors(blood_group)

        if not matched_donors:
            continue

        # pick first available donor (simple strategy for now)
        donor = matched_donors[0]

        # update request as accepted
        execute_query(
            "UPDATE blood_requests SET status = %s, donor_id = %s WHERE id = %s",
            ("accepted", donor["donor_id"], request_id)
        )

        # log notification
        execute_query(
            "INSERT INTO notifications (user_id, message, created_at) VALUES (%s, %s, %s)",
            (
                donor["donor_id"],
                f"You are matched for a {blood_group} donation request",
                datetime.now()
            )
        )


# =========================
# RUN SCHEDULER MANUALLY
# =========================

if __name__ == "__main__":
    print("Scheduler running...")
    process_requests()
    print("Done processing requests.")
