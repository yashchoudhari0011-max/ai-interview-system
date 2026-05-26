import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import os
import pandas as pd


class AIInterviewDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Interview System Dashboard")
        self.root.geometry("1000x650")
        self.root.configure(bg="#1e1e1e")

        # -----------------------------
        # STYLE
        # -----------------------------
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="black",
            rowheight=30,
            fieldbackground="white"
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 11, "bold")
        )

        # -----------------------------
        # TITLE
        # -----------------------------
        title = tk.Label(
            root,
            text="AI Interview Behavioral Analysis System",
            font=("Arial", 24, "bold"),
            bg="#1e1e1e",
            fg="#00ff99"
        )
        title.pack(pady=20)

        # -----------------------------
        # BUTTON FRAME
        # -----------------------------
        button_frame = tk.Frame(root, bg="#1e1e1e")
        button_frame.pack(pady=10)

        # Start Interview Button
        start_btn = tk.Button(
            button_frame,
            text="Start Interview",
            font=("Arial", 14, "bold"),
            bg="#28a745",
            fg="white",
            width=18,
            height=2,
            command=self.start_interview
        )
        start_btn.grid(row=0, column=0, padx=10, pady=10)

        # View Report Button
        report_btn = tk.Button(
            button_frame,
            text="View Report",
            font=("Arial", 14, "bold"),
            bg="#007bff",
            fg="white",
            width=18,
            height=2,
            command=self.load_report
        )
        report_btn.grid(row=0, column=1, padx=10, pady=10)

        # Open Reports Folder Button
        folder_btn = tk.Button(
            button_frame,
            text="Open Reports Folder",
            font=("Arial", 14, "bold"),
            bg="#6f42c1",
            fg="white",
            width=18,
            height=2,
            command=self.open_reports_folder
        )
        folder_btn.grid(row=0, column=2, padx=10, pady=10)

        # Clear Report Button
        clear_btn = tk.Button(
            button_frame,
            text="Clear Report",
            font=("Arial", 14, "bold"),
            bg="#dc3545",
            fg="white",
            width=18,
            height=2,
            command=self.clear_report
        )
        clear_btn.grid(row=0, column=3, padx=10, pady=10)

        # -----------------------------
        # STATUS LABEL
        # -----------------------------
        self.status_label = tk.Label(
            root,
            text="Status: Ready",
            font=("Arial", 14),
            bg="#1e1e1e",
            fg="white"
        )
        self.status_label.pack(pady=10)

        # -----------------------------
        # SUMMARY FRAME
        # -----------------------------
        summary_frame = tk.Frame(root, bg="#1e1e1e")
        summary_frame.pack(pady=10)

        self.confidence_label = tk.Label(
            summary_frame,
            text="Confidence Level: -",
            font=("Arial", 14, "bold"),
            bg="#1e1e1e",
            fg="#00ff99"
        )
        self.confidence_label.grid(row=0, column=0, padx=20)

        self.happy_label = tk.Label(
            summary_frame,
            text="Happy Count: -",
            font=("Arial", 14),
            bg="#1e1e1e",
            fg="white"
        )
        self.happy_label.grid(row=0, column=1, padx=20)

        self.neutral_label = tk.Label(
            summary_frame,
            text="Neutral Count: -",
            font=("Arial", 14),
            bg="#1e1e1e",
            fg="white"
        )
        self.neutral_label.grid(row=0, column=2, padx=20)

        # -----------------------------
        # TABLE FRAME
        # -----------------------------
        table_frame = tk.Frame(root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=20)

        columns = (
            "Date",
            "Time",
            "Happy Count",
            "Neutral Count",
            "Confidence Level"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180, anchor="center")

        # Scrollbar
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Load report automatically
        self.load_report()

    # -----------------------------------
    # START INTERVIEW
    # -----------------------------------
    def start_interview(self):
        self.status_label.config(
            text="Status: Running Interview..."
        )
        self.root.update()

        try:
            subprocess.run(
                ["python", "main.py"],
                check=True
            )

            self.status_label.config(
                text="Status: Interview Completed"
            )

            self.load_report()

        except subprocess.CalledProcessError:
            self.status_label.config(
                text="Status: Error Running Interview"
            )
            messagebox.showerror(
                "Error",
                "Could not run main.py"
            )

    # -----------------------------------
    # LOAD REPORT
    # -----------------------------------
    def load_report(self):
        report_path = "reports/interview_report.csv"

        # Clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        if not os.path.exists(report_path):
            self.status_label.config(
                text="Status: No report found"
            )
            return

        try:
            df = pd.read_csv(report_path)

            # Insert data into table
            for _, row in df.iterrows():
                self.tree.insert(
                    "",
                    "end",
                    values=list(row)
                )

            # Show latest summary
            if not df.empty:
                last = df.iloc[-1]

                self.confidence_label.config(
                    text=f"Confidence Level: {last['Confidence Level']}"
                )

                self.happy_label.config(
                    text=f"Happy Count: {last['Happy Count']}"
                )

                self.neutral_label.config(
                    text=f"Neutral Count: {last['Neutral Count']}"
                )

            self.status_label.config(
                text="Status: Report Loaded"
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Could not load report:\n{e}"
            )

    # -----------------------------------
    # OPEN REPORTS FOLDER
    # -----------------------------------
    def open_reports_folder(self):
        folder = os.path.abspath("reports")

        if not os.path.exists(folder):
            os.makedirs(folder)

        os.startfile(folder)

    # -----------------------------------
    # CLEAR REPORT
    # -----------------------------------
    def clear_report(self):
        report_path = "reports/interview_report.csv"

        if not os.path.exists(report_path):
            messagebox.showinfo(
                "Info",
                "No report file found."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete the report?"
        )

        if confirm:
            os.remove(report_path)

            # Clear table
            for row in self.tree.get_children():
                self.tree.delete(row)

            # Reset labels
            self.confidence_label.config(
                text="Confidence Level: -"
            )
            self.happy_label.config(
                text="Happy Count: -"
            )
            self.neutral_label.config(
                text="Neutral Count: -"
            )

            self.status_label.config(
                text="Status: Report Cleared"
            )

            messagebox.showinfo(
                "Success",
                "Report deleted successfully."
            )


# -----------------------------------
# RUN DASHBOARD
# -----------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = AIInterviewDashboard(root)
    root.mainloop()
