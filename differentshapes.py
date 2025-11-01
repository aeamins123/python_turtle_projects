import turtle
from turtle import Turtle, Screen
import random

t = Turtle()
turtle.colormode(255)

def motion(angle):
    t.forward(100)
    t.right(angle)


for side in range(3,11):
    t.color(random.randint(0,255), random.randint(0, 255), random.randint(0,255))
    temp = side
    while temp > 0:
        motion(360/side)
        temp-=1


screen = Screen()
screen.exitonclick()