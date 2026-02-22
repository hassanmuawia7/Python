BACKGROUND_COLOR = "#B1DDC6"

from tkinter import *
import pandas
import random

try:
    data = pandas.read_csv("./data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("./data/french_words.csv")
    data_dict =data.to_dict(orient="records")
else:
    data_dict = data.to_dict(orient="records")
current_card = {}

def is_known():
    data_dict.remove(current_card)
    data = pandas.DataFrame(data_dict)
    data.to_csv("./data/words_to_learn.csv", index=False)
    next_card()


def flip_card():
    global current_card
    canva.itemconfig(card_side, image=image_back)
    canva.itemconfig(canva_title, text="English", fill="white")
    canva.itemconfig(canva_word, text=current_card["English"], fill="white")


def next_card():
    global current_card ,flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(data_dict)
    canva.itemconfig(canva_title, text="French",fill="black")
    canva.itemconfig(canva_word, text=current_card["French"],fill="black")
    canva.itemconfig(card_side,image=image_front)
    flip_timer = window.after(ms=3000, func=flip_card)

window = Tk()
window.title("Flashy")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

flip_timer = window.after(ms=3000,func=flip_card)

canva = Canvas(height=526, width=800, bg=BACKGROUND_COLOR, highlightthickness=0)
image_front=PhotoImage(file=".\images\card_front.png")
image_back= PhotoImage(file=".\images\card_back.png")
card_side = canva.create_image(400, 263, image=image_front)
canva_title = canva.create_text(400, 150, text="", font=("Ariel", 40, "italic"))
canva_word = canva.create_text(400, 263, text="", font=("Ariel", 40, "bold"))
canva.grid(column=0, row=0, columnspan=2)

image_tick = PhotoImage(file="images/right.png")
known_button = Button(image=image_tick, highlightthickness=0, command=is_known)
known_button.grid(column=1, row=1)

image_cross = PhotoImage(file="images/wrong.png")
unknown_button = Button(image=image_cross, highlightthickness=0,command=next_card)
unknown_button.grid(column=0, row=1)

next_card()
window.mainloop()
