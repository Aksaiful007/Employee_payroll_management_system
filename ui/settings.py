
"""
Accounts Department Employee Payroll Management System

Module: settings.py
Purpose: Application information and FSM diagnostics.
"""

import tkinter as tk
from tkinter import messagebox
import sys


class SettingsPage(tk.Frame):

    BG = "#F4F6FA"
    CARD = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#788397"
    BLUE = "#3157D5"
    GREEN = "#15966B"
    BORDER = "#E5E9F1"

    def __init__(self, parent, workflow):

        super().__init__(parent, bg=self.BG)

        self.workflow = workflow
        self.manager = workflow.manager

        self.create_page()
        self.refresh_diagnostics()

    def create_page(self):

        # Fixed heading and refresh button
        header = tk.Frame(self, bg=self.BG)
        header.pack(fill="x", pady=(0, 14))

        left = tk.Frame(header, bg=self.BG)
        left.pack(side="left", fill="x", expand=True)

        tk.Label(
            left,
            text="Settings & System Information",
            font=("Segoe UI", 21, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            left,
            text="Application information and workflow diagnostics.",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", pady=(4, 0))

        tk.Button(
            header,
            text="↻  Refresh Diagnostics",
            font=("Segoe UI", 9, "bold"),
            bg=self.BLUE,
            fg="white",
            activebackground="#2447BB",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=14,
            pady=10,
            cursor="hand2",
            command=self.refresh_diagnostics
        ).pack(side="right", padx=(8, 0))

        # Scrollable information area
        body = tk.Frame(self, bg=self.BG)
        body.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            body,
            bg=self.BG,
            highlightthickness=0
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(
            body,
            orient="vertical",
            command=self.canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.content = tk.Frame(self.canvas, bg=self.BG)

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.content,
            anchor="nw"
        )

        self.content.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_content
        )

        self.canvas.bind("<Enter>", self.bind_mousewheel)
        self.canvas.bind("<Leave>", self.unbind_mousewheel)

        # Application information
        app_card = self.create_card(
            self.content,
            "APPLICATION INFORMATION"
        )

        self.add_info(
            app_card,
            "Application",
            "Employee Payroll Management System"
        )

        self.add_info(
            app_card,
            "Department",
            "Accounts Department"
        )

        self.add_info(app_card, "Version", "1.0")

        self.add_info(
            app_card,
            "Python Version",
            sys.version.split()[0]
        )

        self.add_info(
            app_card,
            "Payroll Language",
            "Payroll Calculation Language (PCL)"
        )

        # Storage and rule engine
        rule_card = self.create_card(
            self.content,
            "PAYROLL RULE ENGINE & STORAGE"
        )

        self.add_info(
            rule_card,
            "Rules File",
            str(self.manager.rule_engine.rules_path)
        )

        self.add_info(
            rule_card,
            "Compiler Pipeline",
            "Lexer → Parser → Semantic Analyzer → Interpreter"
        )

        self.add_info(
            rule_card,
            "Compiled Program",
            "Loaded" if self.manager.rule_engine.program is not None
            else "Not loaded"
        )

        self.add_info(
            rule_card,
            "Employee Storage",
            str(self.manager.storage.file_path)
            if hasattr(self.manager.storage, "file_path")
            else "CSV storage"
        )

        tk.Button(
            rule_card,
            text="Reload Payroll Rules",
            font=("Segoe UI", 9, "bold"),
            bg="#EDF1F7",
            fg=self.TEXT,
            activebackground="#DCE3EF",
            relief="flat",
            bd=0,
            padx=15,
            pady=9,
            cursor="hand2",
            command=self.reload_rules
        ).pack(anchor="w", padx=16, pady=(8, 16))

        # FSM diagnostics
        fsm_card = self.create_card(
            self.content,
            "FINITE STATE MACHINE DIAGNOSTICS"
        )

        state_row = tk.Frame(fsm_card, bg=self.CARD)
        state_row.pack(fill="x", padx=16, pady=(0, 12))

        tk.Label(
            state_row,
            text="Current Workflow State",
            font=("Segoe UI", 9, "bold"),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(side="left")

        self.state_label = tk.Label(
            state_row,
            text="Loading...",
            font=("Segoe UI", 10, "bold"),
            bg=self.CARD,
            fg=self.GREEN
        )
        self.state_label.pack(side="right")

        tk.Label(
            fsm_card,
            text="TRANSITION HISTORY",
            font=("Segoe UI", 8, "bold"),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(anchor="w", padx=16, pady=(4, 8))

        history_frame = tk.Frame(fsm_card, bg=self.CARD)
        history_frame.pack(
            fill="both",
            expand=True,
            padx=16,
            pady=(0, 16)
        )

        self.history_text = tk.Text(
            history_frame,
            height=9,
            font=("Consolas", 9),
            bg="#F6F8FC",
            fg=self.TEXT,
            relief="flat",
            padx=10,
            pady=10,
            wrap="word",
            state="disabled"
        )
        self.history_text.pack(
            side="left",
            fill="both",
            expand=True
        )

        history_scroll = tk.Scrollbar(
            history_frame,
            orient="vertical",
            command=self.history_text.yview
        )
        history_scroll.pack(side="right", fill="y")

        self.history_text.configure(
            yscrollcommand=history_scroll.set
        )

        # Footer information
        footer = tk.Label(
            self.content,
            text="Payroll Management System  •  Accounts Department  •  Version 1.0",
            font=("Segoe UI", 8),
            bg=self.BG,
            fg=self.MUTED
        )
        footer.pack(anchor="center", pady=12)

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_content(self, event):

        self.canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    def bind_mousewheel(self, event=None):

        self.canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )

        self.canvas.bind_all(
            "<Button-4>",
            self.on_linux_mousewheel
        )

        self.canvas.bind_all(
            "<Button-5>",
            self.on_linux_mousewheel
        )

    def unbind_mousewheel(self, event=None):

        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")

    def on_mousewheel(self, event):

        units = int(-event.delta / 120)

        if units == 0:
            units = -1 if event.delta > 0 else 1

        self.canvas.yview_scroll(units, "units")

    def on_linux_mousewheel(self, event):

        if event.num == 4:
            self.canvas.yview_scroll(-3, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(3, "units")

    def create_card(self, parent, heading):

        card = tk.Frame(
            parent,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        card.pack(fill="x", pady=(0, 14))

        tk.Label(
            card,
            text=heading,
            font=("Segoe UI", 9, "bold"),
            bg=self.CARD,
            fg=self.BLUE
        ).pack(anchor="w", padx=16, pady=(15, 12))

        return card

    def add_info(self, parent, label, value):

        row = tk.Frame(parent, bg=self.CARD)
        row.pack(fill="x", padx=16, pady=5)

        tk.Label(
            row,
            text=label,
            font=("Segoe UI", 9),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(side="left", anchor="w")

        tk.Label(
            row,
            text=value,
            font=("Segoe UI", 9, "bold"),
            bg=self.CARD,
            fg=self.TEXT,
            wraplength=600,
            justify="right"
        ).pack(side="right", anchor="e")

    def refresh_diagnostics(self):

        try:

            state = self.workflow.get_current_state()

            self.state_label.config(
                text=str(state)
            )

            history = self.workflow.get_transition_history()

            self.history_text.config(state="normal")
            self.history_text.delete("1.0", "end")

            if history:

                for index, transition in enumerate(history, start=1):

                    self.history_text.insert(
                        "end",
                        f"{index}. {transition}\n"
                    )

            else:

                self.history_text.insert(
                    "end",
                    "No transition history is available."
                )

            self.history_text.config(state="disabled")

        except Exception as error:

            self.state_label.config(
                text="Unavailable",
                fg="#C0392B"
            )

            self.history_text.config(state="normal")
            self.history_text.delete("1.0", "end")
            self.history_text.insert("end", str(error))
            self.history_text.config(state="disabled")

    def reload_rules(self):

        try:

            self.manager.reload_payroll_rules()

            messagebox.showinfo(
                "Rules Reloaded",
                "Payroll rules were successfully reloaded.",
                parent=self
            )

        except Exception as error:

            messagebox.showerror(
                "Rule Reload Error",
                str(error),
                parent=self
            )
