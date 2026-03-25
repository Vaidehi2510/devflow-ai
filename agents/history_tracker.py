import json
import os
from datetime import datetime

HISTORY_FILE = "pipeline_history.json"

def save_run(issue_title: str, language: str, files: int, risk: str, mr_url: str, duration: int, tokens: int):
    history = load_history()
    history.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "issue": issue_title,
        "language": language,
        "files": files,
        "risk": risk,
        "mr_url": mr_url,
        "duration": duration,
        "tokens": tokens,
        "cost": round(tokens * 0.00000025, 4)
    })
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def load_history() -> list:
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)