import random

wins = 0
losses = 0
ties = 0
options = ["Rock", "Paper", "Scissors"]

print("--- Rock Paper Scissors Arena ---")

while True:
    print(f"\nStats - Wins: {wins} | Losses: {losses} | Ties: {ties}")
    user = input("Choose Rock, Paper, Scissors (or 'quit' to exit): ").capitalize()
    
    if user == "Quit":
        print("Thanks for playing!")
        break
    if user not in options:
        print("Invalid choice. Try again.")
        continue
        
    bot = random.choice(options)
    print(f"Bot chose: {bot}")
    
    if user == bot:
        print("It's a Tie! 🤝")
        ties += 1
    elif (user == "Rock" and bot == "Scissors") or \
         (user == "Paper" and bot == "Rock") or \
         (user == "Scissors" and bot == "Paper"):
        print("You Win! 🎉")
        wins += 1
    else:
        print("You Lose! 💀")
        losses += 1