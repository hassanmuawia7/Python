import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. State Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
data["state_lower"] = data["state"].str.lower()
guessed_states = []
list_of_states = data.state.to_list()

while len(guessed_states) < 50 :
    user_input = turtle.textinput(title=f"{len(guessed_states)}/50 Correct States",prompt="What's the another State?").lower()
    if user_input == "exit":
        missing_states = [new_item for state in list_of_states if state.lower() not in guessed_states]
        file = pandas.DataFrame(missing_states)
        file.to_csv("want_to_realise.csv")
        break

    if (data["state_lower"] == user_input).any() and user_input not in guessed_states :
        guessed_states.append(user_input)
        state_guess = data[data["state_lower"] == user_input]
        text = turtle.Turtle()
        text.hideturtle()
        text.penup()
        text.goto(int(state_guess.x), int(state_guess.y))
        text.write(user_input,move=False , align="center",font=("Arial",8,"normal"))

