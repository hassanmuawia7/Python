import turtle as t
import random
from turtle import Screen

tim = t.Turtle()

def random_color():
    r = random.randint(0,255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r,g,b)
    return color

t.colormode(255)
tim.speed(0)
def spirograph(rotate):
    for _ in range(int(360/rotate)):
        tim.color(random_color())
        tim.circle(100)
        current_heading = tim.heading()
        tim.setheading(current_heading+rotate)

spirograph(6)

screen=Screen()
screen.exitonclick()