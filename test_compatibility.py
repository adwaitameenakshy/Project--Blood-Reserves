from modules.blood_compatibility import can_donate

print(
    can_donate(
        "O-",
        "AB+"
    )
)

print(
    can_donate(
        "AB+",
        "O-"
    )
)

print(
    can_donate(
        "Bombay Blood Group",
        "O+"
    )
)
