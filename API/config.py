from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DB_PATH = BASE_DIR / "Database" / "learner_insights.db"

# At-risk thresholds
RISK_AVERAGE_THRESHOLD = 40
RISK_DECLINE_THRESHOLD = 15
RISK_ABSENCE_THRESHOLD = 2