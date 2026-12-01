"""
Accounts Department Employee Payroll Management System

Module: app.py
Purpose: Main Tkinter application and navigation controller.
"""

import tkinter as tk
from tkinter import ttk

from payroll.manager import PayrollManager
from automata.workflow import PayrollWorkflow

from ui.dashboard import DashboardPage
from ui.employee_form import EmployeeFormPage
from ui.employee_list import EmployeeListPage
from ui.salary_slip import SalarySlipPage
from ui.payroll_summary import PayrollSummaryPage
from ui.payroll_rules import PayrollRulesPage
from ui.settings import SettingsPage


class PayrollApp:

    BG = "#F4F6FA"
    SIDEBAR = "#17233B"
    SIDEBAR_ACTIVE = "#2B3D60"
    WHITE = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#9BA9BE"
    BLUE = "#5277ED"

    def __init__(self, root):

        self.root = root

        self.root.title("Payroll Management System")
        self.root.geometry("1250x780")
        self.root.minsize(1000, 650)
        self.root.configure(bg=self.BG)

        # Initialize backend.
        self.manager = PayrollManager()

        # Initialize FSM workflow.
        self.workflow = PayrollWorkflow(self.manager)

        self.current_page = None
        self.navigation_buttons = {}

        self.configure_styles()
        self.create_layout()

        self.show_page("Dashboard")

        # Handle application closing.
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    # --------------------------------------------------
    # STYLE CONFIGURATION
    # --------------------------------------------------

    def configure_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground=self.TEXT,
            fieldbackground="#FFFFFF",
            rowheight=34,
            font=("Segoe UI", 9)
        )

        style.configure(
            "Treeview.Heading",
            background="#EDF1F7",
            foreground=self.TEXT,
            font=("Segoe UI", 9, "bold"),
            padding=9
        )

        style.map(
            "Treeview",
            background=[("selected", "#DCE5FF")],
            foreground=[("selected", self.TEXT)]
        )

    # --------------------------------------------------
    # MAIN LAYOUT
    # --------------------------------------------------

    def create_layout(self):

        self.main_container = tk.Frame(
            self.root,
            bg=self.BG
        )

        self.main_container.pack(
            fill="both",
            expand=True
        )

        # Sidebar.
        self.sidebar = tk.Frame(
            self.main_container,
            bg=self.SIDEBAR,
            width=235
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        self.create_sidebar()

        # Main content area.
        self.content_area = tk.Frame(
            self.main_container,
            bg=self.BG
        )

        self.content_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.create_header()

        self.page_container = tk.Frame(
            self.content_area,
            bg=self.BG
        )

        self.page_container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=22
        )

    # --------------------------------------------------
    # SIDEBAR
    # --------------------------------------------------

    def create_sidebar(self):

        brand = tk.Frame(
            self.sidebar,
            bg=self.SIDEBAR
        )

        brand.pack(
            fill="x",
            padx=20,
            pady=(28, 35)
        )

        tk.Label(
            brand,
            text="PAYROLL",
            font=("Segoe UI", 19, "bold"),
            bg=self.SIDEBAR,
            fg=self.WHITE
        ).pack(anchor="w")

        tk.Label(
            brand,
            text="MANAGEMENT SYSTEM",
            font=("Segoe UI", 8, "bold"),
            bg=self.SIDEBAR,
            fg=self.MUTED
        ).pack(anchor="w", pady=(3, 0))

        tk.Frame(
            self.sidebar,
            bg="#35435D",
            height=1
        ).pack(
            fill="x",
            padx=18,
            pady=(0, 20)
        )

        navigation = [
            ("Dashboard", "▦"),
            ("Employees", "♙"),
            ("Add Employee", "＋"),
            ("Salary Slip", "▧"),
            ("Payroll", "▤"),
            ("Payroll Rules", "</>"),
            ("Settings", "⚙")
        ]

        for page, symbol in navigation:

            button = tk.Button(
                self.sidebar,
                text=f"  {symbol}     {page}",
                font=("Segoe UI", 10),
                bg=self.SIDEBAR,
                fg="#D4DCE9",
                activebackground=self.SIDEBAR_ACTIVE,
                activeforeground=self.WHITE,
                relief="flat",
                bd=0,
                anchor="w",
                padx=17,
                pady=13,
                cursor="hand2",
                command=lambda target=page: self.show_page(target)
            )

            button.pack(
                fill="x",
                padx=12,
                pady=2
            )

            self.navigation_buttons[page] = button

        # Sidebar footer.
        footer = tk.Frame(
            self.sidebar,
            bg=self.SIDEBAR
        )

        footer.pack(
            side="bottom",
            fill="x",
            padx=20,
            pady=22
        )

        tk.Label(
            footer,
            text="ACCOUNTS DEPARTMENT",
            font=("Segoe UI", 8, "bold"),
            bg=self.SIDEBAR,
            fg=self.MUTED
        ).pack(anchor="w")

        tk.Label(
            footer,
            text="Payroll System  •  v1.0",
            font=("Segoe UI", 8),
            bg=self.SIDEBAR,
            fg="#74839A"
        ).pack(anchor="w", pady=(5, 0))

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def create_header(self):

        header = tk.Frame(
            self.content_area,
            bg=self.WHITE,
            height=68
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        left = tk.Frame(
            header,
            bg=self.WHITE
        )

        left.pack(
            side="left",
            fill="y",
            padx=25
        )

        self.page_title = tk.Label(
            left,
            text="Dashboard",
            font=("Segoe UI", 14, "bold"),
            bg=self.WHITE,
            fg=self.TEXT
        )

        self.page_title.pack(
            side="left",
            pady=20
        )

        right = tk.Frame(
            header,
            bg=self.WHITE
        )

        right.pack(
            side="right",
            padx=25
        )

        tk.Label(
            right,
            text="ACCOUNTS ADMINISTRATION",
            font=("Segoe UI", 8, "bold"),
            bg=self.WHITE,
            fg=self.MUTED
        ).pack(
            side="left",
            pady=22
        )

    # --------------------------------------------------
    # NAVIGATION HIGHLIGHT
    # --------------------------------------------------

    def update_navigation(self, selected_page):

        for page, button in self.navigation_buttons.items():

            if page == selected_page:

                button.configure(
                    bg=self.SIDEBAR_ACTIVE,
                    fg=self.WHITE
                )

            else:

                button.configure(
                    bg=self.SIDEBAR,
                    fg="#D4DCE9"
                )

    # --------------------------------------------------
    # PAGE NAVIGATION
    # --------------------------------------------------

    def show_page(self, page_name):

        # Clear previous page.
        for widget in self.page_container.winfo_children():
            widget.destroy()

        self.current_page = page_name

        self.page_title.configure(text=page_name)
        self.update_navigation(page_name)

        if page_name == "Dashboard":

            page = DashboardPage(
                self.page_container,
                self.manager,
                self.show_page,
                self.workflow
            )

        elif page_name == "Add Employee":

            page = EmployeeFormPage(
                self.page_container,
                self.workflow
            )

        elif page_name == "Employees":

            page = EmployeeListPage(
                self.page_container,
                self.workflow
            )

        elif page_name == "Salary Slip":

            page = SalarySlipPage(
                self.page_container,
                self.workflow
            )

        elif page_name == "Payroll":

            page = PayrollSummaryPage(
                self.page_container,
                self.workflow
            )

        elif page_name == "Payroll Rules":

            page = PayrollRulesPage(
                self.page_container,
                self.workflow
            )

        elif page_name == "Settings":

            page = SettingsPage(
                self.page_container,
                self.workflow
            )

        else:

            self.show_placeholder(page_name)
            return

        page.pack(
            fill="both",
            expand=True
        )

    # --------------------------------------------------
    # PLACEHOLDER PAGE
    # --------------------------------------------------

    def show_placeholder(self, page_name):

        container = tk.Frame(
            self.page_container,
            bg=self.BG
        )

        container.pack(
            fill="both",
            expand=True
        )

        card = tk.Frame(
            container,
            bg=self.WHITE,
            highlightbackground="#E5E9F1",
            highlightthickness=1
        )

        card.place(
            relx=0.5,
            rely=0.45,
            anchor="center",
            width=520,
            height=280
        )

        tk.Label(
            card,
            text=page_name,
            font=("Segoe UI", 22, "bold"),
            bg=self.WHITE,
            fg=self.TEXT
        ).pack(pady=(55, 12))

        tk.Label(
            card,
            text="This module will be implemented in the next GUI stage.",
            font=("Segoe UI", 10),
            bg=self.WHITE,
            fg="#788397"
        ).pack(pady=5)

        tk.Button(
            card,
            text="Return to Dashboard",
            font=("Segoe UI", 10, "bold"),
            bg=self.BLUE,
            fg=self.WHITE,
            activebackground="#3E60D0",
            activeforeground=self.WHITE,
            relief="flat",
            padx=22,
            pady=11,
            cursor="hand2",
            command=lambda: self.show_page("Dashboard")
        ).pack(pady=25)

    # --------------------------------------------------
    # APPLICATION CLOSE
    # --------------------------------------------------

    def on_close(self):

        try:
            self.workflow.exit_application()

        except Exception:
            pass

        finally:
            self.root.destroy()

    # --------------------------------------------------
    # RUN APPLICATION
    # --------------------------------------------------

    def run(self):

        self.root.mainloop()


# ------------------------------------------------------
# APPLICATION ENTRY POINT
# ------------------------------------------------------

if __name__ == "__main__":

    root = tk.Tk()

    app = PayrollApp(root)

    app.run()