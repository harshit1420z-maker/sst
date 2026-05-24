"""
ui.py - Student Study Tracker
Simple beginner-style Tkinter UI. No fancy stuff.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.task_manager import TaskManager
from modules.statistics import StudyStatistics


class StudyTrackerApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.task_manager = TaskManager()
        self.stats = StudyStatistics(self.task_manager)
        self.selected_task_id = None

        self.title("Study Tracker")
        self.geometry("900x600")
        self.configure(bg="#f0f0f0")

        self._build_ui()
        self._load_tasks()
        self._autosave()

    # ── Build the main UI ──

    def _build_ui(self):

        # Top buttons (tabs)
        tab_frame = tk.Frame(self, bg="#f0f0f0")
        tab_frame.pack(fill="x", padx=10, pady=10)

        tk.Button(tab_frame, text="All Tasks", width=12,
                  command=self._show_tasks).pack(side="left", padx=3)

        tk.Button(tab_frame, text="Add Task", width=12,
                  command=self._show_add_form).pack(side="left", padx=3)

        tk.Button(tab_frame, text="Progress", width=12,
                  command=self._show_progress).pack(side="left", padx=3)

        # Main area (changes based on which button clicked)
        self.main_area = tk.Frame(self, bg="#f0f0f0")
        self.main_area.pack(fill="both", expand=True, padx=10, pady=5)

        # Show tasks by default
        self._show_tasks()

    def _clear_main(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()

    # ── ALL TASKS PAGE ──

    def _show_tasks(self):
        self._clear_main()
        self.task_manager.reload()

        tk.Label(self.main_area, text="All Tasks",
                 font=("Arial", 14, "bold"), bg="#f0f0f0").pack(anchor="w")

        # Task list using Listbox style with Treeview
        columns = ("Subject", "Topic", "Subtopic", "Date", "Priority", "Status")
        self.tree = ttk.Treeview(self.main_area, columns=columns,
                                 show="headings", height=15)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        # Green tag for completed
        self.tree.tag_configure("done", foreground="green")

        scrollbar = ttk.Scrollbar(self.main_area, orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, pady=5)
        scrollbar.pack(side="left", fill="y", pady=5)

        # Action buttons below
        btn_frame = tk.Frame(self.main_area, bg="#f0f0f0")
        btn_frame.pack(side="bottom", fill="x", pady=5)

        tk.Button(btn_frame, text="Mark Done", width=12,
                  command=self._mark_done).pack(side="left", padx=3)

        tk.Button(btn_frame, text="Mark Pending", width=12,
                  command=self._mark_pending).pack(side="left", padx=3)

        tk.Button(btn_frame, text="Edit", width=8,
                  command=self._edit_task).pack(side="left", padx=3)

        tk.Button(btn_frame, text="Delete", width=8,
                  command=self._delete_task).pack(side="left", padx=3)

        self._load_tasks()

    def _load_tasks(self):
        if not hasattr(self, "tree"):
            return

        # Clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        tasks = self.task_manager.get_all_tasks()

        for task in tasks:
            tag = "done" if task["status"] == "Completed" else ""
            self.tree.insert("", "end", iid=task["id"],
                             values=(
                                 task["subject"],
                                 task["topic"],
                                 task.get("subtopic", ""),
                                 task["date"],
                                 task.get("priority", ""),
                                 task["status"]
                             ),
                             tags=(tag,))

    def _get_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No selection", "Please select a task first.")
            return None
        return selected[0]

    def _mark_done(self):
        task_id = self._get_selected()
        if task_id:
            self.task_manager.mark_completed(task_id)
            self._load_tasks()

    def _mark_pending(self):
        task_id = self._get_selected()
        if task_id:
            self.task_manager.mark_pending(task_id)
            self._load_tasks()

    def _delete_task(self):
        task_id = self._get_selected()
        if task_id:
            confirm = messagebox.askyesno("Delete", "Delete this task?")
            if confirm:
                self.task_manager.delete_task(task_id)
                self._load_tasks()

    def _edit_task(self):
        task_id = self._get_selected()
        if task_id:
            self.selected_task_id = task_id
            task = self.task_manager.get_task_by_id(task_id)
            self._show_add_form(prefill=task)

    # ── ADD / EDIT TASK FORM ──

    def _show_add_form(self, prefill=None):
        self._clear_main()
        is_edit = prefill is not None

        title = "Edit Task" if is_edit else "Add New Task"
        tk.Label(self.main_area, text=title,
                 font=("Arial", 14, "bold"), bg="#f0f0f0").grid(
            row=0, column=0, columnspan=2, pady=10, sticky="w")

        # Labels and entry fields
        labels = ["Subject:", "Chapter/Topic:", "Subtopic:",
                  "Date (YYYY-MM-DD):", "Priority:", "Status:", "Notes:"]

        self.subject_var   = tk.StringVar(value=prefill["subject"]   if prefill else "")
        self.topic_var     = tk.StringVar(value=prefill["topic"]     if prefill else "")
        self.subtopic_var  = tk.StringVar(value=prefill.get("subtopic","") if prefill else "")
        self.date_var      = tk.StringVar(value=prefill["date"]      if prefill else datetime.now().strftime("%Y-%m-%d"))
        self.priority_var  = tk.StringVar(value=prefill.get("priority","Medium") if prefill else "Medium")
        self.status_var    = tk.StringVar(value=prefill.get("status","Pending")  if prefill else "Pending")

        row = 1

        # Subject
        tk.Label(self.main_area, text="Subject:", bg="#f0f0f0").grid(
            row=row, column=0, sticky="w", pady=4)
        tk.Entry(self.main_area, textvariable=self.subject_var, width=30).grid(
            row=row, column=1, sticky="w", pady=4)
        row += 1

        # Topic
        tk.Label(self.main_area, text="Chapter/Topic:", bg="#f0f0f0").grid(
            row=row, column=0, sticky="w", pady=4)
        tk.Entry(self.main_area, textvariable=self.topic_var, width=30).grid(
            row=row, column=1, sticky="w", pady=4)
        row += 1

        # Subtopic
        tk.Label(self.main_area, text="Subtopic:", bg="#f0f0f0").grid(
            row=row, column=0, sticky="w", pady=4)
        tk.Entry(self.main_area, textvariable=self.subtopic_var, width=30).grid(
            row=row, column=1, sticky="w", pady=4)
        row += 1

        # Date
        tk.Label(self.main_area, text="Date (YYYY-MM-DD):", bg="#f0f0f0").grid(
            row=row, column=0, sticky="w", pady=4)
        tk.Entry(self.main_area, textvariable=self.date_var, width=30).grid(
            row=row, column=1, sticky="w", pady=4)
        row += 1

        # Priority dropdown
        tk.Label(self.main_area, text="Priority:", bg="#f0f0f0").grid(
            row=row, column=0, sticky="w", pady=4)
        ttk.Combobox(self.main_area, textvariable=self.priority_var,
                     values=["High", "Medium", "Low"],
                     state="readonly", width=28).grid(
            row=row, column=1, sticky="w", pady=4)
        row += 1

        # Status dropdown
        tk.Label(self.main_area, text="Status:", bg="#f0f0f0").grid(
            row=row, column=0, sticky="w", pady=4)
        ttk.Combobox(self.main_area, textvariable=self.status_var,
                     values=["Pending", "Completed"],
                     state="readonly", width=28).grid(
            row=row, column=1, sticky="w", pady=4)
        row += 1

        # Notes
        tk.Label(self.main_area, text="Notes:", bg="#f0f0f0").grid(
            row=row, column=0, sticky="nw", pady=4)
        self.notes_box = tk.Text(self.main_area, width=30, height=4)
        self.notes_box.grid(row=row, column=1, sticky="w", pady=4)
        if prefill and prefill.get("notes"):
            self.notes_box.insert("1.0", prefill["notes"])
        row += 1

        # Save button
        save_text = "Update Task" if is_edit else "Save Task"
        tk.Button(self.main_area, text=save_text, width=14,
                  command=lambda: self._save_task(is_edit)).grid(
            row=row, column=1, sticky="w", pady=10)

        row += 1

        # Cancel button
        tk.Button(self.main_area, text="Cancel", width=10,
                  command=self._show_tasks).grid(
            row=row, column=1, sticky="w")

        self.main_area.columnconfigure(0, minsize=160)

    def _save_task(self, is_edit):
        subject  = self.subject_var.get().strip()
        topic    = self.topic_var.get().strip()
        subtopic = self.subtopic_var.get().strip()
        date     = self.date_var.get().strip()
        priority = self.priority_var.get()
        status   = self.status_var.get()
        notes    = self.notes_box.get("1.0", "end-1c").strip()

        # Basic validation
        if not subject:
            messagebox.showerror("Error", "Subject is required.")
            return
        if not topic:
            messagebox.showerror("Error", "Topic is required.")
            return

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Date must be YYYY-MM-DD format.")
            return

        if is_edit:
            self.task_manager.update_task(
                self.selected_task_id,
                subject=subject, topic=topic, subtopic=subtopic,
                date=date, priority=priority, status=status, notes=notes
            )
            messagebox.showinfo("Done", "Task updated!")
        else:
            self.task_manager.add_task(
                subject, topic, subtopic,
                date, priority, status, notes
            )
            messagebox.showinfo("Done", "Task added!")

        self._show_tasks()

    # ── PROGRESS PAGE ──

    def _show_progress(self):
        self._clear_main()
        self.task_manager.reload()

        stats      = self.stats.get_overall_stats()
        subj_stats = self.stats.get_subject_stats()
        week_data  = self.task_manager.get_weekly_completed()

        tk.Label(self.main_area, text="Progress",
                 font=("Arial", 14, "bold"), bg="#f0f0f0").pack(anchor="w")

        # Overall numbers
        info = tk.Frame(self.main_area, bg="#f0f0f0")
        info.pack(anchor="w", pady=8)

        tk.Label(info, text=f"Total tasks:     {stats['total']}",
                 font=("Arial", 11), bg="#f0f0f0").grid(row=0, column=0, sticky="w")
        tk.Label(info, text=f"Completed:       {stats['completed']}",
                 font=("Arial", 11), bg="#f0f0f0", fg="green").grid(row=1, column=0, sticky="w")
        tk.Label(info, text=f"Pending:         {stats['pending']}",
                 font=("Arial", 11), bg="#f0f0f0", fg="orange").grid(row=2, column=0, sticky="w")
        tk.Label(info, text=f"Completion:      {stats['percent']}%",
                 font=("Arial", 11, "bold"), bg="#f0f0f0").grid(row=3, column=0, sticky="w")

        # Subject wise
        if subj_stats:
            tk.Label(self.main_area, text="Subject-wise:",
                     font=("Arial", 11, "bold"), bg="#f0f0f0").pack(anchor="w", pady=(12, 4))
            for subj, s in subj_stats.items():
                tk.Label(self.main_area,
                         text=f"  {subj}:  {s['completed']}/{s['total']}  ({s['percent']}%)",
                         font=("Arial", 10), bg="#f0f0f0").pack(anchor="w")

        # Weekly chart
        tk.Label(self.main_area, text="Tasks completed this week:",
                 font=("Arial", 11, "bold"), bg="#f0f0f0").pack(anchor="w", pady=(16, 4))

        chart = tk.Canvas(self.main_area, bg="white", height=160, width=500)
        chart.pack(anchor="w", pady=4)

        max_val = max(week_data.values()) if week_data else 1
        max_val = max(max_val, 1)

        bar_w   = 40
        gap     = 20
        x       = 30
        chart_h = 120

        for label, val in week_data.items():
            bar_h = int((val / max_val) * chart_h)
            y_top = chart_h - bar_h + 10

            # Only completed bars are green, empty bars are grey
            color = "green" if val > 0 else "#cccccc"
            chart.create_rectangle(x, y_top, x + bar_w, chart_h + 10,
                                   fill=color, outline="")

            # Number on top
            if val > 0:
                chart.create_text(x + bar_w // 2, y_top - 10,
                                  text=str(val), font=("Arial", 9))

            # Day label
            chart.create_text(x + bar_w // 2, chart_h + 26,
                               text=label, font=("Arial", 8),
                               justify="center")
            x += bar_w + gap

    # ── AUTOSAVE ──

    def _autosave(self):
        self.task_manager._save()
        self.after(60000, self._autosave)

