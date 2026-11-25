# OPTIMINATOR
import tkinter as tk
from tkinter import ttk

# window
root = tk.Tk()
root.title("OPTIMINATOR")
root.geometry("700x500")

# dropdown min/max
mode = tk.StringVar(value="Maximize")
dropdown_choice = ttk.Combobox(root, textvariable=mode, values=["Maximize", "Minimize"],state="readonly", width=14)
dropdown_choice.grid(row=0, column=0, padx=10, pady=10)

# v1*x + v2*y + v3*z
ttk.Label(root, text="Prod_Z = ").grid(row=0, column=1)

entry_vx = ttk.Entry(root, width=10)
entry_vx.grid(row=0, column=2, padx=5)
ttk.Label(root, text="x + ").grid(row=0, column=3)

entry_vy = ttk.Entry(root, width=10)
entry_vy.grid(row=0, column=4, padx=5)
ttk.Label(root, text="y + ").grid(row=0, column=5)

entry_vz = ttk.Entry(root, width=10)
entry_vz.grid(row=0, column=6, padx=5)
ttk.Label(root, text="z ").grid(row=0, column=7)

# constraints (1,2,3)
constraints = []

for i in range(1,4):
    ttk.Label(root, text=f"Constrain {i}").grid(row=i, column=1, padx=10, pady=10, sticky="e")

root.mainloop()

