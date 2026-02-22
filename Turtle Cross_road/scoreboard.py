from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.penup()
        self.color("black")
        self.goto(-290,260)
        self.update_scoreboard()

    def level_up(self):
        self.level += 1
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(arg=f"Level:{self.level}", move=False, align="Left", font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write(arg="Game Over!", move=False, align="center", font=FONT)
