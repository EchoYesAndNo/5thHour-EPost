#Name: Echo Post
#Class: 5th Hour
#Assignment: SC4
import random
#You have been transferred to a new team working on a mobile game that allows you to dress up a
#model and rate other models in a "Project Runway" style competition.

#They want to start prototyping the rating system and are asking you to make it.
#This prototype needs to allow the user to input the number of players, let each player rate
#a single model from 1 to 5, and then give the average score of all of the ratings.
empty = 0
player_amount = int(input("Put the amount of players: "))

m = "model"

for i in range(player_amount -1):
    e = int(input("Put the number of stars from 1 to 5"))
    empty += e

av = empty / (player_amount - 1)
print(av)