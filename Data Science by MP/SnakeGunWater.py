import random

def get_user_input():
    print("\n You have choices: snake, water, gun")
    choice = input("choose your choice: ").lower()
    while choice not in ['snake', 'water', 'gun']:
        choice = input("Enter valid choice: ").lower()
    return choice

def get_computer_input():
    return random.choice(['snake', 'water', 'gun'])

def determine_winner(user, computer):
    if user == computer:
        return "draw"
    elif((user == 'snake' and computer == 'water') or 
        (user == 'water' and computer == 'gun') or
        (user == 'gun' and computer == 'snake')):
        return "user"
    else:
        return "computer"
    
def play():
    print("Welcome to the game:: ")
    user_score = 0
    computer_score = 0
    round = int(input("How many rounds you want to play: "))
    for i in range(1, round+1):
        print(f"round {i}")
        user = get_user_input()
        computer = get_computer_input()
        print(f"user entered: {user}")
        print(f"computer entered {computer}")
        result = determine_winner(user, computer)
        if result == 'draw':
            print("game is drawn")
        elif result == 'user':
            print("user wins")
            user_score = user_score + 1
        else:
            print("computer wins")
            computer_score = computer_score + 1
        print(f" user score: {user_score} || computer score: {computer_score}")
        
    print("final score: ")
    if user_score > computer_score:
        print("user wins the game")
    elif user_score < computer_score:
        print("computer wins the game")
    else:
        print("game is drawn")



if __name__ == "__main__":
    play() 