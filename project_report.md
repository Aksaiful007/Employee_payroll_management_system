# PROJECT REPORT

# Accounts Department Employee Payroll Management System

**Course:** Automata Theory and Compiler Design

**Project Title:** Accounts Department Employee Payroll Management System

**Student Name:** [Your Name]

**Student ID:** [Your Student ID]

**Department:** [Your Department]

**Institution:** [Your University]

**Course Instructor:** [Instructor Name]

**Submission Date:** [Date]

---

# 1. Introduction

The Accounts Department Employee Payroll Management System is a desktop-based software application developed using Python.

The main purpose of this project is to simplify employee payroll management by providing an integrated system for employee registration, salary calculation, salary-slip generation, and payroll summarization.

The project also demonstrates the practical implementation of Compiler Design and Automata Theory.

A custom Payroll Calculation Language (PCL) is developed to define salary calculation rules. A compiler processes the language, while a Finite State Machine (FSM) manages the application's operational workflow.

# 2. Problem Statement

Manual payroll management can be time-consuming and prone to calculation errors.

Maintaining employee information, calculating salaries, handling deductions, and preparing payroll summaries manually can create inconsistencies and increase administrative effort.

A computerized payroll management system can improve accuracy, organization, and efficiency.

This project addresses the problem by developing a desktop application that automates important payroll operations.

# 3. Project Objectives

The main objectives are:

1. To develop a graphical employee payroll management application.
2. To register and manage employee records.
3. To calculate gross salary and net salary.
4. To generate individual employee salary slips.
5. To summarize overall payroll information.
6. To implement a custom payroll calculation language.
7. To develop compiler components for processing payroll rules.
8. To implement a Finite State Machine for workflow management.
9. To integrate compiler and automata concepts into a practical software application.
10. To test the system using automated unit and integration tests.

# 4. Tools and Technologies

| Tool / Technology | Application |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| CSV | Data persistence |
| Decimal | Monetary calculations |
| Lexer | Lexical analysis |
| Parser | Syntax analysis |
| AST | Program representation |
| Semantic Analyzer | Semantic validation |
| Interpreter | Execution of payroll rules |
| FSM | Workflow control |
| Unittest | Automated testing |
| Visual Studio Code | Development environment |

# 5. System Modules

The application is divided into several modules.

## 5.1 Employee Management

Handles employee registration and employee information.

## 5.2 Payroll Management

Handles salary calculation, employee payroll information, and payroll summaries.

## 5.3 CSV Storage

Stores employee records locally and retrieves them when the application starts.

## 5.4 Compiler

Processes the custom Payroll Calculation Language.

## 5.5 Automata

Controls the payroll application's operational workflow using a Finite State Machine.

## 5.6 Graphical User Interface

Provides a user-friendly interface for interacting with the system.

# 6. Payroll Calculation

The application calculates gross salary using:

```text
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS
```

Net salary is calculated using:

```text
NET = GROSS - DEDUCTIONS
```

Example:

| Component | Amount |
|---|---:|
| Basic Salary | 20,000 |
| House Allowance | 5,000 |
| Medical Allowance | 2,000 |
| Transport Allowance | 1,000 |
| Bonus | 2,000 |
| Gross Salary | 30,000 |
| Deductions | 1,500 |
| Net Salary | 28,500 |

# 7. Compiler Design Implementation

The project implements a custom Payroll Calculation Language.

The compiler consists of:

1. Lexical Analysis.
2. Syntax Analysis.
3. AST Construction.
4. Semantic Analysis.
5. Interpretation.

The lexer converts source code into tokens.

The parser checks the syntax and constructs an Abstract Syntax Tree.

The semantic analyzer validates the program.

The interpreter executes the validated program and calculates the required payroll values.

# 8. Automata Theory Implementation

A Finite State Machine is used to manage payroll workflow operations.

The FSM includes states such as:

- START
- MENU
- ADD_EMPLOYEE
- VALIDATE_EMPLOYEE
- CALCULATE_SALARY
- SAVE_EMPLOYEE
- VIEW_EMPLOYEES
- SEARCH_EMPLOYEE
- PAYROLL_SUMMARY
- ERROR
- EXIT

The FSM uses input symbols to determine transitions between states.

The workflow controller connects the FSM with the payroll manager.

This provides a structured approach to handling application operations.

# 9. Graphical User Interface

The application contains seven main interface modules.

Insert screenshots of:

1. Dashboard.
2. Add Employee.
3. Employees.
4. Salary Slip.
5. Payroll Summary.
6. Payroll Rules.
7. Settings and Diagnostics.

For each screenshot, explain the purpose and functionality of the corresponding module.

# 10. Testing and Results

The project includes automated tests covering:

- Employee model.
- Salary calculations.
- CSV storage.
- FSM transitions.
- Compiler components.
- Payroll rule engine.
- Workflow integration.

The test command is:

```bash
python -m unittest discover -s tests -v
```

**Development result:** 59 automated tests were reported successful during development.

Insert the final test output from the submitted project here.

Manual testing should also cover:

- Successful employee registration.
- Duplicate employee ID rejection.
- Invalid salary input.
- Salary slip lookup.
- Payroll summary calculation.
- Payroll rule validation.
- Payroll rule reloading.
- Application shutdown.

# 11. Limitations

The current application has the following scope limitations:

- Employee data is stored locally in CSV.
- The application is designed primarily for a single local user.
- It does not provide a centralized multi-user database.
- Advanced payroll reporting and historical payroll periods may require further development.

# 12. Future Improvements

Possible future enhancements include:

1. Database integration.
2. User authentication.
3. Role-based access control.
4. PDF salary slip generation.
5. Monthly payroll history.
6. Advanced reporting.
7. Automated backups.
8. Standalone executable distribution.

# 13. Conclusion

The Accounts Department Employee Payroll Management System successfully demonstrates the integration of payroll management functionality with important concepts from Compiler Design and Automata Theory.

The custom Payroll Calculation Language provides a structured approach to payroll calculations.

The compiler processes payroll rules through lexical analysis, syntax analysis, AST construction, semantic validation, and interpretation.

The Finite State Machine manages application workflows through defined states and transitions.

The project provided practical experience in Python programming, GUI development, compiler implementation, automata, software architecture, testing, and system integration.

# 14. References

Add the actual materials consulted during development, such as:

1. Python Official Documentation — https://docs.python.org/3/
2. Tkinter Documentation — https://docs.python.org/3/library/tkinter.html
3. Course lecture notes on Automata Theory.
4. Course lecture notes on Compiler Design.
5. Relevant textbooks and academic references used in the project.