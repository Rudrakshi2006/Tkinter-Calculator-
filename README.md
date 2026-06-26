# Calculator Using Tkinter

## Objective

The objective of this project is to develop a simple calculator application using Python's Tkinter library. The calculator provides a Graphical User Interface (GUI) that allows users to perform basic arithmetic operations such as addition, subtraction, multiplication, and division.

---

## Problem Statement

Create a Python calculator application using the Tkinter library that provides a graphical user interface (GUI) for performing basic arithmetic operations.

The calculator should:

- Display an input field for entering numbers and viewing results.
- Include buttons for digits (0–9).
- Support the following operations:
  - Addition (+)
  - Subtraction (-)
  - Multiplication (*)
  - Division (/)
- Include an Equals (=) button to calculate the result.
- Include a Clear (C) button to reset the display.
- Handle invalid expressions and division by zero.

---

## Features

- User-friendly Graphical User Interface (GUI)
- Number buttons (0–9)
- Decimal point support (.)
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Equals (=) button
- Clear (C) button
- Error handling for:
  - Invalid input
  - Division by zero
- Responsive grid layout

---

## Tkinter Widgets Used

| Widget | Purpose |
|---------|---------|
| Tk() | Creates the main application window |
| Entry | Displays numbers and results |
| Button | Used for digits, operators, equals, and clear |
| StringVar | Stores and updates the calculator display |

---

## Functions Used

### `button_click(number)`
Appends the selected digit or decimal point to the display.

### `button_operation(operator)`
Stores the first operand and selected operator, then prepares the display for the second operand.

### `button_equals()`
Performs the selected arithmetic operation and displays the result.

### `button_clear()`
Clears the display and resets the calculator.

---

## Supported Operations

- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)

---

## Error Handling

The calculator handles:

- Invalid mathematical expressions
- Division by zero
- Empty input

---

## Requirements

- Python 3.x
- Tkinter (comes pre-installed with Python)

---

## Project Structure

```
Calculator/
│
├── calculator.py
└── README.md
```

---

## How to Run

1. Save the program as **calculator.py**.
2. Open Command Prompt or Terminal.
3. Navigate to the project folder.
4. Run the following command:

```bash
python calculator.py
```

---

## Expected Output

A calculator window opens with:

- Display screen
- Number buttons (0–9)
- Decimal button
- Arithmetic operation buttons (+, −, ×, ÷)
- Equals (=) button
- Clear (C) button

The user can:

- Enter numbers using the on-screen buttons.
- Perform arithmetic calculations.
- View the result in the display.
- Clear the display at any time.

---

## Learning Outcomes

After completing this project, students will understand:

- Tkinter GUI programming
- Event-driven programming
- Button commands and callback functions
- Entry widgets and StringVar
- Grid layout management
- Basic arithmetic operations in Python
- Exception handling

---
