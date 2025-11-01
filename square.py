import turtle


my_turtle = turtle.Turtle()
my_turtle.shape("turtle")
screen = turtle.Screen()
for i in range(0, 4):
    my_turtle.forward(100)
    my_turtle.left(90)

screen.exitonclick()
