import turtle

t = turtle.Turtle()

for _ in range(0,25):
    t.forward(10)
    t.up()
    t.forward(10)
    t.down()

screen = turtle.Screen()
screen.exitonclick()