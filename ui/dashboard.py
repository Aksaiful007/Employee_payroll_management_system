
"""
Accounts Department Employee Payroll Management System

Module: dashboard.py
Purpose: Display the main payroll dashboard.
"""

import tkinter as tk
from tkinter import ttk


class DashboardPage(tk.Frame):

    BG = "#F4F6FA"
    CARD = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#788397"
    BLUE = "#3157D5"
    GREEN = "#15966B"
    ORANGE = "#D58A24"

    def __init__(self, parent, manager, on_navigate, workflow=None):

        super().__init__(parent, bg=self.BG)

        self.manager = manager
        self.workflow = workflow
        self.on_navigate = on_navigate
        self.create_dashboard()

    def money(self, amount):

        return f"৳{amount:,.2f}"

    def create_dashboard(self):

        # Page heading
        heading = tk.Frame(self, bg=self.BG)
        heading.pack(fill="x", pady=(0, 22))

        tk.Label(
            heading,
            text="Dashboard",
            font=("Segoe UI", 23, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            heading,
            text="Overview of your company's employee payroll.",
            font=("Segoe UI", 10),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", pady=(5, 0))

        # Get actual payroll data.
        if self.workflow:
            summary = self.workflow.get_payroll_summary()
        else:
            summary = self.manager.get_payroll_summary()

        self.create_stat_cards(summary)

        self.create_content_sections()

    def create_stat_cards(self, summary):

        container = tk.Frame(self, bg=self.BG)
        container.pack(fill="x", pady=(0, 22))

        cards = [

            (
                "TOTAL EMPLOYEES",
                str(summary["employee_count"]),
                "Registered employees",
                self.BLUE
            ),

            (
                "GROSS PAYROLL",
                self.money(summary["total_gross"]),
                "Total gross salary",
                self.GREEN
            ),

            (
                "TOTAL DEDUCTIONS",
                self.money(summary["total_deductions"]),
                "Combined deductions",
                self.ORANGE
            ),

            (
                "NET PAYROLL",
                self.money(summary["total_net"]),
                "Total payable salary",
                "#8056C7"
            )
        ]

        for index, (title, value, description, accent) in enumerate(cards):

            card = tk.Frame(
                container,
                bg=self.CARD,
                highlightbackground="#E5E9F1",
                highlightthickness=1
            )

            card.grid(
                row=0,
                column=index,
                sticky="nsew",
                padx=(0 if index == 0 else 7, 7 if index < 3 else 0)
            )

            container.grid_columnconfigure(
                index,
                weight=1
            )

            tk.Frame(
                card,
                bg=accent,
                height=4
            ).pack(fill="x")

            body = tk.Frame(card, bg=self.CARD)
            body.pack(fill="both", expand=True, padx=15, pady=17)

            tk.Label(
                body,
                text=title,
                font=("Segoe UI", 8, "bold"),
                bg=self.CARD,
                fg=self.MUTED
            ).pack(anchor="w")

            tk.Label(
                body,
                text=value,
                font=("Segoe UI", 16, "bold"),
                bg=self.CARD,
                fg=self.TEXT
            ).pack(anchor="w", pady=(12, 5))

            tk.Label(
                body,
                text=description,
                font=("Segoe UI", 8),
                bg=self.CARD,
                fg=self.MUTED
            ).pack(anchor="w")

    def create_content_sections(self):

        content = tk.Frame(self, bg=self.BG)
        content.pack(fill="both", expand=True)

        content.grid_columnconfigure(0, weight=3)
        content.grid_columnconfigure(1, weight=2)

        self.create_employee_section(content)

        self.create_quick_actions(content)

    def create_employee_section(self, parent):

        section = tk.Frame(
            parent,
            bg=self.CARD,
            highlightbackground="#E5E9F1",
            highlightthickness=1
        )

        section.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10)
        )

        heading = tk.Frame(section, bg=self.CARD)
        heading.pack(fill="x", padx=18, pady=16)

        tk.Label(
            heading,
            text="Recent Employees",
            font=("Segoe UI", 13, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack(side="left")

        if self.workflow:
            employees = self.workflow.view_employees()
        else:
            employees = self.manager.get_all_employees()

        if not employees:

            tk.Label(
                section,
                text="No employees have been registered yet.",
                font=("Segoe UI", 10),
                bg=self.CARD,
                fg=self.MUTED
            ).pack(pady=35)

            return

        table = ttk.Treeview(
            section,
            columns=("id", "name", "designation"),
            show="headings",
            height=8
        )

        table.heading("id", text="EMPLOYEE ID")
        table.heading("name", text="NAME")
        table.heading("designation", text="DESIGNATION")

        table.column("id", width=105, anchor="w")
        table.column("name", width=150, anchor="w")
        table.column("designation", width=130, anchor="w")

        table.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        for employee in reversed(employees[-8:]):

            table.insert(
                "",
                "end",
                values=(
                    employee.employee_id,
                    employee.name,
                    employee.designation
                )
            )

    def create_quick_actions(self, parent):

        section = tk.Frame(
            parent,
            bg=self.CARD,
            highlightbackground="#E5E9F1",
            highlightthickness=1
        )

        section.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        tk.Label(
            section,
            text="Quick Actions",
            font=("Segoe UI", 13, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack(anchor="w", padx=18, pady=16)

        actions = [

            (
                "＋  Register New Employee",
                "Add Employee",
                self.BLUE
            ),

            (
                "▤  View Employee Directory",
                "Employees",
                self.GREEN
            ),

            (
                "▣  View Payroll Summary",
                "Payroll",
                "#8056C7"
            ),

            (
                "</>  Manage Payroll Rules",
                "Payroll Rules",
                self.ORANGE
            )
        ]

        for text, page, color in actions:

            button = tk.Button(
                section,
                text=text,
                font=("Segoe UI", 10, "bold"),
                bg="#F6F8FC",
                fg=color,
                activebackground="#E9EDF7",
                activeforeground=color,
                relief="flat",
                bd=0,
                anchor="w",
                padx=15,
                pady=14,
                cursor="hand2",
                command=lambda target=page: self.on_navigate(target)
            )

            button.pack(
                fill="x",
                padx=15,
                pady=5
            )
