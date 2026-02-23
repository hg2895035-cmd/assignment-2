import random

best_score = None

while True:
    number = random.randint(1, 100)
    attempts = 7
    used = 0
    guessed = False

    print("\nNUMBER GUESSING GAME")
    print("I have selected a number between 1 and 100.")
    print("You have 7 attempts to guess it.")

    while attempts > 0:
        try:
            guess_input = input("\nEnter your guess: ")
            guess = int(guess_input)
        except ValueError:
            print("Please enter a valid integer between 1 and 100.")
            continue

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        used += 1
        attempts -= 1

        if guess == number:
            print("Congratulations! You guessed the correct number.")
            print("Attempts used:", used)
            guessed = True

            if best_score is None or used < best_score:
                best_score = used
                print("New Best Score!", best_score, "attempts")

            break

        elif guess < number:
            print("Too LOW!")
        else:
            print("Too HIGH!")

        
        if abs(guess - number) <= 5 and guess != number:
            print("Hint: You are VERY close!")

        if attempts > 0:
            print("Attempts remaining:", attempts)

    if not guessed:
        print("\nGame Over! The correct number was:", number)

    again = input("\nDo you want to play again? (yes/no): ")
    if again.lower() != "yes":
        print("Thank you for playing!")
        break