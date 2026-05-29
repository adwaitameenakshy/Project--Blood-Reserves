import shutil
import os
from datetime import datetime


DB_FILE = "project_bloodbank.db"  # adjust if needed
BACKUP_DIR = "backups"


def create_backup():
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"{BACKUP_DIR}/backup_{timestamp}.db"

    try:
        shutil.copy(DB_FILE, backup_file)
        print(f"Backup created: {backup_file}")
        return True
    except Exception as e:
        print("Backup failed:", e)
        return False
