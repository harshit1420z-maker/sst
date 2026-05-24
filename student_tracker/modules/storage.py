"""
storage.py - Handles all local data storage using JSON.
Automatically saves and loads data from data/study_data.json
"""

import json
import os
from datetime import datetime


DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "study_data.json")


def ensure_data_file():
    """Make sure the data folder and JSON file exist."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    if not os.path.exists(DATA_FILE):
        default_data = {
            "tasks": [],
            "subjects": [],
            "last_updated": datetime.now().isoformat()
        }
        save_data(default_data)


def load_data():
    """Load all data from the JSON file."""
    ensure_data_file()
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Error loading data: {e}")
        return {"tasks": [], "subjects": [], "last_updated": datetime.now().isoformat()}


def save_data(data):
    """Save all data to the JSON file."""
    ensure_data_file()
    try:
        data["last_updated"] = datetime.now().isoformat()
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"Error saving data: {e}")
        return False


def export_to_csv(filepath):
    """Export all tasks to a CSV file for reporting."""
    import csv
    data = load_data()
    tasks = data.get("tasks", [])
    if not tasks:
        return False
    try:
        fieldnames = ["id", "subject", "topic", "subtopic", "date", "priority", "status", "notes"]
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(tasks)
        return True
    except IOError as e:
        print(f"Error exporting CSV: {e}")
        return False
