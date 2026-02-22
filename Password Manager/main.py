from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
# ------------------------------- FIND PASSWORD ---------------------------------- #
def find_password():
    website = website_entry.get()
    try:
        with open(file="data.json") as data_file:
            data = json.load(data_file)

    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No Data File Found.")

    else:
        if website in data:
            email = data[website]["Email"]
            password = data[website]["Password"]
            messagebox.showinfo(title=website,message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Error",message=f"No details for {website} exists.")
# ---------------------------- PASSWORD GENERATOR -------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
               'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(5, 6)
    nr_symbols = random.randint(2, 3)
    nr_numbers = random.randint(2, 3)


    password_letters =[random.choice(letters) for _ in range(nr_letters)]
    password_symbols =[random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers =[random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_numbers + password_symbols
    random.shuffle(password_list)

    password = "".join(password_list)
    pyperclip.copy(password)

    password_entry.delete(0,END)
    password_entry.insert(0,password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website:{
            "Email": email,
            "Password": password,
        }
    }
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops",message="Please make sure you haven't left any field empty!")
    else:
        is_ok = messagebox.askokcancel(title=website,message=f"These are the details entered:\nEmail: {email}"
                                                             f"\nPassword: {password}\nIs it ok to save?")
        if is_ok:
            try:
                with open(file="data.json", mode="r") as data_file:
                    # Read Old Data
                    data = json.load(data_file)
            except (FileNotFoundError,json.decoder.JSONDecodeError):
                with open(file="data.json", mode="w") as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:
                # Updating old Data with New data
                data.update(new_data)
                with open(file="data.json",mode="w") as data_file:
                    # Saving updated data
                    json.dump(data,data_file,indent=4)
            finally:
                    website_entry.delete(0,END)
                    password_entry.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #
window =Tk()
window.title("Password Manager")
window.config(padx=50,pady=50)


canvas = Canvas(width=220,height=200)
image_file = PhotoImage(file="logo.png")
canvas.create_image(75 , 90 ,image=image_file)
canvas.grid(row=0,column=1)

#Label
website_label = Label(text="Website:")
website_label.grid(row=1, column=0)
email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0)
password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

#Entry
email_entry = Entry(width=40)
email_entry.insert(0,"harmony.sparklight@gmail.com")
email_entry.grid(row=2, column=1, columnspan=2)

#Button
add_button = Button(text="Add", width=34, command=save)
add_button.grid(row=4,column=1,columnspan=2)

# Frame for website + search
search_frame=Frame(window)
search_frame.grid(row=1,column=1,columnspan=2)
website_entry = Entry(search_frame,width=21)
website_entry.focus()
website_entry.grid(row=1, column=1)
search_button = Button(search_frame,text="Search",width=15, command=find_password)
search_button.grid(row=1,column=2,pady=(0,2))

# Frame for password + button
password_frame = Frame(window)
password_frame.grid(row=3,column=1,columnspan=2)
password_entry = Entry(password_frame,width=21)
password_entry.grid(row=3, column=1,padx=(0,5))
generate_button =Button(password_frame,text="Generate Password" ,command=generate_password )
generate_button.grid(row=3,column=2 ,pady=(2,4))


window.mainloop()