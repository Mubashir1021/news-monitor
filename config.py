import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

NEWS_URL_DAWN_NEWS = os.getenv("NEWS_URL_DAWN_NEWS")
NEWS_URL_NEW_YORK_TIMES = os.getenv("NEWS_URL_NEW_YORK_TIMES")

# Backward-compatible alias for older code that expects a single URL setting.
NEWS_URL = NEWS_URL_DAWN_NEWS

EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")

# --- Keyword alerts (added 3 Dec 2026) ---
# Stories whose headline contains one of these words get a highlighted
# "Keyword alerts" section at the top of the hourly email, and the email
# subject names the keywords that matched.
# Matching is case-insensitive ("karachi" matches "Karachi") and matches
# whole words only, so a short keyword like "AI" will not match "said".
# Edit this list to change what you are alerted about. Leave it empty
# (KEYWORDS = []) to turn keyword alerts off.
KEYWORDS = ["cricket", "IMF", "Karachi"]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0 Safari/537.36"
    )
}

OUTPUT_CSV = Path("data/headlines.csv")
SENT_OUTPUT_CSV = Path("data/sent-headlines.csv")
LOG_FILE = Path("data/logs/app.log")

MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 5

MAX_AGE_HOURS = 1
# How far back the digest looks: stories published within the last
# MAX_AGE_HOURS are included. Change this number to change the window
# (was 6 hours; set back to 1 on 13 Dec 2026). utils/parse.py reads
# this value.
