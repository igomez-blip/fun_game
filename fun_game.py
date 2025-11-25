# By submitting this assignment, I agree to the following:
# "Aggies do not lie, cheat, or steal, or tolerate those who do."
# "I have not given or received any unauthorized aid on this assignment."
#
# Names: Imanol Gomez, Donovan Johnson, Peter Pham, Davis Faggard
# Section: 480
# Assignment: fun_game.py
# Date: 11/21/25

# Utilize basic coding elements taught in this class including if-elif-else statements, loops, dictionaries, functions (with docstrings), try-except statements, and comments
# Use file input/output for something
# Create a nice-looking user interface (consider using turtle graphics, tkinter, or pygame)
# Create a complete, fully functional, high quality gaming experience
# Incorporate at least one thing beyond what is covered in the course (learn something new)
# Be creative and have fun!


import pygame
from pygame.locals import *
import sys
import random

pygame.init()

full_deck = ['0', '1', '2', '2', '3', '3', '3', '4', '4', '4', '4', '5', '5', '5', '5', '5', '6', '6', '6', '6', '6', '6',
             '7', '7', '7', '7', '7', '7', '7', '8', '8', '8', '8', '8', '8', '8', '8', '9', '9', '9', '9', '9', '9', '9', '9', '9',
             '10', '10', '10', '10', '10', '10', '10', '10', '10', '10', '11', '11', '11', '11', '11', '11', '11', '11', '11', '11', '11',
             '12', '12', '12', '12', '12', '12', '12', '12', '12', '12', '12', '12', '+2', '+4', '+6', '+8', '+10', 'x2', 'freeze', 'freeze', 'freeze',
             'flip three', 'flip three', 'flip three', 'second chance', 'second chance', 'second chance']

player_hands = {'player1': [], 'player2': [], 'player3': [], 'player4': []}
player_scores = {'player1': 0, 'player2': 0, 'player3': 0, 'player4': 0}
player_potential = {'player1': 0, 'player2': 0, 'player3': 0, 'player4': 0} # how many points a players' hand is currently worth

def shuffle(full_deck):
    current_deck = full_deck
    random.shuffle(current_deck)

    return current_deck

def hit(player, player_hands, current_deck):
    player_hands[player].append(current_deck[0]) # adds top card from the current deck to players' hand

    current_deck.pop(0) # pops the card taken
    return (player_hands[player][-1]) # returns the card that was taken

def check_hand(player_hands, player_potential, player):
    for card in player_hands[player]: # check if player drew a duplicate card
        if player_hands[player].count(card) > 1:
            #bust()
            return
            
    if player_hands[player][-1] == '+2':
        player_potential[player] += 2
    elif player_hands[player][-1] == '+4':
        player_potential[player] += 4
    elif player_hands[player][-1] == '+6':
        player_potential[player] += 6
    elif player_hands[player][-1] == '+8':
        player_potential[player] += 8
    elif player_hands[player][-1] == '+10':
        player_potential[player] += 10
    #elif player_hands[player][-1] == 'x2':
        
    #elif player_hands[player][-1] == 'freeze':

    #elif player_hands[player][-1] == 'flip three':

    #elif player_hands[player][-1] == 'second chance':

    #elif player_hands[player][-1] == '1':
        #player_potential[player] += 1

# game loop
while True:
    game_window = pygame.display.set_mode((1360,760))

    fps = pygame.time.Clock()
    fps.tick(60)

    card = pygame.Rect((20,50),(680,380))

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()