
"""
Accounts Department Employee Payroll Management System

Module: employee_form.py
Purpose: Employee registration interface with a
         scrollable form and fixed action buttons.
"""

import tkinter as tk
from tkinter import messagebox

from payroll.employee import Employee


class EmployeeFormPage(tk.Frame):

    BG = "#F4F6FA"
    WHITE = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#788397"
    BLUE = "#5277ED"
    BORDER = "#E5E9F1"

    def __init__(self, parent, workflow):

        super().__init__(parent, bg=self.BG)

        self.workflow = workflow
        self.manager = workflow.manager
        self.entries = {}

        self.root_window = self.winfo_toplevel()
        self.mousewheel_bindings = []

        self.create_page()

    # --------------------------------------------------
    # PAGE CREATION
    # --------------------------------------------------

    def create_page(self):

        # Page heading.
        heading = tk.Frame(
            self,
            bg=self.BG
        )

        heading.pack(
            fill="x",
            pady=(0, 15)
        )

        tk.Label(
            heading,
            text="Register New Employee",
            font=("Segoe UI", 19, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            heading,
            text="Enter employee information and salary details below.",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).pack(
            anchor="w",
            pady=(5, 0)
        )

        # Main form card.
        self.card = tk.Frame(
            self,
            bg=self.WHITE,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )

        self.card.pack(
            fill="both",
            expand=True
        )

        # Scrollable form area.
        self.create_scrollable_form()

        # Fixed bottom action bar.
        self.create_action_bar()

    # --------------------------------------------------
    # SCROLLABLE FORM
    # --------------------------------------------------

    def create_scrollable_form(self):

        body = tk.Frame(
            self.card,
            bg=self.WHITE
        )

        body.pack(
            fill="both",
            expand=True
        )

        self.canvas = tk.Canvas(
            body,
            bg=self.WHITE,
            highlightthickness=0
        )

        self.scrollbar = tk.Scrollbar(
            body,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Form content inside canvas.
        self.form_content = tk.Frame(
            self.canvas,
            bg=self.WHITE
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.form_content,
            anchor="nw"
        )

        self.form_content.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.resize_form_content
        )

        # Enable normal mouse-wheel scrolling.
        self.enable_mousewheel()

        # Employee information.
        self.create_section_title(
            self.form_content,
            "Employee Information"
        )

        employee_fields = [
            ("employee_id", "Employee ID", ""),
            ("name", "Full Name", ""),
            ("designation", "Designation", "")
        ]

        self.create_fields(
            self.form_content,
            employee_fields
        )

        # Salary information.
        self.create_section_title(
            self.form_content,
            "Salary Information"
        )

        salary_fields = [
            ("basic_salary", "Basic Salary", "0.00"),
            ("house_allowance", "House Allowance", "0.00"),
            ("medical_allowance", "Medical Allowance", "0.00"),
            ("transport_allowance", "Transport Allowance", "0.00"),
            ("bonus", "Bonus", "0.00"),
            ("deductions", "Deductions", "0.00")
        ]

        self.create_fields(
            self.form_content,
            salary_fields
        )

    # --------------------------------------------------
    # MOUSE-WHEEL SCROLLING
    # --------------------------------------------------

    def enable_mousewheel(self):

        # Bind at the application window level.
        # This allows wheel events from child widgets
        # to reach this page's handler.

        sequences = [
            "<MouseWheel>",
            "<Button-4>",
            "<Button-5>"
        ]

        for sequence in sequences:

            binding_id = self.root_window.bind(
                sequence,
                self.on_mousewheel,
                add="+"
            )

            self.mousewheel_bindings.append(
                (sequence, binding_id)
            )

        # Remove bindings when this page is destroyed.
        self.bind(
            "<Destroy>",
            self.cleanup_mousewheel
        )

    def on_mousewheel(self, event):

        # Find the widget currently underneath the pointer.
        widget = self.winfo_containing(
            event.x_root,
            event.y_root
        )

        # Check whether the pointer is inside this form's
        # scrollable canvas or one of its child widgets.
        while widget is not None:

            if widget == self.canvas:

                # Linux scrolling.
                if event.num == 4:

                    self.canvas.yview_scroll(
                        -1,
                        "units"
                    )

                elif event.num == 5:

                    self.canvas.yview_scroll(
                        1,
                        "units"
                    )

                # Windows scrolling.
                else:

                    units = int(-event.delta / 120)

                    # Support devices with smaller wheel deltas.
                    if units == 0:

                        units = (
                            -1 if event.delta > 0 else 1
                        )

                    self.canvas.yview_scroll(
                        units,
                        "units"
                    )

                return "break"

            widget = getattr(
                widget,
                "master",
                None
            )

        return None

    def cleanup_mousewheel(self, event):

        # Ignore destruction events from other widgets.
        if event.widget != self:
            return

        for sequence, binding_id in self.mousewheel_bindings:

            if binding_id:

                try:
                    self.root_window.unbind(
                        sequence,
                        binding_id
                    )

                except tk.TclError:
                    pass

        self.mousewheel_bindings.clear()

    # --------------------------------------------------
    # CANVAS CONFIGURATION
    # --------------------------------------------------

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def resize_form_content(self, event):

        self.canvas.itemconfigure(
            self.canvas_window,
            width=event.width
        )

    # --------------------------------------------------
    # FORM SECTIONS
    # --------------------------------------------------

    def create_section_title(self, parent, title):

        section = tk.Frame(
            parent,
            bg=self.WHITE
        )

        section.pack(
            fill="x",
            padx=28,
            pady=(20, 5)
        )

        tk.Label(
            section,
            text=title,
            font=("Segoe UI", 11, "bold"),
            bg=self.WHITE,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Frame(
            section,
            bg=self.BORDER,
            height=1
        ).pack(
            fill="x",
            pady=(10, 0)
        )

    # --------------------------------------------------
    # FORM FIELDS
    # --------------------------------------------------

    def create_fields(self, parent, fields):

        field_container = tk.Frame(
            parent,
            bg=self.WHITE
        )

        field_container.pack(
            fill="x",
            padx=28,
            pady=(10, 0)
        )

        for index, (key, label, default) in enumerate(fields):

            row = index // 2
            column = index % 2

            field = tk.Frame(
                field_container,
                bg=self.WHITE
            )

            field.grid(
                row=row,
                column=column,
                sticky="ew",
                padx=(0, 25) if column == 0 else (0, 0),
                pady=9
            )

            tk.Label(
                field,
                text=label,
                font=("Segoe UI", 9, "bold"),
                bg=self.WHITE,
                fg=self.TEXT
            ).pack(
                anchor="w",
                pady=(0, 6)
            )

            entry = tk.Entry(
                field,
                font=("Segoe UI", 10),
                bg="#FAFBFD",
                fg=self.TEXT,
                relief="solid",
                bd=1,
                highlightthickness=1,
                highlightbackground=self.BORDER,
                highlightcolor=self.BLUE
            )

            entry.pack(
                fill="x",
                ipady=9
            )

            if default:
                entry.insert(0, default)

            self.entries[key] = entry

        field_container.columnconfigure(
            0,
            weight=1
        )

        field_container.columnconfigure(
            1,
            weight=1
        )

    # --------------------------------------------------
    # FIXED ACTION BAR
    # --------------------------------------------------

    def create_action_bar(self):

        footer = tk.Frame(
            self.card,
            bg="#FAFBFD",
            highlightbackground=self.BORDER,
            highlightthickness=1
        )

        footer.pack(
            side="bottom",
            fill="x"
        )

        self.status_label = tk.Label(
            footer,
            text="Ready to register a new employee.",
            font=("Segoe UI", 8),
            bg="#FAFBFD",
            fg=self.MUTED
        )

        self.status_label.pack(
            side="left",
            padx=20
        )

        buttons = tk.Frame(
            footer,
            bg="#FAFBFD"
        )

        buttons.pack(
            side="right",
            padx=18,
            pady=12
        )

        # Reset button.
        tk.Button(
            buttons,
            text="Reset Form",
            font=("Segoe UI", 9, "bold"),
            bg="#EDF1F7",
            fg=self.TEXT,
            activebackground="#DCE3EF",
            relief="flat",
            padx=18,
            pady=10,
            cursor="hand2",
            command=self.reset_form
        ).pack(
            side="left",
            padx=(0, 10)
        )

        # Registration button.
        tk.Button(
            buttons,
            text="Register Employee",
            font=("Segoe UI", 9, "bold"),
            bg=self.BLUE,
            fg=self.WHITE,
            activebackground="#3E60D0",
            activeforeground=self.WHITE,
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.register_employee
        ).pack(side="left")

    # --------------------------------------------------
    # FORM DATA
    # --------------------------------------------------

    def get_form_data(self):

        return {
            key: entry.get().strip()
            for key, entry in self.entries.items()
        }

    # --------------------------------------------------
    # EMPLOYEE REGISTRATION
    # --------------------------------------------------

    def register_employee(self):

        data = self.get_form_data()

        # Required text fields.
        required_fields = {
            "employee_id": "Employee ID",
            "name": "Full Name",
            "designation": "Designation"
        }

        for key, label in required_fields.items():

            if not data[key]:

                messagebox.showwarning(
                    "Missing Information",
                    f"{label} is required.",
                    parent=self
                )

                self.entries[key].focus_set()
                return

        try:

            # Create employee object.
            employee = Employee(
                employee_id=data["employee_id"],
                name=data["name"],
                designation=data["designation"],
                basic_salary=data["basic_salary"],
                house_allowance=data["house_allowance"],
                medical_allowance=data["medical_allowance"],
                transport_allowance=data["transport_allowance"],
                bonus=data["bonus"],
                deductions=data["deductions"]
            )

            # Register using the existing backend.
            # Register through the FSM workflow.
            # The workflow handles validation, calculation and saving.
            self.workflow.add_employee(employee)

            self.status_label.configure(
                text="Employee registered successfully.",
                fg="#16834A"
            )

            messagebox.showinfo(
                "Registration Successful",
                f"Employee {employee.name} has been registered successfully.",
                parent=self
            )

            self.reset_form()

        except (ValueError, TypeError) as error:

            self.status_label.configure(
                text="Registration failed. Check the entered information.",
                fg="#D64545"
            )

            messagebox.showerror(
                "Registration Failed",
                str(error),
                parent=self
            )

        except Exception as error:

            self.status_label.configure(
                text="An unexpected error occurred.",
                fg="#D64545"
            )

            messagebox.showerror(
                "Unexpected Error",
                str(error),
                parent=self
            )

    # --------------------------------------------------
    # RESET FORM
    # --------------------------------------------------

    def reset_form(self):

        for key, entry in self.entries.items():

            entry.delete(0, tk.END)

            if key not in (
                "employee_id",
                "name",
                "designation"
            ):

                entry.insert(0, "0.00")

        self.status_label.configure(
            text="Ready to register a new employee.",
            fg=self.MUTED
        )

        self.entries["employee_id"].focus_set()
