import random

# 1. Setup
secret_number = random.randint(1, 10)
guesses = []  # Our list to track attempts
player = {"name": "User", "score": 0}  # Our dictionary

print("I'm thinking of a number between 1 and 10.")

# 2. The Game Loop
while True:
    guess = int(input("Enter your guess: "))
    guesses.append(guess) # Add to list (like your lst.append)
    
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("You got it!")
        break # Stop the loop

# 3. Final Results using your logic
player["score"] = len(guesses) # Update dictionary (like your my_dict['age'] = 27)
guesses.sort() # Sort the list (like your lst.sort())

print(f"\nResults for {player['name']}:")
print(f"Total Guesses: {player['score']}")
print(f"Your guesses in order: {guesses}")