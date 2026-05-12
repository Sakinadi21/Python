import random

target = random.randint(1, 100)

while True:
    user_input = input("Guess the target (or type QUIT to exit): ")
    
    if user_input.upper() == "QUIT":
        break
    
    # Convert input to integer after checking for QUIT
    try:
        userChoice = int(user_input)
    except ValueError:
        print("Please enter a valid number or QUIT to exit.")
        continue
    
    if userChoice == target:
        print("Success: Correct Guess!")
        break
    elif userChoice < target:
        print("Your number was too small. Take a bigger guess.")
    else:
        print("Your number is too big. Take a smaller guess.")

print("------GAME OVER------")
