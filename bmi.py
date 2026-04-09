import tkinter as tk
from tkinter import ttk, messagebox


class BMIVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Visualizer")
        self.root.geometry("520x620")
        self.root.resizable(False, False)

        self.create_widgets()

    def create_widgets(self):
        main = ttk.Frame(self.root, padding=20)
        main.pack(fill="both", expand=True)

        # --- Inputs ---
        inputs = ttk.LabelFrame(main, text="Inputs", padding=10)
        inputs.pack(fill="x", pady=(0, 15))

        ttk.Label(inputs, text="Gender:").grid(row=0, column=0, sticky="w", pady=4)
        self.gender_var = tk.StringVar(value="M")
        ttk.Combobox(inputs, textvariable=self.gender_var, values=["M", "F"],
                     state="readonly", width=8).grid(row=0, column=1, sticky="w", pady=4)

        ttk.Label(inputs, text="Age (years):").grid(row=1, column=0, sticky="w", pady=4)
        self.age_var = tk.StringVar()
        ttk.Entry(inputs, textvariable=self.age_var, width=15).grid(row=1, column=1, sticky="w", pady=4)

        ttk.Label(inputs, text="Height (cm):").grid(row=2, column=0, sticky="w", pady=4)
        self.height_var = tk.StringVar()
        ttk.Entry(inputs, textvariable=self.height_var, width=15).grid(row=2, column=1, sticky="w", pady=4)

        ttk.Label(inputs, text="Weight (kg):").grid(row=3, column=0, sticky="w", pady=4)
        self.weight_var = tk.StringVar()
        ttk.Entry(inputs, textvariable=self.weight_var, width=15).grid(row=3, column=1, sticky="w", pady=4)

        ttk.Label(inputs, text="Waist (cm):").grid(row=4, column=0, sticky="w", pady=4)
        self.waist_var = tk.StringVar()
        ttk.Entry(inputs, textvariable=self.waist_var, width=15).grid(row=4, column=1, sticky="w", pady=4)

        ttk.Button(inputs, text="Calculate", command=self.calculate).grid(row=5, column=0, columnspan=2, pady=10)

        # --- Results ---
        results = ttk.LabelFrame(main, text="Results", padding=10)
        results.pack(fill="x", pady=(0, 15))

        self.bmi_label = ttk.Label(results, text="BMI: —", font=("Helvetica", 16, "bold"))
        self.bmi_label.pack(anchor="w")

        self.category_label = ttk.Label(results, text="Category: —", font=("Helvetica", 12))
        self.category_label.pack(anchor="w", pady=(4, 0))

        self.waist_label = ttk.Label(results, text="Waist risk: —", font=("Helvetica", 11))
        self.waist_label.pack(anchor="w", pady=(4, 0))

        self.whr_label = ttk.Label(results, text="Waist-to-height ratio: —", font=("Helvetica", 11))
        self.whr_label.pack(anchor="w", pady=(4, 0))

        self.note_label = ttk.Label(results, text="", font=("Helvetica", 10), foreground="gray")
        self.note_label.pack(anchor="w", pady=(6, 0))

        # --- Visual BMI Scale ---
        viz = ttk.LabelFrame(main, text="BMI Scale", padding=10)
        viz.pack(fill="x")

        self.canvas = tk.Canvas(viz, width=460, height=60, bg="#f0f0f0", highlightthickness=0)
        self.canvas.pack()
        self.draw_scale()
        self.marker = None

    def draw_scale(self):
        """Draw the colored BMI scale bar with labels."""
        w, h = 460, 60
        segments = [
            (0, 18.5, "#5da7ff", "Underweight"),
            (18.5, 25, "#4caf50", "Normal"),
            (25, 30, "#ffeb3b", "Overweight"),
            (30, 40, "#f44336", "Obese"),
        ]
        self.scale_min, self.scale_max = 10, 40
        total_range = self.scale_max - self.scale_min
        bar_y, bar_h = 20, 20

        x = 10
        bar_w = w - 20
        for lo, hi, color, label in segments:
            seg_w = bar_w * (hi - lo) / total_range
            self.canvas.create_rectangle(x, bar_y, x + seg_w, bar_y + bar_h, fill=color, outline="")
            # Label below
            mid_x = x + seg_w / 2
            self.canvas.create_text(mid_x, bar_y + bar_h + 12, text=label, font=("Helvetica", 9))
            x += seg_w

        # Axis labels
        self.canvas.create_text(10, bar_y - 8, text=str(self.scale_min), font=("Helvetica", 9), anchor="n")
        self.canvas.create_text(w - 10, bar_y - 8, text=str(self.scale_max), font=("Helvetica", 9), anchor="n")

    def draw_marker(self, bmi):
        """Draw or move the marker to the BMI position."""
        w = 460
        total_range = self.scale_max - self.scale_min
        bar_w = w - 20
        bar_x = 10
        clamped = max(self.scale_min, min(self.scale_max, bmi))
        pos = bar_x + bar_w * (clamped - self.scale_min) / total_range

        if self.marker:
            self.canvas.delete(self.marker)
        # Draw a triangle pointer
        self.marker = self.canvas.create_polygon(
            pos, 10, pos - 6, 0, pos + 6, 0,
            fill="black", outline="black"
        )

    def calculate(self):
        try:
            gender = self.gender_var.get().strip().upper()
            age = float(self.age_var.get())
            height_cm = float(self.height_var.get())
            weight_kg = float(self.weight_var.get())
            waist_cm = float(self.waist_var.get())

            if gender not in ("M", "F"):
                raise ValueError("Gender must be M or F")
            if age < 0:
                raise ValueError("Age cannot be negative")
            if height_cm <= 0 or weight_kg <= 0 or waist_cm <= 0:
                raise ValueError("Height, weight, and waist must be positive")

            height_m = height_cm / 100
            bmi = weight_kg / (height_m ** 2)

            # BMI category
            if age < 2:
                category = "N/A (infant)"
                cat_color = "gray"
                note = "Consult a healthcare professional for infants."
            elif 2 <= age < 20:
                category = "See percentiles"
                cat_color = "gray"
                note = "For children/teens, use CDC percentiles: https://www.cdc.gov/bmi/child-teen-calculator"
            else:
                if bmi < 18.5:
                    category, cat_color = "Underweight", "blue"
                elif 18.5 <= bmi < 25:
                    category, cat_color = "Normal weight", "green"
                elif 25 <= bmi < 30:
                    category, cat_color = "Overweight", "orange"
                else:
                    category, cat_color = "Obese", "red"
                note = ""

            # Waist risk
            if gender == "M":
                if waist_cm > 102:
                    waist_risk = "High risk of health issues due to abdominal fat"
                elif waist_cm > 94:
                    waist_risk = "Increased risk"
                else:
                    waist_risk = "Low risk"
            else:
                if waist_cm > 88:
                    waist_risk = "High risk of health issues due to abdominal fat"
                elif waist_cm > 80:
                    waist_risk = "Increased risk"
                else:
                    waist_risk = "Low risk"

            whr = waist_cm / height_cm
            whr_note = "Increased risk" if whr > 0.5 else "Low risk"

            # Update labels
            self.bmi_label.config(text=f"BMI: {bmi:.2f}")
            self.category_label.config(text=f"Category: {category}", foreground=cat_color)
            self.waist_label.config(text=f"Waist risk: {waist_risk}")
            self.whr_label.config(text=f"Waist-to-height ratio: {whr:.2f} ({whr_note})")
            self.note_label.config(text=note)

            # Update visual marker
            self.draw_marker(bmi)

        except ValueError as e:
            messagebox.showerror("Invalid Input", str(e))
        except ZeroDivisionError:
            messagebox.showerror("Error", "Height cannot be zero.")


if __name__ == "__main__":
    root = tk.Tk()
    app = BMIVisualizer(root)
    root.mainloop()
