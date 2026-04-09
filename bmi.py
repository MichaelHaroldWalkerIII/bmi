import sys

def calculate_overweight():
    print("Welcome to the Overweight Calculator")
    print("This program calculates BMI and assesses overweight status based on inputs.")
    print("Note: For children and teens (ages 2-19), BMI percentiles are recommended for accurate assessment. This program provides a basic BMI calculation but suggests using the CDC online tool for percentiles.")
    print("Assumes metric units: height in cm, weight in kg, waist in cm.\n")

    try:
        gender = input("Enter gender (M for male, F for female): ").strip().upper()
        if gender not in ['M', 'F']:
            print("Invalid gender input. Please enter M or F.")
            return

        age = float(input("Enter age in years: "))
        if age < 0:
            print("Age cannot be negative.")
            return

        height_cm = float(input("Enter height in cm: "))
        if height_cm <= 0:
            print("Height must be positive.")
            return

        weight_kg = float(input("Enter weight in kg: "))
        if weight_kg <= 0:
            print("Weight must be positive.")
            return

        waist_cm = float(input("Enter waist circumference in cm: "))
        if waist_cm <= 0:
            print("Waist must be positive.")
            return

        # Calculate BMI
        height_m = height_cm / 100
        bmi = weight_kg / (height_m ** 2)
        print(f"\nYour BMI is: {bmi:.2f}")

        # BMI category (for adults; note for children)
        if age < 2:
            print("For infants under 2 years, consult a healthcare professional for appropriate assessments.")
        elif 2 <= age < 20:
            print("For children/teens (2-19 years):")
            print("BMI alone is not sufficient; it should be compared to age- and gender-specific percentiles.")
            print(" - Underweight: BMI < 5th percentile")
            print(" - Normal: 5th to <85th percentile")
            print(" - Overweight: 85th to <95th percentile")
            print(" - Obese: >=95th percentile")
            print("Please use the CDC BMI calculator for precise percentile: https://www.cdc.gov/bmi/child-teen-calculator/index.html")
        else:
            # Adult categories
            if bmi < 18.5:
                bmi_category = "Underweight"
            elif 18.5 <= bmi < 25:
                bmi_category = "Normal weight"
            elif 25 <= bmi < 30:
                bmi_category = "Overweight"
            else:
                bmi_category = "Obese"
            print(f"BMI category (adult): {bmi_category}")

        # Waist circumference risk (adult thresholds; for children, different standards apply)
        print("\nWaist circumference assessment (using adult thresholds; consult doctor for children):")
        if gender == 'M':
            if waist_cm > 102:
                waist_risk = "High risk of health issues due to abdominal fat"
            elif waist_cm > 94:
                waist_risk = "Increased risk"
            else:
                waist_risk = "Low risk"
        else:  # Female
            if waist_cm > 88:
                waist_risk = "High risk of health issues due to abdominal fat"
            elif waist_cm > 80:
                waist_risk = "Increased risk"
            else:
                waist_risk = "Low risk"
        print(f"Waist risk: {waist_risk}")

        # Waist-to-height ratio (universal indicator)
        whr = waist_cm / height_cm
        print(f"\nWaist-to-height ratio: {whr:.2f}")
        if whr > 0.5:
            print("Increased risk of health issues (ratio > 0.5 indicates central obesity)")
        else:
            print("Low risk (ratio <= 0.5)")

    except ValueError:
        print("Invalid input. Please enter numeric values for age, height, weight, and waist.")

    # Ask if want to calculate again
    again = input("\nCalculate for another person? (y/n): ").strip().lower()
    if again == 'y':
        calculate_overweight()

if __name__ == "__main__":
    calculate_overweight()