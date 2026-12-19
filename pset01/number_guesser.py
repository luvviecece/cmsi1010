import random
import sys


def main():
    while True:
        secret_number = random.randint(1, 1000)
        attempts = 0

        while True:
            response = input(
                "Guess a number between 1 and 1000 "
                "(or type 'bye'/'exit'): "
            )
            cleaned = response.strip().lower()

            if cleaned in ("bye", "exit"):
                print("Goodbye!")
                sys.exit(0)

            if not cleaned.isdigit():
                print("Please enter a valid number")
                continue

            guess = int(cleaned)
            if not 1 <= guess <= 1000:
                print("Please enter a number between 1 and 1000.")
                continue

            attempts += 1

            if guess > secret_number:
                print("Too high!")
            elif guess < secret_number:
                print("Too low!")
            else:
                word = "attempt" if attempts == 1 else "attempts"
                print("Congratulations! You guessed the number!")
                print(f"Attempts: {attempts} ({word})")
                print("Starting a new round...")
                break


if __name__ == "__main__":
    main()

