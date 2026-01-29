import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def calculate_charge():
    rate_category = rate_var.get()
    minutes = int(minutes_entry.get())
    
    if rate_category == "Daytime":
        charge = 0.40 * minutes
    elif rate_category == "Evening":
        charge = 0.25 * minutes
    elif rate_category == "Night":
        charge = 0.15 * minutes
    
    messagebox.showinfo("Call Charge", f"The charge for the {rate_category} call of {minutes} minutes is ${charge:.2f}")

root = tk.Tk()
root.title("Call Charge Calculator")

rate_var = tk.StringVar()
rate_var.set("Daytime")

rate_frame = ttk.LabelFrame(root, text="Rate Category")
rate_frame.pack(padx=20, pady=10)

daytime_radio = ttk.Radiobutton(rate_frame, text="Daytime", variable=rate_var, value="Daytime")
daytime_radio.pack(anchor="w")

evening_radio = ttk.Radiobutton(rate_frame, text="Evening", variable=rate_var, value="Evening")
evening_radio.pack(anchor="w")

night_radio = ttk.Radiobutton(rate_frame, text="Night", variable=rate_var, value="Night")
night_radio.pack(anchor="w")

minutes_label = ttk.Label(root, text="Minutes of Call:")
minutes_label.pack(padx=20, pady=5)

minutes_entry = ttk.Entry(root)
minutes_entry.pack(padx=20, pady=5)

calculate_button = ttk.Button(root, text="Calculate Charge", command=calculate_charge)
calculate_button.pack(padx=20, pady=10)

root.mainloop()
