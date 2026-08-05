# TODO
# Add a JSON file to store lists of words (Learn later on)
# Need a function that is dedicated to each input type

import random # Pick a random word
import time

easy_word = ["apple", "banana", "camel", "desktop", "donkey", 
    "eagle", "ferret", "guitar", "jacket", "kitten", 
    "monkey", "orange", "pizza", "rabbit", "zebra"]

medium_word = ["astronaut", "blizzard", "circuit", "computer", "galaxy", 
    "hardware", "horizon", "jungle", "network", "oxygen", 
    "puzzling", "sapphire", "subway", "vortex", "wizard"]

hard_word = ["awkward", "bagpipes", "crypt", "dwarf", "electricity", 
    "engineering", "frizzled", "gossip", "hangman", "hyphen", 
    "imagination", "ivory", "jinx", "luxury", "mystify", 
    "pharaoh", "quiz", "rhythm", "transistor", "xerox"]

def pick_difficulty(): # Pick a difficulty
    print("Welcome to Hangman")
    time.sleep(2)
    while True:
        difficulty = input("Select a difficulty (Easy/Medium/Hard): ").title()
        if difficulty == "Easy" or difficulty == "Medium" or difficulty == "Hard":
            return difficulty
        else:
            print("Invalid")
            continue

def random_word(user_difficulty):
    # Assign secret_word based on user's difficulty
    secret_word = ""
    if user_difficulty == "Easy":
        secret_word = random.choice(easy_word)
    elif user_difficulty == "Medium":
        secret_word = random.choice(medium_word)
    else:
        secret_word = random.choice(hard_word)
    return secret_word

def main_gameplay(word):
    # Main gameplay
    progress = list("_" * len(word)) # Format the string at the start of the round
    lives = 5
    word_guessed = set()
    while lives > 0: # 5 lives
        print(" ".join(progress))
        print(f"{lives} attempts")
        word_guess = input("Input: ").lower()

        if len(word_guess) == len(word): # If the user guessed the word
            if word_guess == word:
                progress = list(word_guess)
                return list(progress)
            else:
                lives -= 1
                print(f"{word_guess} is not a correct word")
                print(f"Attempts: {lives}")

        elif len(word) != len(word_guess) and len(word_guess) != 1:
            print(f"Please guess a character or a {len(word)}-letter word")

        elif word_guess in word_guessed:
            print(f"{word_guess} has been guessed already")
            time.sleep(2)

        elif word_guess not in word:
            lives -= 1
            word_guessed.add(word_guess)
            print(f"Incorrect! {word_guess} is not correct.")
            time.sleep(2)
            print(f"Attempts: {lives}") # Print out the attempts they had left

        elif word_guess in word:
            for i, char in enumerate(word): # Loop to see more occurences of the word_guess
                if char == word_guess:
                    progress[i] = word_guess # Replace the "_" with a guessed letter
                    word_guessed.add(word_guess)
            print(" ".join(progress))
            time.sleep(2)
            print(f"{word_guess} is found. Congrats!!!")

        if "_" not in progress:
            return progress # Breaks the loop when the word was found
        
    return progress

def check_win(status, word):
    if "_" in status:
        print(f"You lose, the word is {word}")
    else:
        print(f"You win, you guesed {word}")
    
def main(): # Connect everything
    difficulty = pick_difficulty()
    word = random_word(difficulty)
    results = main_gameplay(word)
    win = check_win(results, word)
    return win
    
main()
# Not done btw