import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

# Project root
ROOT_DIR = Path(__file__).resolve().parents[3]

# Data paths
DATA_DIR = ROOT_DIR / "data"
TWEETS_FILE = DATA_DIR / "tweets.json"
ANALYTICS_FILE = DATA_DIR / "analytics.json"

# Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# X / Twitter
X_API_KEY = os.getenv("X_API_KEY")
X_API_SECRET = os.getenv("X_API_SECRET")
X_ACCESS_TOKEN = os.getenv("X_ACCESS_TOKEN")
X_ACCESS_SECRET = os.getenv("X_ACCESS_SECRET")
