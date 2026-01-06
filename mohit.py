import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry widget
entry = tk.Entry(
    root,
    font=("Arial", 20),
    borderwidth=5,
    relief="ridge",
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Function to handle button click
def button_click(value):
    entry.insert(tk.END, value)

# Function to clear the entry
def clear():
    entry.delete(0, tk.END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Buttons list
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 1
col = 0

# Create buttons dynamically
for button in buttons:
    if button == '=':
        tk.Button(
            root,
            text=button,
            width=5,
            height=2,
            font=("Arial", 15),
            command=calculate
        ).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(
            root,
            text=button,
            width=5,
            height=2,
            font=("Arial", 15),
            command=lambda b=button: button_click(b)
        ).grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
tk.Button(
    root,
    text="C",
    width=22,
    height=2,
    font=("Arial", 15),
    command=clear
).grid(row=row, column=0, columnspan=4, pady=10)

# Run the application
root.mainloop()
