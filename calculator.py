from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("320x280")

e = Entry(root, width=24, font=("Arial", 16), borderwidth=5, justify="right")
e.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

def click(value):
    current = e.get()
    e.delete(0, END)
    e.insert(0, current + str(value))

def clear():
    e.delete(0, END)

def equal():
    try:
        result = eval(e.get())
        e.delete(0, END)
        e.insert(0, str(result))
    except:
        e.delete(0, END)
        e.insert(0, "Error")


Button(root, text="7", width=6, height=2,
       command=lambda: click("7")).grid(row=1, column=0, padx=5, pady=5)
Button(root, text="8", width=6, height=2,
       command=lambda: click("8")).grid(row=1, column=1, padx=5, pady=5)
Button(root, text="9", width=6, height=2,
       command=lambda: click("9")).grid(row=1, column=2, padx=5, pady=5)
Button(root, text="/", width=6, height=2,
       command=lambda: click("/")).grid(row=1, column=3, padx=5, pady=5)


Button(root, text="4", width=6, height=2,
       command=lambda: click("4")).grid(row=2, column=0, padx=5, pady=5)
Button(root, text="5", width=6, height=2,
       command=lambda: click("5")).grid(row=2, column=1, padx=5, pady=5)
Button(root, text="6", width=6, height=2,
       command=lambda: click("6")).grid(row=2, column=2, padx=5, pady=5)
Button(root, text="*", width=6, height=2,
       command=lambda: click("*")).grid(row=2, column=3, padx=5, pady=5)


Button(root, text="1", width=6, height=2,
       command=lambda: click("1")).grid(row=3, column=0, padx=5, pady=5)
Button(root, text="2", width=6, height=2,
       command=lambda: click("2")).grid(row=3, column=1, padx=5, pady=5)
Button(root, text="3", width=6, height=2,
       command=lambda: click("3")).grid(row=3, column=2, padx=5, pady=5)
Button(root, text="-", width=6, height=2,
       command=lambda: click("-")).grid(row=3, column=3, padx=5, pady=5)


Button(root, text="0", width=6, height=2,
       command=lambda: click("0")).grid(row=4, column=0, padx=5, pady=5)
Button(root, text="C", width=6, height=2,
       command=clear).grid(row=4, column=1, padx=5, pady=5)
Button(root, text="=", width=6, height=2,
       command=equal).grid(row=4, column=2, padx=5, pady=5)
Button(root, text="+", width=6, height=2,
       command=lambda: click("+")).grid(row=4, column=3, padx=5, pady=5)

root.mainloop()
