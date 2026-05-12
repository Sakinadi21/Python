import random

# Fun Python learning game: Guess the Python concept
concepts = {
    "loop": "Repeats a block of code multiple times",
    "list": "A collection of items in a particular order",
    "dict": "A collection of key-value pairs",
    "function": "Reusable block of code that performs a task",
    "class": "Blueprint for creating objects",
    "tuple": "Immutable collection of items",
    "set": "A collection of unique items"
}

def pick_random_concept():
    return random.choice(list(concepts.keys()))

print("Welcome to the Python Concept Guessing Game!")
print("Try to guess the Python concept based on the hint.\nType 'quit' to exit anytime.\n")

while True:
    concept = pick_random_concept()
    hint = concepts[concept]
    print(f"Hint: {hint}")
    
    guess = input("Your guess: ").lower()
    
    if guess == "quit":
        print("Thanks for playing! Keep learning Python!")
        break
    
    if guess == concept:
        print("Correct! 🎉 You know your Python!\n")
    else:
        print(f"Oops! The correct answer was '{concept}'. 😅\n")
