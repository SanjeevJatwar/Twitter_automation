import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

project_name = "twitter_automation"

list_of_files = [

    # Core package
    f"src/{project_name}/__init__.py",

    # Tweet generation
    f"src/{project_name}/generator/__init__.py",
    f"src/{project_name}/generator/tweet_generator.py",

    # Posting logic
    f"src/{project_name}/poster/__init__.py",
    f"src/{project_name}/poster/post_tweet.py",

    # Analytics
    f"src/{project_name}/analytics/__init__.py",
    f"src/{project_name}/analytics/fetch_metrics.py",

    # Feedback loop
    f"src/{project_name}/optimizer/__init__.py",
    f"src/{project_name}/optimizer/feedback_loop.py",

    # Config
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",

    # Data storage
    "data/tweets.json",
    "data/analytics.json",

    # Entry & meta
    "main.py",
    "requirements.txt",
    ".env"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir}")

    if not filepath.exists():
        with open(filepath, "w") as f:
            pass
        logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"Already exists: {filepath}")
