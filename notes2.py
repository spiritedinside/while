import random

print("=== Guessing the number ===")
secret = random.randint(1, 20)
current_attempt = 0
guess = None

while guess != secret and current_attempt <= 2:
    current_attempt += 1
    guess = int(input("Guess a number between 1 and 20: "))

    if guess < secret:
        print(f"{guess} is too low.")
        continue

    if guess > secret:
        print(f"{guess} is too high.")

if guess == secret:
    print("You guessed the secret number {secret} in {current_attempt} attempts.")
else:
    print(f"You failed to guess the secret number {secret} in 3 attempts.")