import turtle

import colorgram
from turtle import Turtle, Screen
import random

colors = colorgram.extract('image1.jpg', 30)

rgb_colors = []

for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    new_color = (r, g, b)
    rgb_colors.append(new_color)

print(rgb_colors)

t = Turtle()
t.speed("fastest")
turtle.colormode(255)
t.hideturtle()


t.setheading(225)
t.up()
t.forward(300)
t.setheading(0)

for _ in range(0, 10):
    new_home_x = t.xcor()
    new_home_y = t.ycor()
    for i in range(0, 10):
        t.color(random.choice(rgb_colors))
        t.dot(20)
        t.forward(50)

    t.goto(new_home_x, new_home_y)
    t.left(90)
    t.forward(50)
    t.right(90)

s = Screen()
s.exitonclick()