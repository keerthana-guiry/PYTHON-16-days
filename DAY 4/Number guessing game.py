#Store a secret number and let the user guess until correct, printing "Too high" or "Too low". Count the attempts.
secret = 42
attempts = 0

while True:
    guess = int(input("Guess the number: "))
    attempts+= 1

    if guess > secret:
        print("too high")
    elif guess<secret:
        print("too low")
    else:
        print("Correct! Attempts:", attempts)
        break