from art import logo
from random import randint

easy_mode = 10
hard_mode = 5

def choose_difficulty():
    difficulty: str = input("Choose a difficulty. Type 'easy' or 'hard'.\n")
    if difficulty == "easy":
        return easy_mode
    elif difficulty == "hard":
        return hard_mode
    else:
        print("Sorry, you have to choose a difficulty.")
        return difficulty



def guess_number(turns):
    answer = randint(1, 100)

    while turns > 0:
        print(f"Your have {turns} turns to guess the number.\n")
        guess = int(input("Make a guess: "))

        #while guess != answer:
        if guess > answer:
            print("Your guess is too high.")
            turns -= 1
        elif guess < answer:
            print("Your guess is too low.")
            turns -= 1
        else:
            print(f"You got it! The answer was {answer}")
            return

    print(f"You have run out of guesses, the answer was {answer}.")




def guessing_game():
    print(logo)
    print("Welcome to the Number Guessing Game")
    print("I am thinking of a number between 1 and 100")
    turns = choose_difficulty()
    guess_number(turns)


guessing_game()