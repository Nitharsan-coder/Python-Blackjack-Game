import random
cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
computer_choices=[]
your_choices=[]
play_game=input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
if play_game == 'y':
    for i in range(2):
        mine=random.choice(cards)
        your_choices.append(mine)
        computer=random.choice(cards)
        computer_choices.append(computer)
    if(sum(your_choices)>21 and 11 in your_choices):    
        position=your_choices.index(11)
        your_choices[position]=1
    if(sum(computer_choices)>21 and 11 in computer_choices):
        position=computer_choices.index(11)
        computer_choices[position]=1
    while(sum(computer_choices)<17):
        computer=random.choice(cards)
        computer_choices.append(computer)
        if(sum(computer_choices)>21 and 11 in computer_choices):
            position=computer_choices.index(11)
            computer_choices[position]=1
    print(f"Your cards: {your_choices}, current score: {sum(your_choices)}")
    print(f"Computer's first card: {computer_choices[0]}")
    another_card=input("Type 'y' to get another card, type 'n' to pass: ")   
    while another_card == 'y':
        mine=random.choice(cards)
        your_choices.append(mine)
        if(sum(your_choices)<=21):
            print(f"Your cards: {your_choices}, current score: {sum(your_choices)}")
            print(f"Computer's first card: {computer_choices[0]}")
            another_card=input("Type 'y' to get another card, type 'n' to pass: ")
        elif(sum(your_choices)>21 and 11 in your_choices):
            position=your_choices.index(11)
            your_choices[position]=1
            print(f"Your final hand: {your_choices}, current score: {sum(your_choices)}")
            print(f"Computer's first card: {computer_choices[0]}")
            another_card=input("Type 'y' to get another card, type 'n' to pass: ")
        else:
            print(f"Your final hand: {your_choices}, current score: {sum(your_choices)}")
            print(f"Computer's final hand: {computer_choices}, final score: {sum(computer_choices)}")
            print("You went over. You lose 😭")
            break
if(sum(your_choices)<=21):
    print(f"Your final hand: {your_choices}, current score: {sum(your_choices)}")
    print(f"Computer's final hand: {computer_choices}, final score: {sum(computer_choices)}")
    if(sum(your_choices)>sum(computer_choices) and sum(your_choices)<21):
        print("You win 😃")
    elif(sum(your_choices)<sum(computer_choices) and sum(computer_choices)<21):
        print("You lose 😭")
    elif(sum(computer_choices)>21 and sum(your_choices)<21):
        print("You win 😃")
    elif(sum(your_choices)==sum(computer_choices) and sum(your_choices)<21):
        print("Draw 🙃")
    elif(sum(your_choices)==21):
        print("You won a Blackjack! 😃")
    elif(sum(computer_choices)==21):
        print("You lose,Opponent has a Blackjack! 😭")
