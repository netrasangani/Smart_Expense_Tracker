import os

# Project Root Directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Folder Paths
DATA_DIR = os.path.join(BASE_DIR, "data")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# File Paths
EXPENSE_FILE = os.path.join(DATA_DIR, "expenses.json")
LOG_FILE = os.path.join(LOGS_DIR, "expense_tracker.log")

# Application Settings
DEFAULT_BUDGET = 10000
CURRENCY = "₹"