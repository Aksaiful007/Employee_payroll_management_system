
"""
Accounts Department Employee Payroll Management System

Main application entry point.
"""

import tkinter as tk
from tkinter import messagebox

from ui.app import PayrollApp


def main():

    root = tk.Tk()

    try:

        application = PayrollApp(root)

        application.run()

    except Exception as error:

        messagebox.showerror(
            "Application Startup Error",
            str(error)
        )

        root.destroy()


if __name__ == "__main__":

    main()
