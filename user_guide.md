# USER GUIDE
## Accounts Department Employee Payroll Management System

## 1. Introduction

The Accounts Department Employee Payroll Management System is a desktop application developed to simplify employee payroll management.

The application provides a graphical interface for registering employees, managing employee records, calculating salaries, generating salary slips, and viewing payroll summaries.

It also includes a custom Payroll Calculation Language and a Finite State Machine-based workflow system.

## 2. Starting the Application

Open a terminal in the project directory.

Execute:

```bash
python main.py
```

The main application window will appear.

The left sidebar contains the main navigation options.

## 3. Dashboard

The Dashboard provides an overview of the payroll system.

It displays summary information about registered employees and payroll calculations.

The dashboard also provides quick navigation to important modules.

## 4. Employee Registration

To register a new employee:

1. Select **Add Employee** from the sidebar.
2. Enter the Employee ID.
3. Enter the employee's full name.
4. Enter the designation.
5. Enter the basic salary.
6. Enter house allowance.
7. Enter medical allowance.
8. Enter transport allowance.
9. Enter bonus.
10. Enter deductions.
11. Select the registration button.

The system validates the employee information before registration.

### Validation Rules

- Employee ID cannot be empty.
- Employee name cannot be empty.
- Designation cannot be empty.
- Salary values must be numeric.
- Negative salary amounts are not accepted.
- Duplicate employee IDs are not accepted.
- Deductions cannot exceed gross salary.

The Reset button clears the registration form.

## 5. Employee Directory

Select **Employees** from the sidebar.

This module displays the registered employee records.

It allows the user to review the employee information stored in the system.

## 6. Salary Slip

Select **Salary Slip** from the sidebar.

Enter the employee ID and perform a search.

If the employee exists, the system displays:

- Employee ID
- Employee name
- Designation
- Basic salary
- House allowance
- Medical allowance
- Transport allowance
- Bonus
- Gross salary
- Deductions
- Net salary payable

If the employee ID does not exist, the system displays an appropriate message.

## 7. Payroll Summary

Select **Payroll** from the sidebar.

The payroll summary module displays the overall payroll information.

The summary includes:

- Total number of employees.
- Total gross salary.
- Total deductions.
- Total net salary.

## 8. Payroll Rules

Select **Payroll Rules** from the sidebar.

This module provides an editor for the custom Payroll Calculation Language.

Default payroll rules:

```text
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS

NET = GROSS - DEDUCTIONS
```

### Available Operations

**Validate Rules**

Checks whether the currently displayed PCL source is valid.

**Reload From File**

Loads the saved payroll rules from the PCL file.

**Save & Compile**

Validates the edited source, saves it, and reloads the compiled rules for payroll calculations.

Always validate new rules before using them.

## 9. Settings

Select **Settings** from the sidebar.

The Settings module provides application information and diagnostic information.

It includes information about the payroll rule engine and FSM workflow.

The diagnostic refresh option updates the displayed information.

## 10. Data Storage

The application stores employee records in:

```text
data/employees.csv
```

The CSV file allows employee information to persist between application sessions.

For backup:

1. Close the application.
2. Copy the CSV file.
3. Store the copy in a secure location.

Do not share real employee data publicly.

## 11. Closing the Application

Use the window close button to exit the application.

The application performs its workflow exit operation before closing.

## 12. Running Tests

To run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The test suite verifies the major backend, compiler, automata, payroll rule engine, and workflow components.

During development, 59 automated tests were reported successful.