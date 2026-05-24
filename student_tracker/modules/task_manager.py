"""
task_manager.py - Handles all task/topic/subtopic CRUD operations.
"""

import uuid
from datetime import datetime
from modules.storage import load_data, save_data


class TaskManager:
    """Manages all study tasks and subject/topic/subtopic data."""

    def __init__(self):
        self.data = load_data()

    def reload(self):
        """Reload data from disk."""
        self.data = load_data()

    def _save(self):
        """Internal helper to save current data."""
        save_data(self.data)

    # ──────────────── TASK OPERATIONS ────────────────

    def add_task(self, subject, topic, subtopic, date, priority, status, notes):
        """Add a new study task."""
        # Validate required fields
        if not subject.strip() or not topic.strip():
            raise ValueError("Subject and Topic are required fields.")

        task = {
            "id": str(uuid.uuid4()),
            "subject": subject.strip(),
            "topic": topic.strip(),
            "subtopic": subtopic.strip(),
            "date": date,  # String format: YYYY-MM-DD
            "priority": priority,      # High / Medium / Low
            "status": status,          # Completed / Pending
            "notes": notes.strip(),
            "created_at": datetime.now().isoformat()
        }
        self.data["tasks"].append(task)

        # Auto-add subject if new
        if subject.strip() not in self.data.get("subjects", []):
            self.data.setdefault("subjects", []).append(subject.strip())

        self._save()
        return task

    def get_all_tasks(self):
        """Return all tasks."""
        return self.data.get("tasks", [])

    def get_task_by_id(self, task_id):
        """Find a task by its ID."""
        for task in self.data.get("tasks", []):
            if task["id"] == task_id:
                return task
        return None

    def update_task(self, task_id, **kwargs):
        """Update fields of an existing task."""
        tasks = self.data.get("tasks", [])
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                for key, value in kwargs.items():
                    if key in task:
                        tasks[i][key] = value
                self._save()
                return True
        return False

    def delete_task(self, task_id):
        """Delete a task by its ID."""
        tasks = self.data.get("tasks", [])
        original_len = len(tasks)
        self.data["tasks"] = [t for t in tasks if t["id"] != task_id]
        if len(self.data["tasks"]) < original_len:
            self._save()
            return True
        return False

    def mark_completed(self, task_id):
        """Mark a task as Completed."""
        return self.update_task(task_id, status="Completed")

    def mark_pending(self, task_id):
        """Mark a task as Pending."""
        return self.update_task(task_id, status="Pending")

    # ──────────────── FILTER / SEARCH ────────────────

    def filter_tasks(self, subject=None, status=None, date=None, search_text=None):
        """Filter tasks by subject, status, date, or keyword search."""
        tasks = self.data.get("tasks", [])
        if subject and subject != "All":
            tasks = [t for t in tasks if t["subject"].lower() == subject.lower()]
        if status and status != "All":
            tasks = [t for t in tasks if t["status"] == status]
        if date:
            tasks = [t for t in tasks if t["date"] == date]
        if search_text:
            kw = search_text.lower()
            tasks = [t for t in tasks if
                     kw in t["subject"].lower() or
                     kw in t["topic"].lower() or
                     kw in t["subtopic"].lower() or
                     kw in t["notes"].lower()]
        return tasks

    def get_subjects(self):
        """Return list of all unique subjects."""
        return sorted(self.data.get("subjects", []))

    # ──────────────── WEEK DATA FOR CHART ────────────────

    def get_weekly_completed(self):
        """Return count of completed tasks per day for the last 7 days."""
        from datetime import timedelta
        today = datetime.now().date()
        result = {}
        for i in range(6, -1, -1):
            day = today - timedelta(days=i)
            label = day.strftime("%a\n%d %b")
            result[label] = 0
        tasks = self.data.get("tasks", [])
        for task in tasks:
            if task["status"] == "Completed":
                try:
                    task_date = datetime.strptime(task["date"], "%Y-%m-%d").date()
                    if (today - task_date).days < 7:
                        label = task_date.strftime("%a\n%d %b")
                        if label in result:
                            result[label] += 1
                except ValueError:
                    pass
        return result
