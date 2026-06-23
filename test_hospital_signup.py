from modules.hospital_signup import register_hospital

hospital_id = register_hospital(

    "Apollo Test",

    "REG123456",

    "Multi Speciality",

    2010,

    "9876543210",

    "apollo@test.com",

    "1234",

    "Chennai",

    "Yes",

    "LIC12345",

    500

)

print(hospital_id)
