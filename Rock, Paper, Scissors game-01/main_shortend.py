import random
'''
1 for rock
2 for paper
3 for scissors
'''
computer = random.choice([1, 3, 2])
you = str(input("Please enter your choice: "))

youDict = {"r": 1, "p": 2, "s": 3}
reverseDict = {1: "rock", 2: "paper", 3: "scissors"}

y = youDict[you]

print(f"You choose: {reverseDict[y]} \nComputer choose: {reverseDict[computer]}")

if (y == computer):
    print("It is a draw!")
else:
    if ((y - computer) == -1 or (y - computer == 2)):
        print("You lose!")
    else:
        print("You win!")
        

'''    
    if (y == 1 and computer == 2): (y - computer) = -1
        print("You lose!")
    elif(y == 2 and computer == 1): (y - computer) = 1
        print("You win!")
    elif(y == 1 and computer == 3): (y - computer) = -2
        print("you win!") 
    elif(y == 3 and computer == 1): (y - computer) = 2
        print("You lose!")
    elif(y == 3 and computer == 2): (y - computer) = 1
        print("You win!") 
    elif(y == 2 and computer == 3): (y - computer) = -1
        print("You lose!")
    else:
        print("Something went wrong!")
'''