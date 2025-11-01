import turtle
from turtle import Turtle, Screen
import random

turtle.colormode(255)

t = Turtle()
steps = 10
t.pensize(12)
def forward():
    t.setheading(0)
    t.forward(steps)

def up():
    t.setheading(90)
    t.forward(steps)

def down():
    t.setheading(270)
    t.forward(steps)

def backward():
    t.setheading(180)
    t.backward(steps)

movements = {'forward':forward, 'backward':backward, 'up':up, 'down':down}
for _ in range(0, 100):
    t.speed("fastest")
    t.color(random.randint(0,255), random.randint(0,255),random.randint(0,255))
    random_key = random.choice(list(movements.keys()))
    movements[random_key]()



s = Screen()
s.exitonclick()