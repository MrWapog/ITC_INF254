import random

while True:
    # Input range
    start = int(input("Enter start value: "))
    stop = int(input("Enter stop value: "))

    # Generate random number
    num = random.randint(start, stop)

    tries = 0
    guess = None

    # Keep asking until correct
    while guess != num:
        guess_input = input("Enter guess (or type 'quit' to stop): ")

        # Allow user to quit early
        if guess_input.lower() == "quit":
            print(f"You quit the game. The number was {num}.")
            break

        guess = int(guess_input)
        tries += 1

        if guess < num:
            print("Higher.")
        elif guess > num:
            print("Lower.")
        else:
            print(f"You guessed the number after {tries} tries.")

    # If guessed correctly, ask to play again
    if guess == num:
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing! Goodbye")
            break
    else:
        # If user quit, don't ask to play again
        break
