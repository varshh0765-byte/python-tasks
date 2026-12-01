"""Task 2: Generate and print number patterns using loops."""


def right_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def pyramid(n):
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def inverted_triangle(n):
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def repeated_number_triangle(n):
    for i in range(1, n + 1):
        for _ in range(i):
            print(i, end=" ")
        print()


def number_diamond(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + " ".join(str(i) for _ in range(i)))
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + " ".join(str(i) for _ in range(i)))


def main():
    print("=== Number Pattern Generator ===")
    while True:
        print("\n1. Right triangle (1, 12, 123...)")
        print("2. Pyramid")
        print("3. Inverted triangle")
        print("4. Repeated-number triangle (1, 22, 333...)")
        print("5. Diamond")
        print("6. Exit")
        choice = input("Choose a pattern (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        if choice not in ("1", "2", "3", "4", "5"):
            print("Invalid choice, try again.")
            continue

        rows_text = input("How many rows (1-15)? ").strip()
        if not rows_text.isdigit() or not 1 <= int(rows_text) <= 15:
            print("Please enter a number from 1 to 15.")
            continue
        rows = int(rows_text)
        print()

        if choice == "1":
            right_triangle(rows)
        elif choice == "2":
            pyramid(rows)
        elif choice == "3":
            inverted_triangle(rows)
        elif choice == "4":
            repeated_number_triangle(rows)
        else:
            number_diamond(rows)


if __name__ == "__main__":
    main()
