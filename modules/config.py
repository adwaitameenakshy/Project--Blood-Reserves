# ==========================================
# BLOODBRIDGE CONFIGURATION
# ==========================================

APP_NAME = "BloodBridge"

# ==========================================
# DATABASE
# ==========================================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root123",
    "database": "bloodbridge",
    "charset": "utf8"
}

# ==========================================
# ASSETS
# ==========================================

LOGO_PATH = "assets/Logo.jpeg"

PROFILE_ICON_PATH = "assets/profile icon.jpg"

DESCRIPTION_FILE = "assets/desc_main.txt"

# ==========================================
# APP COLORS
# ==========================================

MAIN_GREEN = "#2E8B57"

DONOR_RED = "#B22222"

HEADER_BLUE = "#1F6AA5"

BACKGROUND = "#F5F5F5"

# ==========================================
# ELIGIBILITY RULES
# ==========================================

MALE_WAIT_DAYS = 90

FEMALE_WAIT_DAYS = 120

# ==========================================
# AUTO LOGIN
# ==========================================

AUTO_LOGIN_FILE = "temp/autologin.dat"

# ==========================================
# BACKUPS
# ==========================================

BACKUP_FOLDER = "backups"

EXPORT_FOLDER = "exports"

# ==========================================
# APP SETTINGS
# ==========================================

ANIMATION_SPEED = 50

NOTIFICATION_CHECK_SECONDS = 30

WINDOW_WIDTH = 1200

WINDOW_HEIGHT = 700
