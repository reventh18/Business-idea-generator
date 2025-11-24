import tkinter as tk
from tkinter import ttk, messagebox
from generator import find_business_idea

def generate():
    industry = industry_var.get()
    audience = audience_var.get()
    budget = budget_var.get()

    if not industry or not audience or not budget:
        messagebox.showwarning("Missing Input", "Please select all fields!")
        return

    idea = find_business_idea(industry, audience, budget)
    result_text.set(idea)

# Main Window
root = tk.Tk()
root.title("Business Idea Creator")
root.geometry("500x400")
root.resizable(False, False)

# Variables
industry_var = tk.StringVar()
audience_var = tk.StringVar()
budget_var = tk.StringVar()
result_text = tk.StringVar()

# Title Label
title = tk.Label(root, text="Business Idea Creator", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Industry
ttk.Label(root, text="Select Industry:").pack()
industry_choice = ttk.Combobox(root, textvariable=industry_var, values=[
    "education", "food", "fashion"
], state="readonly")
industry_choice.pack(pady=5)

# Audience
ttk.Label(root, text="Select Target Audience:").pack()
audience_choice = ttk.Entry(root, textvariable=audience_var)
audience_choice.pack(pady=5)

# Budget
ttk.Label(root, text="Select Budget:").pack()
budget_choice = ttk.Combobox(root, textvariable=budget_var, values=[
    "low", "medium", "high"
], state="readonly")
budget_choice.pack(pady=5)

# Button
btn = ttk.Button(root, text="Generate Idea", command=generate)
btn.pack(pady=15)

# Result Label
result_label = tk.Label(root, textvariable=result_text, wraplength=400, justify="center", font=("Arial", 12))
result_label.pack(pady=10)

# Run App
root.mainloop()
