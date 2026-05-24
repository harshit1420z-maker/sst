# 📚 Student Study Tracker — Setup & Run Guide

## Requirements
- Python 3.8 or higher (comes with Tkinter built-in)
- No external packages required!

## Folder Structure
```
student_tracker/
│
├── main.py              ← Run this file
├── data/
│   └── study_data.json  ← Auto-created, stores all your data
├── modules/
│   ├── __init__.py
│   ├── task_manager.py  ← CRUD logic
│   ├── storage.py       ← JSON save/load
│   ├── statistics.py    ← Progress analytics
│   └── ui.py            ← Full GUI
└── assets/              ← (for future icons/images)
```

## ▶ How to Run (Windows)

### Option A — Double-click (easiest)
1. Right-click `main.py`
2. Select **"Open with"** → **"Python"**

### Option B — Command Prompt
1. Open Command Prompt (`Win + R` → type `cmd` → Enter)
2. Navigate to the folder:
   ```
   cd C:\path\to\student_tracker
   ```
3. Run:
   ```
   python main.py
   ```

### Option C — PowerShell
```powershell
cd C:\path\to\student_tracker
python main.py
```

## Features
- ➕ Add tasks with Subject, Chapter, Subtopic, Date, Priority, Status, Notes
- ✅ Mark tasks Completed (shown in green) or Pending
- 🔍 Search and filter by subject, status
- 📊 Progress dashboard with weekly bar chart
- 💾 Autosave every 60 seconds
- 📤 Export all tasks to CSV
- ✏️ Edit and delete tasks

## Tips
- Completed tasks appear in **green** in the task list
- The weekly chart on the Dashboard shows tasks completed in the last 7 days
- Use the Subject dropdown when adding tasks to reuse existing subjects
