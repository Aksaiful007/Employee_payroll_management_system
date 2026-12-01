# Accounts Department Employee Payroll Management System

A Python-based desktop application designed to manage employee information, automate salary calculations, generate salary slips, and summarize payroll operations.

This project demonstrates the practical application of **Automata Theory and Compiler Design** through a custom Payroll Calculation Language (PCL), compiler implementation, and Finite State Machine (FSM) workflow management.

## Features

### Employee Management
- Register new employees.
- Store employee ID, name, designation, and salary information.
- Validate employee information.
- Prevent duplicate employee IDs.
- View registered employees.

### Payroll Management
- Calculate gross salary automatically.
- Calculate net salary after deductions.
- Generate individual employee salary slips.
- Display overall payroll summaries.
- Calculate total employee count, gross payroll, deductions, and net payroll.

### Compiler Implementation
- Custom Payroll Calculation Language (PCL).
- Lexical analysis using a lexer.
- Syntax analysis using a parser.
- Abstract Syntax Tree (AST) construction.
- Semantic validation.
- Expression interpretation.
- Integration with the payroll calculation engine.

### Automata Implementation
- Finite State Machine (FSM).
- Defined states and input symbols.
- State transition management.
- Employee registration workflow.
- Validation and error-handling workflow.
- Integration with the payroll manager.

### Additional Features
- CSV-based employee data storage.
- Graphical user interface built with Tkinter.
- Payroll rule editor.
- Rule validation and reloading.
- Application diagnostics.
- Automated unit and integration tests.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| CSV | Employee data storage |
| Decimal | Accurate monetary calculations |
| Lexer | Lexical analysis |
| Parser | Syntax analysis |
| AST | Program representation |
| Semantic Analyzer | Semantic validation |
| Interpreter | Payroll rule execution |
| Finite State Machine | Workflow management |
| Unittest | Automated testing |

## Project Structure

```text
payroll-management-system/
│
├── main.py
│
├── payroll/
│   ├── employee.py
│   ├── salary.py
│   ├── storage.py
│   ├── manager.py
│   └── rule_engine.py
│
├── compiler/
│   ├── tokens.py
│   ├── lexer.py
│   ├── ast_nodes.py
│   ├── parser.py
│   ├── semantic.py
│   └── interpreter.py
│
├── automata/
│   ├── states.py
│   ├── fsm.py
│   └── workflow.py
│
├── ui/
│   ├── app.py
│   ├── dashboard.py
│   ├── employee_form.py
│   ├── employee_list.py
│   ├── salary_slip.py
│   ├── payroll_summary.py
│   ├── payroll_rules.py
│   └── settings.py
│
├── data/
│   └── employees.csv
│
├── rules/
│   └── payroll_rules.pcl
│
├── tests/
│   ├── test_employee.py
│   ├── test_salary.py
│   ├── test_storage.py
│   ├── test_automata.py
│   ├── test_compiler.py
│   ├── test_rule_engine.py
│   └── test_workflow.py
│
├── docs/
│   ├── USER_GUIDE.md
│   ├── COMPILER_DESIGN.md
│   └── PROJECT_REPORT.md
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

Some folders may also contain `__init__.py` files.

## System Requirements

- Python 3.10 or newer.
- Tkinter support.
- Windows, Linux, or macOS.
- A graphical desktop environment.

Python 3.13 is suitable for this project.

## Installation

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

During Windows installation, enable the option:

`Add Python to PATH`

### Step 2: Download the Project

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Alternatively, download the ZIP file from GitHub and extract it.

### Step 3: Open the Project Folder

Open the project folder in Visual Studio Code or a terminal.

### Step 4: Run the Application

Execute:

```bash
python main.py
```

The Payroll Management System graphical interface should open.

## Optional Virtual Environment

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Then run:

```bash
python main.py
```

## Running Automated Tests

The project includes unit and integration tests.

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

**Development testing result:** All 59 automated tests were reported successful during development.

Run the tests again after downloading the project to verify the copy on your machine.

## Payroll Calculation Rules

The default payroll calculation rules are defined in:

`rules/payroll_rules.pcl`

Default PCL program:

```text
# Calculate gross salary
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS

# Calculate net salary
NET = GROSS - DEDUCTIONS
```

The Payroll Rules module allows the user to edit, validate, and reload payroll calculation rules.

## Data Storage

Employee information is stored locally using CSV.

Location:

`data/employees.csv`

The application uses CSV-based persistence to save and retrieve employee records.

**Privacy notice:** Employee records may contain personal and salary information. Never publish real employee records in a public repository. Use dummy data for demonstrations.

## Academic Relevance

This project demonstrates the practical implementation of concepts from Automata Theory and Compiler Design.

Compiler concepts:
- Lexical Analysis
- Syntax Analysis
- Abstract Syntax Tree
- Semantic Analysis
- Interpretation

Automata concepts:
- Finite State Machine
- States
- Input Symbols
- Transition Functions
- State Transitions
- Workflow Control

## Documentation

Additional documentation is available in the `docs/` directory:

- `USER_GUIDE.md` — Application usage instructions.
- `COMPILER_DESIGN.md` — Compiler and automata architecture.
- `PROJECT_REPORT.md` — Academic project report template.

## Future Improvements

Possible extensions include:

- Database integration.
- User authentication and role-based access.
- PDF salary slip generation.
- Monthly payroll history.
- Advanced payroll reports.
- Automated data backup.
- Standalone executable packaging.

## Project Information

**Project Title:** Accounts Department Employee Payroll Management System

**Course:** Automata Theory and Compiler Design

**Programming Language:** Python

**GUI Framework:** Tkinter

**Storage:** CSV

**Project Type:** Academic Desktop Application

**Developer:** [Your Name]

**Institution:** [Your University]

**Department:** [Your Department]

## License

This project is distributed under the MIT License. See the `LICENSE` file for details.