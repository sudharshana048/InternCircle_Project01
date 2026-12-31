import math

print("Welcome to Interactive Calculator!")
print("InternCircle Project 01")


# Calculator functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        print("Error: Cannot divide by zero.")
        return None
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * 0.621371


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * 2.20462


# Currency conversion
def convert_currency(amount, rate):
    return amount * rate


# Input validation
def get_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if not math.isfinite(number):
                print("Please enter a finite number.")
                continue
            return number
        except ValueError:
            print("Invalid input. Enter a number.")


# Display menu
def show_menu():
    print("\n--- Main Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Kilometres to Miles")
    print("6. Celsius to Fahrenheit")
    print("7. Kilograms to Pounds")
    print("8. Currency Conversion")
    print("9. Exit")


# Main program
def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice in ("1", "2", "3", "4"):
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")

            if choice == "1":
                result = add(a, b)
            elif choice == "2":
                result = subtract(a, b)
            elif choice == "3":
                result = multiply(a, b)
            else:
                result = divide(a, b)

            if result is not None:
                print("Result:", result)

        elif choice == "5":
            km = get_number("Enter kilometres: ")
            if km < 0:
                print("Distance cannot be negative.")
            else:
                print(f"Result: {km_to_miles(km):.2f} miles")

        elif choice == "6":
            celsius = get_number("Enter Celsius: ")
            print(f"Result: {celsius_to_fahrenheit(celsius):.2f} F")

        elif choice == "7":
            kg = get_number("Enter kilograms: ")
            if kg < 0:
                print("Weight cannot be negative.")
            else:
                print(f"Result: {kg_to_pounds(kg):.2f} pounds")

        elif choice == "8":
            amount = get_number("Enter amount: ")
            rate = get_number("Enter exchange rate: ")

            if amount < 0 or rate <= 0:
                print("Enter a non-negative amount and positive rate.")
            else:
                print(f"Converted amount: {convert_currency(amount, rate):.2f}")

        elif choice == "9":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice. Select 1 to 9.")


# Start the program
if __name__ == "__main__":
    main()
    