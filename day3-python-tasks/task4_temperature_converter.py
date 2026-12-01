"""Task 4: Temperature converter (Celsius <-> Fahrenheit)."""


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def read_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("Invalid input. Please enter a number, e.g. 36.6")


def main():
    print("=== Temperature Converter ===")
    while True:
        print("\n1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            c = read_number("Enter temperature in Celsius: ")
            print(f"{c:.2f} C = {celsius_to_fahrenheit(c):.2f} F")
        elif choice == "2":
            f = read_number("Enter temperature in Fahrenheit: ")
            print(f"{f:.2f} F = {fahrenheit_to_celsius(f):.2f} C")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
