
"""
Accounts Department Employee Payroll Management System

Module: employee_list.py
Purpose: Display, search, and manage the employee directory.
"""

import tkinter as tk
from tkinter import ttk, messagebox


class EmployeeListPage(tk.Frame):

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
        self.employees = []

        self.search_var = tk.StringVar()

        self.search_var.trace_add(
            "write",
            self.filter_employees
        )

        self.create_page()
        self.load_employees()

    def money(self, amount):

        return f"৳{amount:,.2f}"

    def create_page(self):

        # Page heading.
        heading = tk.Frame(self, bg=self.BG)
        heading.pack(fill="x", pady=(0, 20))

        tk.Label(
            heading,
            text="Employee Management",
            font=("Segoe UI", 22, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            heading,
            text="View, search, and manage registered employee records.",
            font=("Segoe UI", 10),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", pady=(5, 0))

        # Summary and search section.
        toolbar = tk.Frame(
            self,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )

        toolbar.pack(fill="x", pady=(0, 15))

        left = tk.Frame(toolbar, bg=self.CARD)
        left.pack(side="left", padx=18, pady=15)

        tk.Label(
            left,
            text="EMPLOYEE DIRECTORY",
            font=("Segoe UI", 9, "bold"),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(anchor="w")

        self.count_label = tk.Label(
            left,
            text="0 employees",
            font=("Segoe UI", 15, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        )

        self.count_label.pack(anchor="w", pady=(5, 0))

        right = tk.Frame(toolbar, bg=self.CARD)
        right.pack(side="right", padx=18, pady=15)

        self.search_entry = tk.Entry(
            right,
            textvariable=self.search_var,
            font=("Segoe UI", 10),
            bg="#F6F8FC",
            fg=self.TEXT,
            relief="flat",
            bd=0,
            width=30,
            highlightthickness=1,
            highlightbackground=self.BORDER,
            highlightcolor=self.BLUE
        )

        self.search_entry.pack(
            side="left",
            ipady=10,
            padx=(0, 10)
        )

        self.search_entry.insert(0, "")

        tk.Button(
            right,
            text="Refresh",
            font=("Segoe UI", 9, "bold"),
            bg=self.BLUE,
            fg="#FFFFFF",
            activebackground="#2447BB",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            padx=18,
            pady=10,
            cursor="hand2",
            command=self.load_employees
        ).pack(side="left")

        # Employee table card.
        table_card = tk.Frame(
            self,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )

        table_card.pack(
            fill="both",
            expand=True
        )

        table_heading = tk.Frame(
            table_card,
            bg=self.CARD
        )

        table_heading.pack(
            fill="x",
            padx=18,
            pady=(15, 10)
        )

        tk.Label(
            table_heading,
            text="Registered Employees",
            font=("Segoe UI", 12, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack(side="left")

        self.result_label = tk.Label(
            table_heading,
            text="",
            font=("Segoe UI", 9),
            bg=self.CARD,
            fg=self.MUTED
        )

        self.result_label.pack(side="right")

        # Table container.
        table_container = tk.Frame(
            table_card,
            bg=self.CARD
        )

        table_container.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        columns = (
            "employee_id",
            "name",
            "designation",
            "basic",
            "gross",
            "deductions",
            "net"
        )

        self.table = ttk.Treeview(
            table_container,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        headings = {
            "employee_id": "EMPLOYEE ID",
            "name": "EMPLOYEE NAME",
            "designation": "DESIGNATION",
            "basic": "BASIC SALARY",
            "gross": "GROSS SALARY",
            "deductions": "DEDUCTIONS",
            "net": "NET SALARY"
        }

        widths = {
            "employee_id": 105,
            "name": 155,
            "designation": 130,
            "basic": 120,
            "gross": 120,
            "deductions": 115,
            "net": 120
        }

        for column in columns:

            self.table.heading(
                column,
                text=headings[column]
            )

            self.table.column(
                column,
                width=widths[column],
                minwidth=85,
                anchor="w"
            )

        scrollbar = ttk.Scrollbar(
            table_container,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.table.tag_configure(
            "even",
            background="#FFFFFF"
        )

        self.table.tag_configure(
            "odd",
            background="#F7F9FD"
        )

        # Empty-state message.
        self.empty_label = tk.Label(
            table_container,
            text="",
            font=("Segoe UI", 11),
            bg=self.CARD,
            fg=self.MUTED
        )

        # Selection information.
        footer = tk.Frame(
            self,
            bg=self.BG
        )

        footer.pack(fill="x", pady=(12, 0))

        self.status_label = tk.Label(
            footer,
            text="Select an employee to view their record.",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        )

        self.status_label.pack(side="left")

        self.table.bind(
            "<<TreeviewSelect>>",
            self.on_employee_select
        )

    def load_employees(self):

        try:

            self.employees = self.workflow.view_employees()

            self.display_employees(self.employees)

            self.status_label.configure(
                text="Employee records loaded successfully."
            )

        except Exception as error:

            messagebox.showerror(
                "Employee Directory Error",
                f"Could not load employee records.\n\n{error}"
            )

    def display_employees(self, employees):

        # Clear old table rows.
        for item in self.table.get_children():
            self.table.delete(item)

        self.empty_label.place_forget()

        self.count_label.configure(
            text=f"{len(self.employees)} employees"
        )

        self.result_label.configure(
            text=f"Showing {len(employees)} record(s)"
        )

        if not employees:

            if self.employees:

                message = "No employees match your search."

            else:

                message = "No employees registered yet."

            self.empty_label.configure(text=message)

            self.empty_label.place(
                relx=0.5,
                rely=0.5,
                anchor="center"
            )

            return

        for index, employee in enumerate(employees):

            tag = "even" if index % 2 == 0 else "odd"

            self.table.insert(
                "",
                "end",
                values=(
                    employee.employee_id,
                    employee.name,
                    employee.designation,
                    self.money(employee.basic_salary),
                    self.money(employee.gross_salary),
                    self.money(employee.deductions),
                    self.money(employee.net_salary)
                ),
                tags=(tag,)
            )

    def filter_employees(self, *_):

        keyword = self.search_var.get().strip().casefold()

        if not keyword:

            filtered = self.employees

        else:

            filtered = [

                employee
                for employee in self.employees

                if keyword in employee.employee_id.casefold()
                or keyword in employee.name.casefold()
                or keyword in employee.designation.casefold()
            ]

        self.display_employees(filtered)

    def on_employee_select(self, _event=None):

        selected = self.table.selection()

        if not selected:
            return

        values = self.table.item(
            selected[0],
            "values"
        )

        employee_id = values[0]
        employee_name = values[1]

        self.status_label.configure(
            text=f"Selected: {employee_name}  |  ID: {employee_id}"
        )
