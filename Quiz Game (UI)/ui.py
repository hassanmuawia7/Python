from tkinter import *
from quiz_brain import QuizBrain
THEME_COLOR = "#375362"

class QuizzInterface:
    def __init__(self,quiz1 : QuizBrain):
        self.answer:bool
        self.quiz = quiz1
        self.window = Tk()
        self.window.title("Quizz")
        self.window.config(bg=THEME_COLOR,padx=20,pady=20)

        self.score_label = Label(text="Score: 0",bg=THEME_COLOR,fg="white",font=("Arial",16,"normal"))
        self.score_label.grid(row=0,column=1,pady=(20,0))
        self.canvas = Canvas(width=300,height=250,bg="white")
        self.question_text = self.canvas.create_text(150,125,text="Question",fill=THEME_COLOR,font=("Arial",20,"italic"),width=280)
        self.canvas.grid(row=1,column=0,columnspan=2,pady=40)

        image_wrong  = PhotoImage(file="./images/false.png")
        self.wrong_button = Button(image=image_wrong,highlightthickness=0,command=self.wrong_ans)
        self.wrong_button.grid(row=2,column=0)
        image_right = PhotoImage(file="./images/true.png")
        self.right_button = Button(image=image_right,highlightthickness=0,command=self.correct_ans)
        self.right_button.grid(row=2, column=1)

        self.call_next_question()

        self.window.mainloop()

    def call_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score_label.config(text=f"Score: {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text,text=q_text)
        else:
            self.canvas.itemconfig(self.question_text, text=f"You've completed the quiz!\nYour final score was: {self.quiz.score}/{self.quiz.question_number}")
            self.right_button.config(state="disabled")
            self.wrong_button.config(state="disabled")
    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.canvas.after(1000,func=self.call_next_question)


    def correct_ans(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)

    def wrong_ans(self):
        is_right= self.quiz.check_answer("False")
        self.give_feedback(is_right)
