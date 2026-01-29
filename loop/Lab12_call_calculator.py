import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class CallChargeCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Call Charge Calculator")
        self.frame = ttk.Frame(root, padding="10")
        self.frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        self.category_vars = {}
        self.rate_categories = ["Daytime", "Evening", "Off-Peak"]

        self.row_index = 0
        self.create_category_radiobuttons()
        self.create_minutes_entry()
        self.create_calculate_button()

    def create_category_radiobuttons(self):
        for category in self.rate_categories:
            category_var = tk.BooleanVar()
            self.category_vars[category] = category_var
            ttk.Radiobutton(self.frame, text=category, variable=category_var, value=1, command=lambda category=category: self.select_category(category)).grid(row=self.row_index, column=0, sticky=tk.W, padx=(0, 10))
            self.row_index += 1

    def create_minutes_entry(self):
        minutes_label = ttk.Label(self.frame, text="Enter the numbers of minutes:")
        minutes_label.grid(row=self.row_index, column=0, sticky=tk.W, padx=(0, 10))

        self.minutes_entry = ttk.Entry(self.frame, width=10)
        self.minutes_entry.grid(row=self.row_index, column=1, sticky=(tk.W, tk.E))
        self.row_index += 1

    def create_calculate_button(self):
        calculate_button = ttk.Button(self.frame, text="Calculate Charge", command=self.calculate_charge)
        calculate_button.grid(row=self.row_index, column=0, columnspan=2, pady=(10, 0))

    def select_category(self, category):
        for cat in self.rate_categories:
            if cat!= category:
                self.category_vars[cat].set(0)
        self.category_vars[category].set(1)

    def calculate_charge(self):
        selected_categories = [category for category in self.rate_categories if self.category_vars[category].get() == 1]

        if not selected_categories:
            messagebox.showerror("Error!!!Please select at least one rate category.")
            return

        try:
            minutes = int(self.minutes_entry.get())
        except ValueError:
            messagebox.showerror("Error!!!Please enter a valid number of minutes.")
            return

        if minutes <= 0:
            messagebox.showerror("Error!!!Please enter a positive number of minutes.")
            return

        total_charge = 0
        for category in selected_categories:
            if category == "Daytime":
                charge = minutes * 0.07
            elif category == "Evening":
                charge = minutes * 0.12
            elif category == "Off-Peak":
                charge = minutes * 0.05

            total_charge += charge

        message = f"The total charge for {minutes} minutes in the selected categorie is ${total_charge:.2f}."
        messagebox.showinfo("Call Charge", message)

if __name__ == "__main__":
    root = tk.Tk()
    app = CallChargeCalculator(root)
    root.mainloop()