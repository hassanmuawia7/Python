from tkinter import *
import math
from plyer import notification   # for desktop notification
import winsound   # for sound alert (Windows)
import os, sys
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None
is_running = False

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global reps, timer, is_running
    if timer is not None:
        window.after_cancel(timer)
        timer = None
    is_running = False
    reps = 0

    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text="Timer", fg=GREEN)
    check_marks.config(text="")

    notification.notify(
        title="Pomodoro Reset",
        message="Timer has been reset successfully!",
        timeout=3
    )
    winsound.Beep(600, 200)



# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps, is_running
    if is_running:   # prevent multiple timers
        return
    is_running = True

    reps += 1
    if reps % 10 == 0:
        count_down(LONG_BREAK_MIN * 60)
        timer_label.config(text="Break", fg=RED)
        notification.notify(
            title="Long Break ☕",
            message="Take a 20-minute long break! You deserve it.",
            timeout=5
        )
        winsound.Beep(400, 800)

    elif reps % 2 == 0:
        count_down(SHORT_BREAK_MIN * 60)
        timer_label.config(text="Break", fg=PINK)
        notification.notify(
            title="Short Break 🧘",
            message="Take a short 5-minute break.",
            timeout=5
        )
        winsound.Beep(500, 600)

    elif reps in (1, 3, 5, 7, 9):
        count_down(WORK_MIN * 60)
        timer_label.config(text="Work", fg=GREEN)
        notification.notify(
            title="Work Session 💻",
            message="Focus time! 25-minute work session started.",
            timeout=5
        )
        winsound.Beep(700, 600)



# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global timer, is_running

    count_min = math.floor(count / 60)
    count_sec = count % 60
    canvas.itemconfig(timer_text, text=f"{count_min:02}:{count_sec:02}")

    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        is_running = False  # allow next timer cycle
        winsound.Beep(800, 300)
        start_timer()  # automatically start next phase

        marks = ""
        work_session = math.floor(reps / 2)
        for _ in range(work_session):
            marks += "✓"
        check_marks.config(text=marks)





def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.iconbitmap(resource_path("pomodoro.ico"))
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
image_file = PhotoImage(file=resource_path("tomato.png"))
canvas.create_image(100, 112, image=image_file)
timer_text = canvas.create_text(100, 130, text="00:00", font=(FONT_NAME, 25, "bold"), fill="white")
canvas.grid(column=1, row=1)

timer_label = Label(text="Timer", bg=YELLOW, fg=GREEN, font=(FONT_NAME, 50))
timer_label.grid(column=1, row=0)

start_button = Button(text="Start", highlightthickness=0, command=start_timer)
start_button.grid(column=0, row=2)

reset_button = Button(text="Reset", highlightthickness=0, command=reset_timer)
reset_button.grid(column=2, row=2)

check_marks = Label(fg=GREEN, bg=YELLOW)
check_marks.grid(column=1, row=3)

window.mainloop()
