def get_positive_float(prompt, min_val, max_val):
    while True:
        try:
            value = float(input(prompt))
            if value < min_val or value > max_val:
                print(f"Enter value between {min_val} and {max_val}")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_bmi(weight, height):
    return weight / (height ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def main():
    print("=== BMI Calculator ===")

    weight = get_positive_float("Enter weight (kg): ", 20, 300)
    height = get_positive_float("Enter height (meters): ", 1.0, 2.5)

    bmi = calculate_bmi(weight, height)
    category = classify_bmi(bmi)

    print(f"\nYour BMI: {bmi:.2f}")
    print(f"Category: {category}")


if __name__ == "__main__":
    main()
