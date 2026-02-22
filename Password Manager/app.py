from tkinter import *
from tkinter import messagebox, simpledialog
import random
import pyperclip
import json


# ------------------------------- FIND PASSWORD ---------------------------------- #
def find_password():
    website = website_entry.get()
    if not website:  # Check if website field is empty
        messagebox.showinfo(title="Error", message="Please enter a website name.")
        return

    try:
        with open(file="data.json") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No Data File Found.")
        return
    except json.decoder.JSONDecodeError:
        messagebox.showinfo(title="Error", message="Data file is empty or corrupted.")
        return

    # Check if website exists in data
    if website in data:
        website_data = data[website]

        # Check if it's the old structure (dict) or new structure (list)
        if isinstance(website_data, dict):
            # Old structure - single account
            email = website_data["Email"]
            password = website_data["Password"]
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
            pyperclip.copy(password)
        else:
            # New structure - list of accounts
            accounts = website_data
            if len(accounts) == 1:
                # Only one account for this website
                account = accounts[0]
                email = account["Email"]
                password = account["Password"]
                messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
                pyperclip.copy(password)
            else:
                # Create a selection window for multiple accounts
                show_account_selection(website, accounts)
    else:
        messagebox.showinfo(title="Error", message=f"No details for {website} exists.")


# ----------------------- ACCOUNT SELECTION WINDOW ----------------------- #
def show_account_selection(website, accounts):
    # Create a new window for account selection
    selection_window = Toplevel(window)
    selection_window.title(f"Select Account - {website}")
    selection_window.config(padx=20, pady=20)

    # Make window modal (blocks interaction with main window)
    selection_window.transient(window)
    selection_window.grab_set()

    # Center the selection window
    selection_window.geometry("+%d+%d" % (
        window.winfo_x() + 50,
        window.winfo_y() + 50
    ))

    # Label
    Label(selection_window,
          text=f"Found {len(accounts)} accounts for {website}.\nSelect one to view password:",
          font=("Arial", 10)).grid(row=0, column=0, columnspan=2, pady=(0, 15))

    # List of accounts with radio buttons
    selected_account = IntVar()
    selected_account.set(0)  # Select first account by default

    for i, account in enumerate(accounts):
        Radiobutton(selection_window,
                    text=f"{account['Email']}",
                    variable=selected_account,
                    value=i,
                    font=("Arial", 9)).grid(row=i + 1, column=0, columnspan=2, sticky="w", padx=10)

    # Buttons
    def view_selected_account():
        idx = selected_account.get()
        account = accounts[idx]
        messagebox.showinfo(
            title=f"{website} - {account['Email']}",
            message=f"Email: {account['Email']}\nPassword: {account['Password']}"
        )
        pyperclip.copy(account['Password'])
        selection_window.destroy()

    def view_all_accounts():
        all_info = "\n\n".join([
            f"Account {i + 1}:\nEmail: {acc['Email']}\nPassword: {acc['Password']}"
            for i, acc in enumerate(accounts)
        ])
        messagebox.showinfo(title=f"All {website} Accounts", message=all_info)
        selection_window.destroy()

    Button(selection_window, text="View Selected",
           command=view_selected_account, width=15).grid(row=len(accounts) + 1, column=0, pady=15)
    Button(selection_window, text="View All",
           command=view_all_accounts, width=15).grid(row=len(accounts) + 1, column=1, pady=15)


# ---------------------------- PASSWORD GENERATOR -------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z',
               'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U',
               'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(5, 6)
    nr_symbols = random.randint(2, 3)
    nr_numbers = random.randint(2, 3)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_numbers + password_symbols
    random.shuffle(password_list)

    password = "".join(password_list)
    pyperclip.copy(password)

    password_entry.delete(0, END)
    password_entry.insert(0, password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any field empty!")
        return

    is_ok = messagebox.askokcancel(
        title=website,
        message=f"These are the details entered:\nEmail: {email}\nPassword: {password}\nIs it ok to save?"
    )

    if is_ok:
        try:
            # Try to read existing data
            with open(file="data.json", mode="r") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            # If file doesn't exist, create it with the new structure (list)
            data = {}
            data[website] = [{"Email": email, "Password": password}]
            with open(file="data.json", mode="w") as data_file:
                json.dump(data, data_file, indent=4)
        except json.decoder.JSONDecodeError:
            # If file exists but is empty/corrupted, create new data
            data = {}
            data[website] = [{"Email": email, "Password": password}]
            with open(file="data.json", mode="w") as data_file:
                json.dump(data, data_file, indent=4)
        else:
            # Check if website already exists in data
            if website in data:
                website_data = data[website]

                # Check if it's the old structure (dict) or new structure (list)
                if isinstance(website_data, dict):
                    # Convert old structure to new structure
                    # Create a list with the old account and the new one
                    old_account = website_data
                    data[website] = [old_account, {"Email": email, "Password": password}]
                else:
                    # It's already a list, append the new account
                    data[website].append({"Email": email, "Password": password})
            else:
                # Website doesn't exist, create new list with this account
                data[website] = [{"Email": email, "Password": password}]

            # Save updated data
            with open(file="data.json", mode="w") as data_file:
                json.dump(data, data_file, indent=4)

        website_entry.delete(0, END)
        password_entry.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=220, height=200)
image_file = PhotoImage(file="logo.png")
canvas.create_image(75, 90, image=image_file)
canvas.grid(row=0, column=1)

# Label
website_label = Label(text="Website:")
website_label.grid(row=1, column=0)
email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0)
password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

# Entry
email_entry = Entry(width=40)
email_entry.insert(0, "harmony.sparklight@gmail.com")
email_entry.grid(row=2, column=1, columnspan=2)

# Button
add_button = Button(text="Add", width=34, command=save)
add_button.grid(row=4, column=1, columnspan=2)

# Frame for website + search
search_frame = Frame(window)
search_frame.grid(row=1, column=1, columnspan=2)
website_entry = Entry(search_frame, width=21)
website_entry.focus()
website_entry.grid(row=1, column=1)
search_button = Button(search_frame, text="Search", width=15, command=find_password)
search_button.grid(row=1, column=2, pady=(0, 2))

# Frame for password + button
password_frame = Frame(window)
password_frame.grid(row=3, column=1, columnspan=2)
password_entry = Entry(password_frame, width=21)
password_entry.grid(row=3, column=1, padx=(0, 5))
generate_button = Button(password_frame, text="Generate Password", command=generate_password)
generate_button.grid(row=3, column=2, pady=(2, 4))

window.mainloop()
