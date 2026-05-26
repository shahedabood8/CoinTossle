import random

print("Welcome to the Coin Toss Game!")

# Choose the method to toss the coin
method = input("""choose the method to toss the coin:
1. Using random.random()
2. Using random.randint()
""")

choice =  input("enter your choice (1 or 2): ")

if choice == "1":
   
    # Using random.random()
    random_number = random.random()
    if random_number < 0.5:
        result = "Heads"
    else:
        result = "Tails"

elif choice == "2":
 
    # Using random.randint()
    random_number = random.randint(0, 1)
    if random_number == 0:
        result = "Heads"
    else:
        result = "Tails"



else:
    print("Invalid choice. Please choose 1 or 2.")
    exit()

user_guess = input("Enter your guess (Heads/Tails): ")

# Check if the user's guess matches the result
if result.lower() == user_guess.lower():
    print("You guessed it right!")
else:
    print("You guessed it wrong!")
print(f"The coin landed on: {result}")