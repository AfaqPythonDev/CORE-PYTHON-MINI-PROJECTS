import random

print("🎮 Welcome to the Number Guessing Game!")
print("\nChoose Difficulty Level:")
print("1. Easy   (1–50)")
print("2. Medium (1–100)")
print("3. Hard   (1–500)")

choice = int(input("Enter your choice (1/2/3): "))

if choice == 1:
    max_num = 50
elif choice == 2:
    max_num = 100
elif choice == 3:
    max_num = 500
else:
    print("Invalid choice! Defaulting to Medium level.")
    max_num = 100

computer = random.randint(1, max_num)
attempts = 0

print(f"\nI have chosen a number between 1 and {max_num}. Try to guess it!")

while True:
    player = int(input("Enter your guess: "))
    attempts += 1

    if player > computer:
        print("🔽 Lower number please!")

    elif player < computer:
        print("🔼 Higher number please!")

    else:
        print("\n🎉 Correct guess!")
        print(f"Computer Number: {computer}")
        print(f"Your Guess: {player}")
        print(f"Total Attempts: {attempts}")
        break
