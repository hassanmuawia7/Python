# import colorgram
#
# rgb_color = []
# colors = colorgram.extract('image.jpg',32)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r,g,b)
#     rgb_color.append(new_color)
# print(rgb_color)
import turtle as t
import random
t.colormode(255)
image_color =[(202, 164, 110), (240, 245, 241), (236, 239, 243), (149, 75, 50), (222, 201, 136), (53, 93, 123), (170, 154, 41), (138, 31, 20), (134, 163, 184), (197, 92, 73), (47, 121, 86), (73, 43, 35), (145, 178, 149), (14, 98, 70), (232, 176, 165), (160, 142, 158), (54, 45, 50), (101, 75, 77), (183, 205, 171), (36, 60, 74), (19, 86, 89), (82, 148, 129), (147, 17, 19), (27, 68, 102), (12, 70, 64), (107, 127, 153), (176, 192, 208), (168, 99, 102), (66, 64, 60), (219, 178, 183)]

tim = t.Turtle()
tim.pu()
tim.speed(0)
tim.setheading(225)
tim.forward(300)
tim.setheading(0)


# row = 0
# for _ in range(10):
#     if row >0:
#         tim.left(90)
#         tim.forward(50)
#         tim.teleport(-212.13, -212.13 + (row * 50))
#         tim.setheading(0)
#     for dots in range(10):
#         tim.dot(20,random.choice(image_color))
#         if dots != 9:
#             tim.forward(50)
#     row +=1

num_of_dots =100
for dot_count in range(1, num_of_dots+1):
    tim.dot(20, random.choice(image_color))
    tim.forward(50)
    if dot_count % 10 ==0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)
tim.hideturtle()

screen = t.Screen()
screen.exitonclick()