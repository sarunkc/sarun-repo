import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        height = float(height_entry.get())
        weight = float(weight_entry.get())
        
        if height <= 0 or weight <= 0:
            messagebox.showerror("Error", "Height and Weight must be positive numbers.")
            return
        
        bmi = weight / ((height/100) ** 2)
        result_label.config(text=f"BMI: {bmi:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for Height and Weight.")

def clear_entries():
    height_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    result_label.config(text="BMI: ")

# Create the main window
root = tk.Tk()
root.title("BMI Calculator")

# Create labels
height_label = tk.Label(root, text="Height (cm):")
height_label.pack()

# Create entry for height
height_entry = tk.Entry(root)
height_entry.pack()

weight_label = tk.Label(root, text="Weight (kg):")
weight_label.pack()

# Create entry for weight
weight_entry = tk.Entry(root)
weight_entry.pack()

# Create Calculate button
calculate_button = tk.Button(root, text="Calculate", command=calculate_bmi)
calculate_button.pack()

# Create Clear button
clear_button = tk.Button(root, text="Clear", command=clear_entries)
clear_button.pack()

# Create result label
result_label = tk.Label(root, text="BMI: ")
result_label.pack()

# Run the main loop
root.mainloop()