
"""
Accounts Department Employee Payroll Management System

Module: salary_slip.py
Purpose: Search employees and display individual salary statements.
"""

import tkinter as tk
from tkinter import messagebox


class SalarySlipPage(tk.Frame):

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
        self.current_details = None
        self.employee_id_var = tk.StringVar()

        self.create_page()

    def money(self, amount):
        return f"৳{amount:,.2f}"

    def create_page(self):

        # Fixed page heading
        heading = tk.Frame(self, bg=self.BG)
        heading.pack(fill="x", pady=(0, 20))

        tk.Label(
            heading,
            text="Employee Salary Slip",
            font=("Segoe UI", 22, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            heading,
            text="Search an employee to view their detailed salary statement.",
            font=("Segoe UI", 10),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", pady=(5, 0))

        # Fixed search section
        search_card = tk.Frame(
            self,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        search_card.pack(fill="x", pady=(0, 18))

        search_content = tk.Frame(search_card, bg=self.CARD)
        search_content.pack(fill="x", padx=20, pady=18)

        tk.Label(
            search_content,
            text="EMPLOYEE ID",
            font=("Segoe UI", 9, "bold"),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(anchor="w")

        search_row = tk.Frame(search_content, bg=self.CARD)
        search_row.pack(fill="x", pady=(8, 0))

        self.search_entry = tk.Entry(
            search_row,
            textvariable=self.employee_id_var,
            font=("Segoe UI", 11),
            bg="#F6F8FC",
            fg=self.TEXT,
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground=self.BORDER,
            highlightcolor=self.BLUE
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=11,
            padx=(0, 10)
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_employee()
        )

        tk.Button(
            search_row,
            text="Search Employee",
            font=("Segoe UI", 9, "bold"),
            bg=self.BLUE,
            fg="#FFFFFF",
            activebackground="#2447BB",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            padx=20,
            pady=11,
            cursor="hand2",
            command=self.search_employee
        ).pack(side="left")

        tk.Button(
            search_row,
            text="Clear",
            font=("Segoe UI", 9, "bold"),
            bg="#EDF1F7",
            fg=self.TEXT,
            activebackground="#DCE3EF",
            activeforeground=self.TEXT,
            relief="flat",
            bd=0,
            padx=20,
            pady=11,
            cursor="hand2",
            command=self.clear_slip
        ).pack(side="left", padx=(8, 0))

        # Scrollable salary slip area
        viewport = tk.Frame(self, bg=self.BG)
        viewport.pack(fill="both", expand=True)

        self.slip_canvas = tk.Canvas(
            viewport,
            bg=self.BG,
            highlightthickness=0,
            bd=0
        )
        self.slip_canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(
            viewport,
            orient="vertical",
            command=self.slip_canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.slip_canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.slip_container = tk.Frame(
            self.slip_canvas,
            bg=self.BG
        )

        self.canvas_window = self.slip_canvas.create_window(
            (0, 0),
            window=self.slip_container,
            anchor="nw"
        )

        self.slip_container.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.slip_canvas.bind(
            "<Configure>",
            self.update_canvas_width
        )

        # Mouse-wheel scrolling
        self.slip_canvas.bind(
            "<Enter>",
            self.bind_mousewheel
        )
        self.slip_canvas.bind(
            "<Leave>",
            self.unbind_mousewheel
        )

        self.show_empty_state()

    def update_scroll_region(self, event=None):
        self.slip_canvas.configure(
            scrollregion=self.slip_canvas.bbox("all")
        )

    def update_canvas_width(self, event):
        self.slip_canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    def bind_mousewheel(self, event=None):
        self.slip_canvas.bind_all(
            "<MouseWheel>",
            self.on_mousewheel
        )
        self.slip_canvas.bind_all(
            "<Button-4>",
            self.on_mousewheel_linux
        )
        self.slip_canvas.bind_all(
            "<Button-5>",
            self.on_mousewheel_linux
        )

    def unbind_mousewheel(self, event=None):
        self.slip_canvas.unbind_all("<MouseWheel>")
        self.slip_canvas.unbind_all("<Button-4>")
        self.slip_canvas.unbind_all("<Button-5>")

    def on_mousewheel(self, event):
        self.slip_canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    def on_mousewheel_linux(self, event):
        if event.num == 4:
            self.slip_canvas.yview_scroll(-3, "units")
        elif event.num == 5:
            self.slip_canvas.yview_scroll(3, "units")

    def clear_slip_content(self):
        for widget in self.slip_container.winfo_children():
            widget.destroy()

        self.slip_canvas.yview_moveto(0)

    def show_empty_state(self):

        self.clear_slip_content()

        card = tk.Frame(
            self.slip_container,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        card.pack(fill="x", expand=True)

        tk.Label(
            card,
            text="▤",
            font=("Segoe UI", 38),
            bg=self.CARD,
            fg="#AAB6CA"
        ).pack(pady=(65, 10))

        tk.Label(
            card,
            text="No Salary Slip Selected",
            font=("Segoe UI", 16, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack()

        tk.Label(
            card,
            text="Enter an employee ID above to generate a salary statement.",
            font=("Segoe UI", 10),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(pady=(8, 65))

    def search_employee(self):

        employee_id = self.employee_id_var.get().strip()

        if not employee_id:
            messagebox.showwarning(
                "Employee ID Required",
                "Please enter an employee ID."
            )
            self.search_entry.focus_set()
            return

        try:
            details = self.workflow.search_employee(employee_id)

            if details is None:
                self.current_details = None
                self.show_empty_state()

                messagebox.showinfo(
                    "Employee Not Found",
                    f"No employee was found with ID: {employee_id}"
                )
                return

            self.current_details = details
            self.display_salary_slip(details)

        except Exception as error:
            messagebox.showerror(
                "Salary Slip Error",
                f"Could not retrieve salary details.\n\n{error}"
            )

    def display_salary_slip(self, details):

        self.clear_slip_content()

        employee = details["employee"]

        card = tk.Frame(
            self.slip_container,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        card.pack(fill="x", expand=True)

        # Statement heading
        header = tk.Frame(card, bg=self.CARD)
        header.pack(fill="x", padx=25, pady=(22, 16))

        tk.Label(
            header,
            text="ACCOUNTS DEPARTMENT",
            font=("Segoe UI", 10, "bold"),
            bg=self.CARD,
            fg=self.BLUE
        ).pack(anchor="w")

        tk.Label(
            header,
            text="SALARY STATEMENT",
            font=("Segoe UI", 19, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack(anchor="w", pady=(5, 0))

        tk.Label(
            header,
            text="Employee payroll details",
            font=("Segoe UI", 9),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(anchor="w", pady=(3, 0))

        tk.Frame(
            card,
            bg=self.BORDER,
            height=1
        ).pack(fill="x", padx=25)

        # Employee information
        info = tk.Frame(card, bg="#F6F8FC")
        info.pack(fill="x", padx=25, pady=16)

        self.create_info_item(
            info, "EMPLOYEE ID",
            employee.employee_id, 0, 0
        )

        self.create_info_item(
            info, "EMPLOYEE NAME",
            employee.name, 0, 1
        )

        self.create_info_item(
            info, "DESIGNATION",
            employee.designation, 1, 0
        )

        info.grid_columnconfigure(0, weight=1)
        info.grid_columnconfigure(1, weight=1)

        # Salary breakdown
        tk.Label(
            card,
            text="SALARY BREAKDOWN",
            font=("Segoe UI", 10, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack(anchor="w", padx=25, pady=(5, 10))

        breakdown = tk.Frame(card, bg=self.CARD)
        breakdown.pack(fill="x", padx=25)

        salary_items = [
            ("Basic Salary", employee.basic_salary),
            ("House Allowance", employee.house_allowance),
            ("Medical Allowance", employee.medical_allowance),
            ("Transport Allowance", employee.transport_allowance),
            ("Bonus", employee.bonus),
            ("Gross Salary", details["gross_salary"]),
            ("Total Deductions", details["deductions"])
        ]

        for label, amount in salary_items:

            is_gross = label == "Gross Salary"
            is_deduction = label == "Total Deductions"

            self.create_salary_row(
                breakdown,
                label,
                amount,
                bold=is_gross or is_deduction,
                color=(
                    self.BLUE if is_gross
                    else self.ORANGE if is_deduction
                    else None
                )
            )

        # Net salary section
        net_section = tk.Frame(
            card,
            bg="#EAF7F1"
        )
        net_section.pack(
            fill="x",
            padx=25,
            pady=(18, 20)
        )

        net_left = tk.Frame(
            net_section,
            bg="#EAF7F1"
        )
        net_left.pack(
            side="left",
            padx=18,
            pady=15
        )

        tk.Label(
            net_left,
            text="NET SALARY PAYABLE",
            font=("Segoe UI", 9, "bold"),
            bg="#EAF7F1",
            fg="#397A60"
        ).pack(anchor="w")

        tk.Label(
            net_section,
            text=self.money(details["net_salary"]),
            font=("Segoe UI", 20, "bold"),
            bg="#EAF7F1",
            fg=self.GREEN
        ).pack(
            side="right",
            padx=18,
            pady=12
        )

        # Footer
        tk.Label(
            card,
            text="This statement is generated from the payroll management system.",
            font=("Segoe UI", 8),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(pady=(0, 18))

        self.slip_container.update_idletasks()
        self.update_scroll_region()
        self.slip_canvas.yview_moveto(0)

    def create_info_item(self, parent, label, value, row, column):

        container = tk.Frame(
            parent,
            bg="#F6F8FC"
        )
        container.grid(
            row=row,
            column=column,
            sticky="ew",
            padx=15,
            pady=12
        )

        tk.Label(
            container,
            text=label,
            font=("Segoe UI", 8, "bold"),
            bg="#F6F8FC",
            fg=self.MUTED
        ).pack(anchor="w")

        tk.Label(
            container,
            text=value,
            font=("Segoe UI", 10, "bold"),
            bg="#F6F8FC",
            fg=self.TEXT
        ).pack(anchor="w", pady=(4, 0))

    def create_salary_row(
        self,
        parent,
        label,
        amount,
        bold=False,
        color=None
    ):

        row = tk.Frame(parent, bg=self.CARD)
        row.pack(fill="x", pady=5)

        font = (
            ("Segoe UI", 10, "bold")
            if bold else ("Segoe UI", 9)
        )

        text_color = color if color else self.TEXT

        tk.Label(
            row,
            text=label,
            font=font,
            bg=self.CARD,
            fg=text_color
        ).pack(side="left")

        tk.Label(
            row,
            text=self.money(amount),
            font=font,
            bg=self.CARD,
            fg=text_color
        ).pack(side="right")

        tk.Frame(
            parent,
            bg="#EEF1F6",
            height=1
        ).pack(fill="x", pady=(3, 0))

    def clear_slip(self):

        self.employee_id_var.set("")
        self.current_details = None

        self.show_empty_state()
        self.search_entry.focus_set()
