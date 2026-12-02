# Project 01: Interactive Calculator & Unit Converter
# Python Programming - InternCircle

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to get valid number input
def read_number(prompt):
    while True:
        try:
            value = input(prompt).strip()

            if value == "":
                print("Input cannot be empty. Please try again.")
                continue

            return float(value)

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic operations
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Unit conversion menu
def unit_converter():
    while True:
        print("\n----- UNIT CONVERTER -----")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            print(f"Result: {km_to_miles(km):.4f} miles")

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            print(f"Result: {celsius_to_fahrenheit(celsius):.2f} Fahrenheit")

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print(f"Result: {kg_to_pounds(kg):.4f} pounds")

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please select 1 to 4.")


# Main calculator menu
def main():
    while True:
        print("\n================================")
        print("     INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Conversion")
        print("6. Quit")
        print("================================")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Thank you for using the calculator!")
            print("Goodbye!")
            break

        elif choice == "5":
            unit_converter()

        elif choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                result = add(a, b)


            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            else:
                result = divide(a, b)

            print("Result:", result)

        else:
            print("Invalid choice! Please select between 1 and 6.")


# Start the program
if __name__ == "__main__":
    main()