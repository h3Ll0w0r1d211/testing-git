from turtle import *
from random import randint

from numpy import square
speed(100**100)
colors = ['red', 'blue', 'green', 'yellow', 'purple', 'orange']
rand = randint(100,200)
for i in range(rand):
    forward(i)
    right(rand%360)
    forward(i)
    color(colors[rand%6])
    square(rand)
done()