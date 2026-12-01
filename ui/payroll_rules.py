
"""
Accounts Department Employee Payroll Management System

Module: payroll_rules.py
Purpose: Edit, validate, save and reload PCL payroll rules.
"""

import tkinter as tk
from tkinter import messagebox

from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer


class PayrollRulesPage(tk.Frame):

    BG = "#F4F6FA"
    CARD = "#FFFFFF"
    TEXT = "#172033"
    MUTED = "#788397"
    BLUE = "#3157D5"
    GREEN = "#15966B"
    RED = "#C0392B"
    BORDER = "#E5E9F1"

    def __init__(self, parent, workflow):

        super().__init__(parent, bg=self.BG)

        self.workflow = workflow
        self.manager = workflow.manager
        self.rules_path = self.manager.rule_engine.rules_path

        self.create_page()
        self.load_rules()

    def create_page(self):

        # Heading
        heading = tk.Frame(self, bg=self.BG)
        heading.pack(fill="x", pady=(0, 12))

        tk.Label(
            heading,
            text="Payroll Rules",
            font=("Segoe UI", 22, "bold"),
            bg=self.BG,
            fg=self.TEXT
        ).pack(anchor="w")

        tk.Label(
            heading,
            text="Edit and compile your custom Payroll Calculation Language.",
            font=("Segoe UI", 9),
            bg=self.BG,
            fg=self.MUTED
        ).pack(anchor="w", pady=(4, 0))

        # Compact information strip
        info = tk.Frame(
            self,
            bg="#EAF0FF",
            highlightbackground="#D9E2FA",
            highlightthickness=1
        )
        info.pack(fill="x", pady=(0, 12))

        tk.Label(
            info,
            text=(
                "Compiler pipeline: Lexer  →  Parser  →  "
                "Semantic Analyzer  →  Interpreter"
            ),
            font=("Segoe UI", 9, "bold"),
            bg="#EAF0FF",
            fg=self.BLUE
        ).pack(anchor="w", padx=14, pady=11)

        # Main editor card
        editor_card = tk.Frame(
            self,
            bg=self.CARD,
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        editor_card.pack(fill="both", expand=True)

        # Editor heading
        editor_header = tk.Frame(editor_card, bg=self.CARD)
        editor_header.pack(fill="x", padx=16, pady=(12, 8))

        tk.Label(
            editor_header,
            text="PCL SOURCE CODE",
            font=("Segoe UI", 9, "bold"),
            bg=self.CARD,
            fg=self.TEXT
        ).pack(side="left")

        tk.Label(
            editor_header,
            text=self.rules_path.name,
            font=("Segoe UI", 8),
            bg=self.CARD,
            fg=self.MUTED
        ).pack(side="right")

        # Text editor and scrollbars
        editor_frame = tk.Frame(editor_card, bg=self.CARD)
        editor_frame.pack(
            fill="both",
            expand=True,
            padx=16,
            pady=(0, 8)
        )

        self.editor = tk.Text(
            editor_frame,
            height=10,
            font=("Consolas", 11),
            bg="#111827",
            fg="#E5E7EB",
            insertbackground="white",
            selectbackground="#3157D5",
            relief="flat",
            bd=0,
            padx=14,
            pady=12,
            undo=True,
            wrap="none"
        )

        vertical = tk.Scrollbar(
            editor_frame,
            orient="vertical",
            command=self.editor.yview
        )

        horizontal = tk.Scrollbar(
            editor_frame,
            orient="horizontal",
            command=self.editor.xview
        )

        self.editor.configure(
            yscrollcommand=vertical.set,
            xscrollcommand=horizontal.set
        )

        self.editor.grid(row=0, column=0, sticky="nsew")
        vertical.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")

        editor_frame.grid_rowconfigure(0, weight=1)
        editor_frame.grid_columnconfigure(0, weight=1)

        # Fixed status and action bar
        footer = tk.Frame(
            editor_card,
            bg="#FAFBFD",
            highlightbackground=self.BORDER,
            highlightthickness=1
        )
        footer.pack(side="bottom", fill="x")

        self.status_label = tk.Label(
            footer,
            text="Ready.",
            font=("Segoe UI", 8),
            bg="#FAFBFD",
            fg=self.MUTED
        )
        self.status_label.pack(
            anchor="w",
            padx=14,
            pady=(9, 5)
        )

        actions = tk.Frame(footer, bg="#FAFBFD")
        actions.pack(fill="x", padx=12, pady=(0, 10))

        tk.Button(
            actions,
            text="Validate Rules",
            font=("Segoe UI", 9, "bold"),
            bg="#EDF1F7",
            fg=self.TEXT,
            activebackground="#DCE3EF",
            relief="flat",
            bd=0,
            padx=14,
            pady=9,
            cursor="hand2",
            command=self.validate_rules
        ).pack(side="left")

        tk.Button(
            actions,
            text="Reload From File",
            font=("Segoe UI", 9, "bold"),
            bg="#EDF1F7",
            fg=self.TEXT,
            activebackground="#DCE3EF",
            relief="flat",
            bd=0,
            padx=14,
            pady=9,
            cursor="hand2",
            command=self.load_rules
        ).pack(side="left", padx=7)

        tk.Button(
            actions,
            text="Save & Compile",
            font=("Segoe UI", 9, "bold"),
            bg=self.BLUE,
            fg="white",
            activebackground="#2447BB",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=18,
            pady=9,
            cursor="hand2",
            command=self.save_rules
        ).pack(side="right")

    def get_source(self):
        return self.editor.get("1.0", "end-1c")

    def set_status(self, message, color=None):

        self.status_label.config(
            text=message,
            fg=color or self.MUTED
        )

    def compile_source(self, source):

        tokens = Lexer(source).tokenize()
        program = Parser(tokens).parse()
        SemanticAnalyzer().validate(program)

        return program

    def validate_rules(self):

        try:

            self.compile_source(self.get_source())

            self.set_status(
                "✓ Validation successful. All compiler stages passed.",
                self.GREEN
            )

            messagebox.showinfo(
                "Validation Successful",
                "The payroll rules passed lexical, syntax and semantic validation.\n\n"
                "The source has not been saved yet.",
                parent=self
            )

            return True

        except Exception as error:

            self.set_status(
                "✗ Validation failed. Correct the source code.",
                self.RED
            )

            messagebox.showerror(
                "Validation Error",
                str(error),
                parent=self
            )

            return False

    def load_rules(self):

        try:

            source = self.rules_path.read_text(encoding="utf-8")

            self.editor.delete("1.0", "end")
            self.editor.insert("1.0", source)

            self.set_status(
                "Rules loaded from payroll_rules.pcl.",
                self.GREEN
            )

        except Exception as error:

            self.set_status(
                "Could not load the rules file.",
                self.RED
            )

            messagebox.showerror(
                "Load Error",
                str(error),
                parent=self
            )

    def save_rules(self):

        source = self.get_source()

        if not source.strip():

            messagebox.showwarning(
                "Empty Rules",
                "Payroll rules cannot be empty.",
                parent=self
            )
            return

        # Compile before touching the existing file.
        try:
            self.compile_source(source)

        except Exception as error:

            self.set_status(
                "Rules were not saved because validation failed.",
                self.RED
            )

            messagebox.showerror(
                "Compilation Failed",
                str(error),
                parent=self
            )
            return

        previous_source = None

        try:

            if self.rules_path.exists():
                previous_source = self.rules_path.read_text(
                    encoding="utf-8"
                )

            self.rules_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            self.rules_path.write_text(
                source,
                encoding="utf-8"
            )

            # Activate the newly saved rules.
            self.manager.reload_payroll_rules()

            self.set_status(
                "✓ Rules saved and compiled successfully.",
                self.GREEN
            )

            messagebox.showinfo(
                "Rules Updated",
                "Payroll rules were successfully validated, saved and activated.",
                parent=self
            )

        except Exception as error:

            # Restore the previous source if activation fails.
            try:

                if previous_source is not None:

                    self.rules_path.write_text(
                        previous_source,
                        encoding="utf-8"
                    )

                    self.manager.reload_payroll_rules()

            except Exception:
                pass

            self.set_status(
                "Could not activate the updated rules.",
                self.RED
            )

            messagebox.showerror(
                "Save Error",
                f"The updated rules could not be activated.\n\n{error}",
                parent=self
            )
