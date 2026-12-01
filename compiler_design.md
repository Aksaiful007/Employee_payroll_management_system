# COMPILER DESIGN AND AUTOMATA IMPLEMENTATION

## Accounts Department Employee Payroll Management System

## 1. Introduction

The Accounts Department Employee Payroll Management System incorporates concepts from Compiler Design and Automata Theory into a practical desktop application.

The system uses a custom domain-specific language called Payroll Calculation Language (PCL) to define salary calculation rules.

A compiler pipeline processes the PCL source code, while a Finite State Machine controls the application's payroll workflow.

The integration of these concepts demonstrates how theoretical computer science concepts can be applied to a real-world software system.

## 2. Payroll Calculation Language (PCL)

PCL is a simple domain-specific language designed for describing payroll calculations.

The default program is:

```text
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS

NET = GROSS - DEDUCTIONS
```

The language uses assignment statements and arithmetic expressions.

### Input Variables

| Variable | Description |
|---|---|
| BASIC | Basic salary |
| HOUSE | House allowance |
| MEDICAL | Medical allowance |
| TRANSPORT | Transport allowance |
| BONUS | Additional bonus |
| DEDUCTIONS | Total salary deductions |

### Output Variables

| Variable | Description |
|---|---|
| GROSS | Gross salary |
| NET | Net salary |

## 3. Compiler Architecture

The compiler consists of the following stages:

1. Lexical Analysis
2. Syntax Analysis
3. Abstract Syntax Tree Construction
4. Semantic Analysis
5. Interpretation

### 3.1 Lexical Analysis

Lexical analysis is the first stage of the compiler.

The lexer reads the PCL source code and converts it into a sequence of tokens.

Examples of token categories include:

- Identifiers
- Assignment operators
- Arithmetic operators
- Numeric literals
- Other supported language symbols

The lexer identifies the smallest meaningful units of the source program.

Implementation:

```text
compiler/lexer.py
compiler/tokens.py
```

### 3.2 Syntax Analysis

The parser receives tokens from the lexer.

It checks whether the token sequence follows the grammar of PCL.

If the source code violates the language grammar, the parser reports a syntax error.

Implementation:

```text
compiler/parser.py
```

### 3.3 Abstract Syntax Tree

The parser constructs an Abstract Syntax Tree representing the structure of the payroll program.

The AST provides a structured representation of assignments and arithmetic expressions.

Implementation:

```text
compiler/ast_nodes.py
```

### 3.4 Semantic Analysis

Semantic analysis checks whether the parsed program follows the semantic rules of PCL.

It validates the program beyond basic grammatical correctness.

Implementation:

```text
compiler/semantic.py
```

### 3.5 Interpretation

The interpreter evaluates the validated AST.

It receives payroll input values and calculates the requested output values.

For example:

```text
BASIC = 20000
HOUSE = 5000
MEDICAL = 2000
TRANSPORT = 1000
BONUS = 2000
DEDUCTIONS = 1500
```

The interpreter calculates:

```text
GROSS = 20000 + 5000 + 2000 + 1000 + 2000

GROSS = 30000

NET = 30000 - 1500

NET = 28500
```

Implementation:

```text
compiler/interpreter.py
```

## 4. Payroll Rule Engine Integration

The payroll rule engine connects the compiler with the payroll management system.

Its responsibilities include:

- Loading PCL source code.
- Tokenizing the source.
- Parsing the token sequence.
- Performing semantic validation.
- Executing the validated program.
- Retrieving gross salary and net salary.
- Checking the calculated values.

Implementation:

```text
payroll/rule_engine.py
```

The payroll manager uses the rule engine when processing employee payroll calculations.

## 5. Automata Theory Implementation

The application uses a Finite State Machine to control the payroll workflow.

An FSM is a mathematical model consisting of:

- A finite set of states.
- A finite set of input symbols.
- A transition function.
- An initial state.
- One or more designated terminal or accepting states, depending on the FSM design.

In this project, the FSM represents the operational states of the payroll application.

### 5.1 Workflow States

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

### 5.2 Input Symbols

The FSM uses input symbols representing application events.

Examples include:

- INIT
- ADD
- VIEW
- SEARCH
- SUMMARY
- EXIT
- SUBMIT_VALID
- SUBMIT_INVALID
- VALIDATION_OK
- VALIDATION_FAILED
- CALCULATION_DONE
- SAVE_SUCCESS
- SAVE_FAILURE
- OPERATION_DONE
- RESET

### 5.3 State Transitions

The FSM changes its current state based on the received input symbol.

For example, the employee registration workflow can be represented conceptually as:

```text
START
  |
  | INIT
  v
MENU
  |
  | ADD
  v
ADD_EMPLOYEE
  |
  | SUBMIT_VALID
  v
VALIDATE_EMPLOYEE
  |
  | VALIDATION_OK
  v
CALCULATE_SALARY
  |
  | CALCULATION_DONE
  v
SAVE_EMPLOYEE
  |
  | SAVE_SUCCESS
  v
MENU
```

If validation or saving fails, the FSM follows the corresponding error-handling transition.

### 5.4 Workflow Controller

The workflow controller integrates the FSM with the payroll manager.

It ensures that payroll operations follow the defined state transitions.

Implementation:

```text
automata/workflow.py
```

The FSM implementation is located in:

```text
automata/fsm.py
automata/states.py
```

## 6. Overall System Architecture

The system can be understood through the following logical flow:

```text
              USER
                |
                v
        TKINTER GUI
                |
                v
       WORKFLOW CONTROLLER
                |
                v
          FINITE STATE
            MACHINE
                |
                v
        PAYROLL MANAGER
                |
                v
        PAYROLL RULE ENGINE
                |
                v
          PCL COMPILER
                |
       +--------+--------+
       |        |        |
       v        v        v
     LEXER    PARSER   SEMANTIC
                        ANALYZER
       |        |        |
       +--------+--------+
                |
                v
           INTERPRETER
                |
                v
       SALARY CALCULATIONS
                |
                v
          CSV STORAGE
```

This diagram represents the conceptual interaction of the main components rather than every internal function call.

## 7. Error Handling and Validation

The application performs validation at different levels.

### Employee Validation

- Required employee information.
- Numeric salary values.
- Non-negative salary amounts.
- Valid deduction amounts.
- Unique employee IDs.

### Compiler Validation

- Token recognition.
- Syntax checking.
- Semantic checking.
- Valid payroll expressions.

### Workflow Validation

- Valid state transitions.
- Invalid submission handling.
- Calculation failure handling.
- Save failure handling.
- Workflow recovery.

## 8. Testing

The project includes unit and integration tests for:

- Employee model.
- Salary calculations.
- CSV storage.
- FSM transitions.
- Compiler components.
- Payroll rule engine.
- Workflow integration.

The complete test command is:

```bash
python -m unittest discover -s tests -v
```

During development, the project developer reported 59 successful automated tests.

## 9. Conclusion

The project demonstrates the practical integration of Compiler Design and Automata Theory into a desktop payroll management application.

The custom PCL compiler makes payroll calculations rule-driven, while the FSM controls the operational workflow.

The project demonstrates how lexical analysis, parsing, AST construction, semantic validation, interpretation, and state transitions can be used in a practical software system.