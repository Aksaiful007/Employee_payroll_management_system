
"""
Accounts Department Employee Payroll Management System

Module: payroll_summary.py
Purpose: Display overall payroll statistics and employee-wise payroll.
"""

import tkinter as tk
from tkinter import ttk, messagebox


class PayrollSummaryPage(tk.Frame):

    BG = "#F4F6FA"
    CARD = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#788397"
    BLUE = "#3157D5"
    GREEN = "#15966B"
    ORANGE = "#D58A24"
    BORDER = "#E5E9F1"

    def __init__(self, parent, workflow):

        super().__init__(parent, bg=self.BG)

        self.workflow = workflow

        self.create_page()
        self.refresh_data()

    def money(self, amount):
        return f"৳{amount:,.2f}"

    def create_page(self):

        # Header
        header = tk.Frame(self, bg=self.BG)
        header.pack(fill="x", pady=(0, 20))

        heading_left = tk.Frame(header, bg=self.BG)
        heading_left.pack(side="left", fill="x", expand=True)

        tk.Label(
            heading_left,
            text="Payroll Summary",
            font=("Segoe UI", 22, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            heading_left,
            text="Overview of employee salaries and monthly payroll.",
            font=("Segoe UI", 10),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", pady=(5, 0))

        tk.Button(
            header,
            text="↻  Refresh",
            font=("Segoe UI", 9, "bold"),
            bg=self.BLUE,
            fg="white",
            activebackground="#2447BB",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=18,
            pady=10,
            cursor="hand2",
            command=self.refresh_data
        ).pack(side="right", padx=(10, 0))

        # Statistics cards
        self.cards_frame = tk.Frame(self, bg=self.BG)
        self.cards_frame.pack(fill="x", pady=(0, 20))

        self.cards_frame.grid_columnconfigure(
            (0, 1, 2, 3),
            weight=1,
            uniform="payroll_cards"
        )

        self.employee_count_value = self.create_stat_card(
            self.cards_frame, 0, "TOTAL EMPLOYEES", "0", self.BLUE
        )

        self.gross_value = self.create_stat_card(
            self.cards_frame, 1, "GROSS PAYROLL", "৳0.00", self.BLUE
        )

        self.deductions_value = self.create_stat_card(
            self.cards_frame, 2, "TOTAL DEDUCTIONS", "৳0.00", self.ORANGE
        )

        self.net_value = self.create_stat_card(
            self.cards_frame, 3, "NET PAYROLL", "৳0.00", self.GREEN
        )

        # Employee payroll table card
        table_card = tk.Frame(
            self,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        table_card.pack(fill="both", expand=True)

        table_header = tk.Frame(table_card, bg=self.CARD)
        table_header.pack(fill="x", padx=20, pady=(18, 12))

        tk.Label(
            table_header,
            text="EMPLOYEE PAYROLL BREAKDOWN",
            font=("Segoe UI", 10, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack(side="left")

        self.record_count_label = tk.Label(
            table_header,
            text="0 records",
            font=("Segoe UI", 9),
            bg=self.CARD,
            fg=self.MUTED
        )
        self.record_count_label.pack(side="right")

        table_frame = tk.Frame(table_card, bg=self.CARD)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 18)
        )

        columns = (
            "employee_id",
            "name",
            "designation",
            "gross",
            "deductions",
            "net"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        headings = {
            "employee_id": "Employee ID",
            "name": "Employee Name",
            "designation": "Designation",
            "gross": "Gross Salary",
            "deductions": "Deductions",
            "net": "Net Salary"
        }

        widths = {
            "employee_id": 110,
            "name": 180,
            "designation": 150,
            "gross": 130,
            "deductions": 130,
            "net": 130
        }

        for column in columns:
            self.tree.heading(
                column,
                text=headings[column]
            )
            self.tree.column(
                column,
                width=widths[column],
                minwidth=80,
                anchor="w" if column in (
                    "employee_id", "name", "designation"
                ) else "e"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Table styling
        style = ttk.Style()

        style.configure(
            "Payroll.Treeview",
            font=("Segoe UI", 9),
            rowheight=34,
            background="#FFFFFF",
            fieldbackground="#FFFFFF",
            foreground=self.TEXT
        )

        style.configure(
            "Payroll.Treeview.Heading",
            font=("Segoe UI", 9, "bold"),
            background="#F0F3F9",
            foreground=self.TEXT,
            relief="flat"
        )

        self.tree.configure(style="Payroll.Treeview")

        self.tree.tag_configure(
            "even",
            background="#FFFFFF"
        )
        self.tree.tag_configure(
            "odd",
            background="#F7F9FC"
        )

    def create_stat_card(self, parent, column, title, value, accent):

        card = tk.Frame(
            parent,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=(0 if column == 0 else 6, 6),
            pady=2
        )

        tk.Frame(
            card,
            bg=accent,
            height=4
        ).pack(fill="x")

        content = tk.Frame(card, bg=self.CARD)
        content.pack(fill="both", padx=14, pady=15)

        tk.Label(
            content,
            text=title,
            font=("Segoe UI", 8, "bold"),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(anchor="w")

        value_label = tk.Label(
            content,
            text=value,
            font=("Segoe UI", 15, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        )
        value_label.pack(anchor="w", pady=(9, 0))

        return value_label

    def refresh_data(self):

        try:
            # Both workflow operations return the FSM to MENU afterward.
            summary = self.workflow.get_payroll_summary()
            employees = self.workflow.view_employees()

            self.employee_count_value.config(
                text=str(summary["employee_count"])
            )

            self.gross_value.config(
                text=self.money(summary["total_gross"])
            )

            self.deductions_value.config(
                text=self.money(summary["total_deductions"])
            )

            self.net_value.config(
                text=self.money(summary["total_net"])
            )

            # Clear previous rows
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Insert employee rows
            for index, employee in enumerate(employees):

                tag = "even" if index % 2 == 0 else "odd"

                self.tree.insert(
                    "",
                    "end",
                    values=(
                        employee.employee_id,
                        employee.name,
                        employee.designation,
                        self.money(employee.gross_salary),
                        self.money(employee.deductions),
                        self.money(employee.net_salary)
                    ),
                    tags=(tag,)
                )

            self.record_count_label.config(
                text=f"{len(employees)} records"
            )

        except Exception as error:

            messagebox.showerror(
                "Payroll Summary Error",
                f"Could not load payroll summary.\n\n{error}"
            )
