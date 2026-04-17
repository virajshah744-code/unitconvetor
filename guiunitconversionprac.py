import tkinter as tk
from tkinter import messagebox


def convert(event=None):
    selected = choice.get()

    if selected == "rupees":
        value_text = rupees_entry.get().strip()
    elif selected == "celsius":
        value_text = celsius_entry.get().strip()
    elif selected == "inches":
        value_text = inches_entry.get().strip()

    if not value_text:
        messagebox.showerror("Error", f"Please enter a value in the {selected} field")
        return

    try:
        value = float(value_text)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")
        return

    if selected == "rupees":
        result = value / 80
        message = f"{value} rupees = {result:.2f} dollars"
    elif selected == "celsius":
        result = (value * 9 / 5) + 32
        message = f"{value} celsius = {result:.2f} fahrenheit"
    elif selected == "inches":
        result = value * 2.54
        message = f"{value} inches = {result:.2f} centimeters"

    messagelabel.config(text=message)
    messagebox.showinfo("Conversion Result", message)


root = tk.Tk()
root.title("Unit conversion")
root.geometry("400x300")
root.resizable(True, True)

choice = tk.StringVar(value="rupees")

# Column 0 → Radio buttons
tk.Radiobutton(root, text="", variable=choice, value="rupees").grid(row=0, column=0, padx=5, pady=5)
tk.Radiobutton(root, text="", variable=choice, value="celsius").grid(row=1, column=0, padx=5, pady=5)
tk.Radiobutton(root, text="", variable=choice, value="inches").grid(row=2, column=0, padx=5, pady=5)

# Column 1 → Labels
tk.Label(root, text="rupees", bg="blue", fg="red").grid(row=0, column=1, padx=5, pady=5)
tk.Label(root, text="celsius", bg="blue", fg="red").grid(row=1, column=1, padx=5, pady=5)
tk.Label(root, text="inches", bg="blue", fg="red").grid(row=2, column=1, padx=5, pady=5)

# Column 2 → Entry fields
rupees_entry = tk.Entry(root)
rupees_entry.grid(row=0, column=2, padx=5, pady=5)

celsius_entry = tk.Entry(root)
celsius_entry.grid(row=1, column=2, padx=5, pady=5)

inches_entry = tk.Entry(root)
inches_entry.grid(row=2, column=2, padx=5, pady=5)

# Convert button
button = tk.Button(root, text="convert", command=convert)
button.grid(row=3, column=0, columnspan=3, pady=10)

# Result label
messagelabel = tk.Label(root, text="")
messagelabel.grid(row=4, column=0, columnspan=3, pady=10)

root.bind("<Return>", convert)

root.mainloop()