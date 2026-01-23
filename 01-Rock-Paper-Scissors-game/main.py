import random
'''
1 for rock
2 for paper
3 for scissors
'''
import random

youDict = {"r": 1, "p": 2, "s": 3}
reverseDict = {1: "rock", 2: "paper", 3: "scissors"}

while True:
    computer = random.choice([1, 2, 3])

    you = input("Please enter your choice (r/p/s): ").lower()
    if you not in youDict:
        print("Invalid choice! Enter r, p, or s.")
        continue

    y = youDict[you]

    print(f"\nYou chose: {reverseDict[y]}")
    print(f"Computer chose: {reverseDict[computer]}")

    
    if y == computer:
        print("It is a draw!")
        
    elif (y == 1 and computer == 2) or (y == 2 and computer == 3) or (y == 3 and computer == 1):
        print("You lose!")
    else:
        print("You win!")

    while True:
        choice = input("Do you want to continue (y/n): ").lower()
        if choice == "y":
            break
        elif choice == "n":
            print("Exiting program!")
            exit()
        else:
            print("Invalid choice! Enter y or n.")
            
