from datetime import date

from modules.donor_signup import register_donor


donor_id = register_donor(

    full_name="Test User",

    dob=date(2000,1,1),

    gender="Female",

    blood_group="O+",

    phone="9876543210",

    email="testuser123@gmail.com",

    password="123",

    address="Chennai",

    medical_conditions="None",

    last_donation_date=date(2025,1,1)

)

print(donor_id)
