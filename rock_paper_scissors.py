import random

print("Welcome to Rock, Paper, Scissors!, Let's play!\\n")

def get_player_choice():
    """Prompt the player for their choice and validate input."""
    valid_choices = ["rock", "paper", "scissors"]
    
    while True:
        player_input = input("Enter your choice (rock, paper, or scissors): ").strip()
        
        # Normalize input: lowercase and remove extra spaces
        normalized = player_input.lower()
        
        if normalized in valid_choices:
            return normalized
        else:
            print(f'"{player_input}" is not a valid choice. Please choose rock, paper, or scissors.\\n')


def get_computer_choice():
    """Generate a random choice for the computer."""
    return random.choice(["rock", "paper", "scissors"])


def determine_winner(player, computer):
    """
    Evaluate the winner based on standard Rock, Paper, Scissors rules.
    Returns: "player", "computer", or "tie"
    """
    if player == computer:
        return "tie"
    
    # Winning combinations for the player
    winning_combos = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }
    
    if winning_combos[player] == computer:
        return "player"
    else:
        return "computer"


def display_result(player, computer, winner):
    """Display both choices and declare the winner of the round."""
    print(f"\\nYou chose: {player.capitalize()}")
    print(f"Computer chose: {computer.capitalize()}")
    
    if winner == "tie":
        print("Result: It's a tie!")
    elif winner == "player":
        print("Result: You win! 🎉")
    else:
        print("Result: Computer wins! 💻")


def play_round():
    """Play a single round of Rock, Paper, Scissors."""
    player_choice = get_player_choice()
    computer_choice = get_computer_choice()
    winner = determine_winner(player_choice, computer_choice)
    display_result(player_choice, computer_choice, winner)
    return winner


def main():
    """Main game loop with score tracking."""
    print("=" * 40)
    print("   ROCK, PAPER, SCISSORS")
    print("=" * 40)
    print("Rules: Rock crushes Scissors | Scissors cuts Paper | Paper covers Rock\\n")
    
    scores = {"player": 0, "computer": 0, "ties": 0}
    
    while True:
        winner = play_round()
        
        # Update scores
        if winner == "player":
            scores["player"] += 1
        elif winner == "computer":
            scores["computer"] += 1
        else:
            scores["ties"] += 1
        
        # Display running score
        print(f"\\nScore — You: {scores['player']} | Computer: {scores['computer']} | Ties: {scores['ties']}")
        
        # Ask to play again
        again = input("\\nPlay again? (yes/no): ").strip().lower()
        if again not in ["yes", "y"]:
            print("\\nThanks for playing! Final score:")
            print(f"You: {scores['player']} | Computer: {scores['computer']} | Ties: {scores['ties']}")
            print("Goodbye! 👋")
            break
        print("-" * 40)


if __name__ == "__main__":
    main()