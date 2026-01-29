import tkinter as tk
from tkinter import ttk

class BMICalculator:
    def __init__(self, master):
        self.master = master
        master.title("BMI Calculator")

        # Create BMI class instance
        self.bmi = BMI()

        # Create GUI elements
        self.label_height = tk.Label(master, text="Height (cm):")
        self.entry_height = tk.Entry(master)
        self.label_weight = tk.Label(master, text="Weight (kg):")
        self.entry_weight = tk.Entry(master)
        self.button_calculate = tk.Button(master, text="Calculate BMI", command=self.calculate_bmi)
        self.label_bmi = tk.Label(master, text="")
        self.label_message = tk.Label(master, text="")

        # Grid layout
        self.label_height.grid(row=0, column=0)
        self.entry_height.grid(row=0, column=1)
        self.label_weight.grid(row=1, column=0)
        self.entry_weight.grid(row=1, column=1)
        self.button_calculate.grid(row=2, column=0, columnspan=2)
        self.label_bmi.grid(row=3, column=0, columnspan=2)
        self.label_message.grid(row=4, column=0, columnspan=2)

    def calculate_bmi(self):
        height = float(self.entry_height.get()) / 100
        weight = float(self.entry_weight.get())
        bmi_value = self.bmi.calculate_bmi(height, weight)
        self.label_bmi.config(text=f"Your BMI is: {bmi_value:.2f}")

        # Set message and color based on BMI value
        if bmi_value < 18.5:
            self.label_message.config(text="Underweight", fg="blue")
        elif bmi_value < 25:
            self.label_message.config(text="Healthy", fg="green")
        elif bmi_value < 30:
            self.label_message.config(text="Overweight", fg="yellow")
        else:
            self.label_message.config(text="Obese", fg="red")

class BMI:
    def calculate_bmi(self, height, weight):
        return weight / (height ** 2)

root = tk.Tk()
app = BMICalculator(root)
root.mainloop()
