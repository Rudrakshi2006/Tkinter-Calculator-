import tkinter as tk

# Global variables
display_var = None
first_num = None
operator = None

# Function to display numbers
def button_click(number):
    current = display_var.get()

    # Prevent multiple decimal points
    if number == "." and "." in current:
        return

    display_var.set(current + str(number))

# Function to clear display
def button_clear():
    global first_num, operator
    display_var.set("")
    first_num = None
    operator = None

# Function to store operator
def button_operation(op):
    global first_num, operator

    try:
        first_num = float(display_var.get())
        operator = op
        display_var.set("")
    except ValueError:
        display_var.set("Error")
        first_num = None
        operator = None

# Function to calculate result
def button_equals():
    global first_num, operator

    try:
        second_num = float(display_var.get())

        if first_num is None or operator is None:
            return

        if operator == "+":
            result = first_num + second_num

        elif operator == "-":
            result = first_num - second_num

        elif operator == "*":
            result = first_num * second_num

        elif operator == "/":
            if second_num == 0:
                display_var.set("Cannot divide by zero")
                return
            result = first_num / second_num

        # Display result
        if result == int(result):
            display_var.set(str(int(result)))
        else:
            display_var.set(str(result))

        first_num = None
        operator = None

    except:
        display_var.set("Error")


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x420")
root.resizable(False, False)

# Configure Grid
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

for i in range(6):
    root.grid_rowconfigure(i, weight=1)

# Display
display_var = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 18),
    justify="right",
    bd=8
)

entry.grid(row=0, column=0, columnspan=4,
           padx=10, pady=10, sticky="nsew")

# Buttons
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("+",4,2),
    ("C",5,0), ("=",5,1)
]

for item in buttons:
    text = item[0]
    row = item[1]
    col = item[2]

    if text == "C":
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",14),
            command=button_clear
        )
        btn.grid(row=row, column=col,
                 padx=5, pady=5, sticky="nsew")

    elif text == "=":
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",14),
            command=button_equals
        )
        btn.grid(row=row, column=col,
                 columnspan=3,
                 padx=5, pady=5,
                 sticky="nsew")

    elif text == "+":
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",14),
            command=lambda: button_operation("+")
        )
        btn.grid(row=row, column=col,
                 columnspan=2,
                 padx=5, pady=5,
                 sticky="nsew")

    elif text in ["-","*","/"]:
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",14),
            command=lambda op=text: button_operation(op)
        )
        btn.grid(row=row, column=col,
                 padx=5, pady=5,
                 sticky="nsew")

    else:
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",14),
            command=lambda num=text: button_click(num)
        )
        btn.grid(row=row, column=col,
                 padx=5, pady=5,
                 sticky="nsew")

root.mainloop()