import turtle as t
from turtle import Screen
import random

tom = t.Turtle()
tom.pensize(15)
tom.speed(0)
t.colormode(255)


direction= [0,90,180,270]
# colors = ["red", "blue", "green", "yellow", "orange",
#           "purple", "pink", "brown", "black", "gray",
#           "cyan", "magenta", "gold", "violet", "indigo",
#           "turquoise", "navy", "maroon", "lime", "coral"]

# for _ in range(500):
#     tom.forward(20)
#     tom.color(random.choice(colors))
#     angle = random.choice(direction)
#     random.choice([tom.right, tom.left])(angle)

def random_color():
    r = random.randint(0,255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r,g,b)
    return color

for _ in range(500):
    tom.color(random_color())
    tom.forward(20)
    tom.setheading(random.choice(direction))

screen =  Screen()
screen.exitonclick()