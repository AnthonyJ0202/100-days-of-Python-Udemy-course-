import random
import art
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
def player(hand):
    score = 0
    for i in hand:
        score += i
    return score
def computer(hand):
    add_val = hand[0]
    i = 0
    while add_val < 17:
        hand.append(random.choice(cards))
        i += 1
        add_val += hand[i]
    return hand
def blackjack():
    my_card = [random.choice(cards), random.choice(cards)]
    my_score = 0
    comp_hand = [random.choice(cards)]
    comp_final = []
    comp_score = 0
    hit = True
    while hit:
            my_score = player(my_card)
            comp_score = comp_hand[0]
            print(f"Your cards: {my_card}, current score {my_score}")
            print(f"Computer's first card: {comp_score}")
            if my_score >= 21 :
                break
            hit_no = input("Type 'y' to get another card, type 'n' to pass")
            if hit_no == 'y':
                my_card.append(random.choice(cards))
            elif hit_no == 'n':
                comp_final = computer(comp_hand)
                for i in comp_final:
                    comp_score += i
                hit = False

    print(f"Your final hand: {my_card}, final score: {my_score}")
    print(f"Computer's final hand: {comp_final}, final score: {comp_score}")

    if my_score == comp_score:
        print("Its a draw!")
    elif my_score > 21:
        print("You went over, you Lose.")
    elif my_score == 21:
        print("You have a BlackJack, You Win!")
    elif comp_score > 21:
        print("Computer went over, you win!")
    elif comp_score == 21:
        print("Computer have BlackJack, You Lose.")
    elif my_score > comp_score:
        print("You win!")
    elif my_score < comp_score:
        print("You lose")

def play_not():
    play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
    if play == "y":
        print(art.logo)
        blackjack()
        play_not()

    elif play == "n":
        return
play_not()