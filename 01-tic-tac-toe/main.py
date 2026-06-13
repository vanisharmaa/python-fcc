## Importing a library
import random

def get_choices():
    player_choice = input("Enter a choice - rock, paper, scissors: ")
    options = ["rock", "paper", "scissors"]
    if player_choice not in options:
        return "Please enter a valid option"
    computer_choice = random.choice(options)
    choices = { "player": player_choice, "computer": computer_choice }

    return choices

def check_win(player, computer): 
    print(f"You chose: {player}, computer chose: {computer}")
    if player == computer: 
        return "It's a tie!"
    elif player == "rock":
        if computer == "scissors":
            return "Rock smashes scissors, you win!"
        else: 
            return "Paper covers rock, you lose :("
    elif player == "paper":
        if computer == "rock":
            return "Paper covers rock, you win!"
        else:
            return "Scissors cut paper, you lose :("
    else:
        if computer == "paper":
            return "Scissors cut paper, you win!"
        else:
            return "Paper covers rock, you lose :("    

choices = get_choices()
print(choices)
if choices != "Please enter a valid option":
    winner = check_win(choices["player"], choices["computer"])
    print(winner)

    
## f-string
# age = 24
# print(f"Vani is {age} years old")

## If-else
# if 2 > 5:
#     print(2)
# elif 2 == 5:
#   print("umm")
# else:
#     print(5);

## List
# food = ["pizza", "burger", "rajma-rice"]
# dinner = random.choice(food)
# print(dinner);

## Dictionary
# dict = { "name": "Vani", "age": 24, choices: choices } # Both key and value can be variables
# print(dict)

## Function
# def greeting():
#     return "Hi"

## Variable
# response = greeting()
# print(response)