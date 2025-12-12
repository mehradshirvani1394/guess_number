import random

def start_game():
    print("Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 100. Can you guess it?")
    
    # Random number between 1 and 100
    number_to_guess = random.randint(1, 100)
    
    attempts = 0
    
    while True:
        try:
            # Ask user for their guess
            guess = int(input("Enter your guess: "))
            attempts += 1
            
            # Check if the guess is too high, too low, or correct
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number {number_to_guess} in {attempts} attempts.")
                break
        except ValueError:
            print("Oops! Please enter a valid number.")
            
if __name__ == "__main__":
    start_game()
    # end