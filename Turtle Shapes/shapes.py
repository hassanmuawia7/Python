import turtle as t
from turtle import Screen
import random

tim = t.Turtle()
# for _ in range(15):
#     tim.forward(10)
#     tim.pu()
#     tim.forward(10)
#     tim.pd()
colors = ["red", "blue", "green", "yellow", "orange",
          "purple", "pink", "brown", "black", "gray",
          "cyan", "magenta", "gold", "violet", "indigo",
          "turquoise", "navy", "maroon", "lime", "coral"]

n_shape = 3
def draw_shapes(n_shape):
    angle = 360 / n_shape
    for _ in range(n_shape):
        tim.forward(50)
        tim.right(angle)

for shape_side_n in range(3,11):
    tim.color(random.choice(colors))
    draw_shapes(shape_side_n)

screen = Screen()
screen.exitonclick()