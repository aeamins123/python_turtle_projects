import turtle
from turtle import Turtle, Screen
import random

t = Turtle()
turtle.colormode(255)
t.speed("fastest")
t.pensize(1)
for _ in range(0,72):
    t.color((random.randint(0,255), random.randint(0,255), random.randint(0,255)))
    t.circle(120)
    t.left(5)



s = Screen()
s.exitonclick()
