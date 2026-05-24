"""
statistics.py - Computes study progress analytics.
"""


class StudyStatistics:
    """Calculates study statistics from task data."""

    def __init__(self, task_manager):
        self.tm = task_manager

    def get_overall_stats(self):
        """Return total, completed, pending counts and completion %."""
        tasks = self.tm.get_all_tasks()
        total = len(tasks)
        completed = sum(1 for t in tasks if t["status"] == "Completed")
        pending = total - completed
        percent = round((completed / total * 100), 1) if total > 0 else 0.0
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "percent": percent
        }

    def get_subject_stats(self):
        """Return per-subject stats: {subject: {total, completed, percent}}"""
        tasks = self.tm.get_all_tasks()
        subject_data = {}
        for task in tasks:
            subj = task["subject"]
            if subj not in subject_data:
                subject_data[subj] = {"total": 0, "completed": 0}
            subject_data[subj]["total"] += 1
            if task["status"] == "Completed":
                subject_data[subj]["completed"] += 1
        for subj in subject_data:
            t = subject_data[subj]["total"]
            c = subject_data[subj]["completed"]
            subject_data[subj]["percent"] = round((c / t * 100), 1) if t > 0 else 0.0
        return subject_data
