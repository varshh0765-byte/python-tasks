"""Task 1: Number Guessing Game (uses conditional statements)."""
import random


def choose_level():
    print("Choose a difficulty level:")
    print("  1. Easy   (number between 1 and 10,  5 tries)")
    print("  2. Medium (number between 1 and 50,  7 tries)")
    print("  3. Hard   (number between 1 and 100, 7 tries)")
    choice = input("Enter 1, 2 or 3: ").strip()
    if choice == "1":
        return 10, 5
    elif choice == "2":
        return 50, 7
    elif choice == "3":
        return 100, 7
    else:
        print("Invalid choice, starting with Easy.")
        return 10, 5


def play():
    highest, tries = choose_level()
    secret = random.randint(1, highest)
    print(f"\nI am thinking of a number between 1 and {highest}. You have {tries} tries.")

    for attempt in range(1, tries + 1):
        guess_text = input(f"Attempt {attempt}/{tries} - your guess: ").strip()
        if not guess_text.isdigit():
            print("Please enter a whole number.")
            continue
        guess = int(guess_text)

        if guess == secret:
            print(f"Correct! You guessed it in {attempt} attempt(s). You win!")
            return
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")

        if abs(guess - secret) <= 2:
            print("Hint: you are very close!")

    print(f"Game over! The number was {secret}.")


def main():
    print("=== Number Guessing Game ===")
    while True:
        play()
        again = input("\nPlay again? (yes/no): ").strip().lower()
        if again != "yes" and again != "y":
            print("Thanks for playing. Goodbye!")
            break
        print()


if __name__ == "__main__":
    main()
