from turtle import Turtle, Screen

t = Turtle()
t.down()

def forwards():
    t.forward(20)

def backwards():
    t.left(180)

def counter_clockwise():
    t.left(20)

def clockwise():
    t.right(20)

def clear_screen():
    t.reset()

s = Screen()
s.listen()
s.onkey(key='w', fun=forwards)
s.onkey(key='s', fun=backwards)
s.onkey(key='a', fun=counter_clockwise)
s.onkey(key='d', fun=clockwise)
s.onkey(key='c', fun=clear_screen)
s.exitonclick()