'''
  Isaac Nee
  Project 4
  Friday May 31st
'''
import random
from collections import defaultdict

#Hangman class
class Hangman:

    #init function
    def __init__(self, word_length, num_guesses, word_list):
        self.word_length = word_length
        self.num_guesses = num_guesses
        self.word_list = word_list
        self.possible_words = self.word_list[self.word_length]
        self.guessed_letters = set()
        self.current_display = ['_'] * self.word_length
        self.mode = "malicious"  
        self.secret_word = random.choice(self.possible_words)

    #Hashcode function
    #It generates a hashcode for a word based on the current guessed letters.
    def hashcode(self, word):
        return ''.join([char if char in self.guessed_letters else '_' for char in word])

    #This function is the guess a letter function
    #It sees what letter is guessed
    def guess_letter(self, letter):
        if letter in self.guessed_letters:
            print(f"You've already guessed the letter {letter}.")
            return

        self.guessed_letters.add(letter)

        #seeing if it is in malious mode
        if self.mode == "malicious":
            pattern_groups = defaultdict(list)
            for word in self.possible_words:
                pattern = self.hashcode(word)
                pattern_groups[pattern].append(word)

            # Choose the pattern with the most words
            largest_pattern = max(pattern_groups, key=lambda p: len(pattern_groups[p]))
            self.possible_words = pattern_groups[largest_pattern]
            self.current_display = list(largest_pattern)
            
            if len(self.possible_words) == 1:
                self.secret_word = self.possible_words[0]
                self.mode = "regular"

            if letter not in largest_pattern:
                self.num_guesses -= 1
        
        #This is the regular, not malious part
        else: 
            if letter in self.secret_word:
                for idx, char in enumerate(self.secret_word):
                    if char == letter:
                        self.current_display[idx] = letter
            else:
                self.num_guesses -= 1
    
    #Switching the mode when asked
    def switch_mode(self):
        if self.mode == "malicious":
            self.mode = "regular"
        else:
            self.mode = "malicious"

    #Desplaying the current state of the word
    def display_word(self):
        print('Current word:', ' '.join(self.current_display))

    #Seeing if the user won
    def is_won(self):
        return '_' not in self.current_display

    #Seeing if the user lost
    def is_lost(self):
        return self.num_guesses <= 0

#Generating a random word
def generate_word(file_path):
    word_dict = {}
    with open(file_path, 'r') as file:
        for word in file:
            word = word.strip().lower()
            length = len(word)
            if length not in word_dict:
                word_dict[length] = []
            word_dict[length].append(word)
    return word_dict

#Playing hangman game funciton
def play_hangman():

    #Getting a word
    word_list = generate_word('Dictionary.txt')

    #While loop to go through whole project
    while True:
        try:
            word_length = int(input("Enter the word length: "))
            num_guesses = int(input("Enter the number of guesses allowed: "))
        except ValueError:
            print("\nPlease enter valid numbers for word length and number of guesses.")
            continue
        
        #Error code
        if word_length not in word_list:
            print(f"No words of length {word_length} found in the dictionary.")
            continue

        #Creating a hangman game
        game = Hangman(word_length, num_guesses, word_list)

        #While the game has not been won or while it has not been lost
        while not game.is_won() and not game.is_lost():
            game.display_word()
            print(f"Remaining guesses: {game.num_guesses}")

            #Switching game modes or guessing a letter
            guess = input("Guess a letter (or type 'switch' to change mode): ").lower()

            #Switching Game modes
            if guess == "switch":
                game.switch_mode()
                print(f"Switched to {game.mode} mode.")
                continue
            
            #Error code
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single valid letter.")
                continue
            
            #Guessing a letter
            game.guess_letter(guess)
        
        #Seeing if the game is won or if the game is lost
        if game.is_won():
            print(f"\nCongratulations! You've guessed the word: {''.join(game.current_display)}")
        else:
            print(f"\nGame over! The word was: {game.secret_word}")
        
        #Seeing if they want to replay the game
        replay = input("Do you want to play again? (yes/no): ").lower()
        if replay != 'yes':
            break

#Main function
if __name__ == "__main__":
    play_hangman()