import tkinter as tk

class BMICalculator:
    def __init__(self, master):
        self.master = master
        master.title("BMI Calculator")

        self.label_gender = tk.Label(master, text="Gender:")
        self.label_gender.grid(row=0, column=0, sticky="w")

        self.gender_var = tk.StringVar()
        self.gender_var.set("male")  # Default gender selection
        self.radio_male = tk.Radiobutton(master, text="Male", variable=self.gender_var, value="male")
        self.radio_male.grid(row=0, column=1, sticky="w")
        self.radio_female = tk.Radiobutton(master, text="Female", variable=self.gender_var, value="female")
        self.radio_female.grid(row=0, column=2, sticky="w")

        self.label_height = tk.Label(master, text="Height (mtr):")
        self.label_height.grid(row=1, column=0, sticky="w")

        self.label_weight = tk.Label(master, text="Weight (kg):")
        self.label_weight.grid(row=2, column=0, sticky="w")

        self.entry_height = tk.Entry(master)
        self.entry_height.grid(row=1, column=1)

        self.entry_weight = tk.Entry(master)
        self.entry_weight.grid(row=2, column=1)

        self.calculate_button = tk.Button(master, text="Calculate BMI", command=self.calculate_bmi)
        self.calculate_button.grid(row=3, columnspan=2)

        self.result_label = tk.Label(master, text="")
        self.result_label.grid(row=4, columnspan=2)

    def calculate_bmi(self):
        try:
            height = float(self.entry_height.get())
            weight = float(self.entry_weight.get())

            bmi = weight / ((height / 100) ** 2)  # Convert height from cm to meters

            bmi_result = "Your BMI is {:.2f}".format(bmi)


            self.result_label.config(text=bmi_result)
        except ValueError:
            self.result_label.config(text="Envalid Error!!Please enter valid numbers of your height and weight.")

def main():
    root = tk.Tk()
    app = BMICalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
