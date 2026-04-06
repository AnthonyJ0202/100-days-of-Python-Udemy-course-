import art
import random
print(art.logo)
print("Welcome to Number Guessing Game!")
print("I'm thinking og a number between 1 and 100")
attempt = 0
num = random.randint(1, 100)
difficulty = input("Choose a difficulty: Type 'easy' or 'hard': ")
if difficulty == 'easy':
    attempt = 10
elif difficulty == 'hard':
    attempt = 5
while attempt > 0:
    print(f"You have {attempt} attempts remaining to guess the number")
    guess = int(input("Make a guess: "))
    if guess > num:
        print("Too high")
    elif guess < num:
        print("Too low")
    elif guess == num:
        print(f"You got it! The answer is {num}")
        quit()
    attempt -= 1
print("You've ran out of guesses. Refresh the page to continue")
