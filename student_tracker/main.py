"""
main.py - Entry point for Student Study Tracker.

Run this file to start the application:
    python main.py
"""

import sys
import os

# ── Add project root to path so imports work correctly ──
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.ui import StudyTrackerApp


def main():
    """Launch the Study Tracker application."""
    app = StudyTrackerApp()
    app.mainloop()


if __name__ == "__main__":
    main()
