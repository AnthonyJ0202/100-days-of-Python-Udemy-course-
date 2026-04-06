import game_data
import art
import random

def compare(people):
    person_1 = people[random.randint(0, len(people) - 1)]
    person_2 = people[random.randint(0, len(people) - 1)]
    print(f"Compare A: {person_1['name']}, a {person_1['description']}, from {person_1['country']}")
    print(art.vs)
    print(f"Against B: {person_2['name']}, a {person_2['description']}, from {person_2['country']}")
    return person_1['follower_count'] - person_2['follower_count']
def score(whatever):
    a_b = input("Who has more followers? Type 'A' or 'B': ")
    if a_b == 'A' and whatever > 0:
        return False
    elif a_b == 'B' and whatever < 0:
        return False
    else:
        return True
game_over = False
point = -1
while not game_over:
    point += 1
    print("\n" * 25)
    print(art.logo)
    if point > 0:
        print(f"You're right! Current score: {point}.")
    higher = compare(game_data.data)
    game_over = score(higher)

print(f"Sorry that's wrong. Final score: {point}")
