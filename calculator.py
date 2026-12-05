# Interactive Calculator and Unit Converter

# Conversion Factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371
}


# Read valid number
def read_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Enter a valid number.")


# Arithmetic Functions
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


# Unit Conversion Functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Main Program
def main():

    while True:

        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Kilometres to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Quit")

        choice = input("Enter your choice: ").strip()

        if choice in ["1", "2", "3", "4"]:

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":

            km = read_number("Enter kilometres: ")
            print("Miles:", round(km_to_miles(km), 2))

        elif choice == "6":

            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:",
                  round(celsius_to_fahrenheit(celsius), 2))

        elif choice == "7":

            print("Thank you! Program ended.")
            break

        else:
            print("Invalid choice! Select 1 to 7.")


if __name__ == "__main__":
    main()
