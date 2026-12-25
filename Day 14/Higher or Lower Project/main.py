import random
from art import logo, vs
from game_data import data

def game_format(account):
    account_name = account['name']
    account_description = account['description']
    account_country = account['country']
    return f"{account_name} is a {account_description} from {account_country}"

def guess(user_guess, a_followers, b_followers):
    user_guess = user_guess.lower(input("Who has more followers? A or B: "))
    while user_guess == 'a':
