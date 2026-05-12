print("Welcome to Python Adventure! 🐍")
name = input("What's your hero name? ")
print(f"\n{name}, you enter a dark cave. You see two paths: left or right.")

choice = input("Which way do you go? (left/right): ").lower()
if choice == "left":
    print("You find a treasure chest full of Python books! 📚")
elif choice == "right":
    print("A wild Python appears! You run away safely. 🐍")
else:
    print("You stand still forever... maybe Python will teach you patience! 😄")
