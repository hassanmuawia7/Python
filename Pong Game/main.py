from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.title("Pong")
screen.setup(800,600)
screen.tracer(0)

l_paddle = Paddle((-350,0))
r_paddle = Paddle((350,0))

screen.listen()
screen.onkey(fun=r_paddle.go_up,key="Up" )
screen.onkey(fun=r_paddle.go_down,key="Down" )
screen.onkey(fun=l_paddle.go_up,key="w" )
screen.onkey(fun=l_paddle.go_down,key="s" )

ball = Ball()
scoreboard = Scoreboard()
game_is_on = True
while game_is_on:
    screen.update()
    ball.move()
    time.sleep(0.1)

    #Detect Collision with Wall
    if ball.ycor() > 290 or ball.ycor() < -290:
        ball.bounce_y()

    #Detect Collision with r_paddle
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or (ball.distance(l_paddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()

    #Detect ball misses the paddle
    if ball.xcor() >340:
        ball.reset_pos()
        scoreboard.l_point()
    elif ball.xcor() < -340:
        ball.reset_pos()
        scoreboard.r_point()




screen.exitonclick()