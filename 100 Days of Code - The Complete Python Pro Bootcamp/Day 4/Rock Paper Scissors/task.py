import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
input = int(input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors\n"))
random_bot = random.randint(0,2)
game_images = [rock, paper, scissors]
print(game_images[input])

print("Computer chose: \n")

print(game_images[random_bot])
if input == random_bot:
    print("It's a draw")
elif (input == 0 and random_bot == 2) or (input == 1 and random_bot == 0) or (input == 2 and random_bot == 1):
    print("You win!")
elif (input == 0 and random_bot == 1) or (input == 1 and random_bot == 2) or (input == 2 and random_bot == 0):
    print("You lose!")


