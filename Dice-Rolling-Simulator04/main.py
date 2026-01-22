import random

print("===Dice Rolling Game===")

while True:
    dice = random.randint(1, 6)
    print(f"You rolled: {dice}")

    while True:
        choice = input("Do you want to roll again? (y/n): ").lower()

        if choice == "y":
            break   
        elif choice == "n":
            print("Exiting the program!")
            exit()  
        else:
            print("Invalid choice! Please enter y or n.")
