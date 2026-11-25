# OPTIMINATOR
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

class OptiminatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("OPTIMINATOR")
        self.root.geometry("800x700")

        self.build_ui()

    def build_ui(self):
        # Banner Logo
        banner = tk.Frame(self.root, bg="#1e293b", pady=10, padx=20)
        banner.grid(row=0, column=0, columnspan=10, sticky="ew", pady=(0, 15))
        self.root.grid_columnconfigure(9, weight=1)

        img = Image.open("logo.png").resize((65, 65))
        self.logo_img = ImageTk.PhotoImage(img)

        tk.Label(banner, image=self.logo_img, bg="#1e293b").pack(side="left", padx=(0, 15))

        text_frame = tk.Frame(banner, bg="#1e293b")
        text_frame.pack(side="left")

        tk.Label(
            text_frame, text="⚡ OPTIMINATOR",
            font=("Arial", 18, "bold"), fg="#38bdf8", bg="#1e293b"
        ).pack(anchor="w")

        tk.Label(
            text_frame, text="Linear Programming Solver & Visualizer",
            font=("Arial", 10), fg="#cbd5e1", bg="#1e293b"
        ).pack(anchor="w")


        self.mode = tk.StringVar(value="Maximize")
        dropdown_choice = ttk.Combobox(self.root, textvariable=self.mode,
                                       values=["Maximize", "Minimize"],
                                       state="readonly", width=14)
        dropdown_choice.grid(row=1, column=0, padx=10, pady=10)

        # v1*x + v2*y + v3*z
        ttk.Label(self.root, text="Prod_Z = ").grid(row=1, column=1)

        self.entry_vx = ttk.Entry(self.root, width=10)
        self.entry_vx.grid(row=1, column=2, padx=5)
        ttk.Label(self.root, text="x + ").grid(row=1, column=3)

        self.entry_vy = ttk.Entry(self.root, width=10)
        self.entry_vy.grid(row=1, column=4, padx=5)
        ttk.Label(self.root, text="y + ").grid(row=1, column=5)

        self.entry_vz = ttk.Entry(self.root, width=10)
        self.entry_vz.grid(row=1, column=6, padx=5)
        ttk.Label(self.root, text="z ").grid(row=1, column=7)

        # constraints (1,2,3)
        self.constraints = []

        for i in range(2,5):
            ttk.Label(self.root, text=f"Constrain {i-1}").grid(row=i, column=1, padx=10, pady=10, sticky="e")

            cx = ttk.Entry(self.root, width=10)
            cx.grid(row=i, column=2, padx=5)
            ttk.Label(self.root, text="x + ").grid(row=i, column=3)

            cy = ttk.Entry(self.root, width=10)
            cy.grid(row=i, column=4, padx=5)
            ttk.Label(self.root, text="y + ").grid(row=i, column=5)

            cz = ttk.Entry(self.root, width=10)
            cz.grid(row=i, column=6, padx=5)
            ttk.Label(self.root, text="z ").grid(row=i, column=7)

            sign = tk.StringVar(value="<=")
            dropdown_sign = ttk.Combobox(self.root, textvariable=sign, values=["<=", ">=", "="], state="readonly", width=4)
            dropdown_sign.grid(row=i, column=8, padx=2)

            cb = ttk.Entry(self.root, width=10)
            cb.grid(row=i, column=9, padx=5, sticky="w")

            self.constraints.append((cx, cy, cz, sign,cb))

        # bounds (max/min limits (optional))
        ttk.Label(self.root, text="Max bounds").grid(row=5, column=1, padx=10, pady=10, sticky="e")

        self.bx = ttk.Entry(self.root, width=10)
        self.bx.grid(row=5, column=2, padx=5)
        ttk.Label(self.root, text="x").grid(row=5, column=3)

        self.by = ttk.Entry(self.root, width=10)
        self.by.grid(row=5, column=4, padx=5)
        ttk.Label(self.root, text="y").grid(row=5, column=5)

        self.bz = ttk.Entry(self.root, width=10)
        self.bz.grid(row=5, column=6, padx=5)
        ttk.Label(self.root, text="z").grid(row=5, column=7)

        btn_calc = ttk.Button(self.root, text="Calculate", command=self.on_calculate)
        btn_calc.grid(row=6, column=2, pady=15, sticky="ew")

        self.result_label = ttk.Label(self.root, text="Result shown here...", font=("Arial", 12, "bold"))
        self.result_label.grid(row=7, column=1, columnspan=8, sticky="w", pady=10)

    def on_calculate(self):
        self.result_label.config(text=f"Mode here: {self.mode.get()}")

if __name__ == "__main__":
    root = tk.Tk()
    app = OptiminatorApp(root)
    root.mainloop()

