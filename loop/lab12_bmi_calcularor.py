import tkinter as tk
from tkinter import ttk

class BMI:
    def __init__(self, height, weight):
        self.height = height
        self.weight = weight

    def calculate(self):
        if self.height > 0 and self.weight > 0:
            return self.weight / (self.height ** 2)
        else:
            return None

    def get_category(self):
        bmi = self.calculate()

        if bmi is not None:
            if bmi < 18.5:
                category = "UNDERWEIGHT"
            elif bmi >= 18.5 and bmi < 24.9:
                category = "HEALTHY"
            elif bmi >= 25.0 and bmi < 29.9:
                category = "OVERWEIGHT"
            else:
                category = "OBSES"

            return category

def calculate_bmi():
    height = height_entry.get()
    weight = weight_entry.get()
    gender = gender_var.get()

    if height and weight:
        try:
            height = float(height)
            weight = float(weight)

            bmi_calculator = BMI(height, weight)
            bmi = bmi_calculator.calculate()

            if bmi is not None:
                category = bmi_calculator.get_category()
                result_label.config(text=f"Your BMI is {bmi:.2f}. You are a {gender} and fall under the {category} category.")
        except ValueError:
            result_label.config(text="Error!!! Please enter valid numeric values for height and weight.")
    else:
        result_label.config(text="Error!!! Please do not leave height and weight entries empty.")

root = tk.Tk()
root.title("BMI Calculator")

frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

height_label = ttk.Label(frame, text="Enter your height in meters(mtr):")
height_label.grid(row=0, column=0, sticky=tk.W, padx=(0, 10))

height_entry = ttk.Entry(frame, width=10)
height_entry.grid(row=0, column=1, sticky=(tk.W, tk.E))

weight_label = ttk.Label(frame, text="Enter your weight in kilograms(kg):")
weight_label.grid(row=1, column=0, sticky=tk.W, padx=(0, 10))

weight_entry = ttk.Entry(frame, width=10)
weight_entry.grid(row=1, column=1, sticky=(tk.W, tk.E))

gender_label = ttk.Label(frame, text="Select your gender:")
gender_label.grid(row=2, column=0, sticky=tk.W, padx=(0, 10))

gender_var = tk.StringVar()
gender_menu = ttk.OptionMenu(frame, gender_var, "Options","Male","Female")
gender_menu.grid(row=2, column=1, sticky=(tk.W, tk.E))

calculate_button = ttk.Button(frame, text="Calculate BMI", command=calculate_bmi)
calculate_button.grid(row=3, column=0, columnspan=2, pady=(10, 0))

result_label = ttk.Label(frame, text="")
result_label.grid(row=4, column=0, columnspan=2, pady=(10, 0))

root.mainloop()