import random
import turtle

from turtle import Turtle, Screen

colors =['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet']
is_on_race=False

s = Screen()
s.setup(width=500, height=400)
user_input = s.textinput(title="What is your bet?", prompt="Which turtle will win the race? Enter a color:")

finish_line = Turtle()
finish_line.hideturtle()
finish_line.penup()
finish_line.goto(250, 200)
finish_line.right(90)
finish_line.pendown()
finish_line.forward(400)

turtle_object_list = list()
for color in colors:
    t=Turtle(shape='turtle')
    t.color(color)
    turtle_object_list.append(t)


# placing the turtle
# x coordinate will be same for all turtles and y coordinate will vary
y = [150, 100, 50, 0, -50, -100, -150]
for i in range(0, len(turtle_object_list)):
    turtle_object_list[i].penup()
    turtle_object_list[i].goto(x=-225, y=y[i])


if user_input:
    is_on_race = True

turtles_won = list()
while is_on_race:
    for i in range(0, len(turtle_object_list)):
        turtle_object_list[i].forward(random.randint(0,10))
        if int(turtle_object_list[i].xcor()) >= 250:
            turtles_won.append(turtle_object_list[i])
            break
    if turtles_won:
        is_on_race = False
winner_color = [t.pencolor() for t in turtles_won]
winner = ", ".join(winner_color)

if user_input in winner_color:
    print("You won the bet! ")
else:

    print(f'You lose, turtles with color/s {winner} won the race')
s.exitonclick()
