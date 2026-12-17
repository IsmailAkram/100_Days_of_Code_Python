from tkinter import *
from tkinter import messagebox # this is a module of code, not a class, hence why * doesn't include it
from random import choice, randint, shuffle
import string
import pyperclip

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project (repurposed from Day 5's Pass Generator project and remixed with Day 26's List Comprehension lessons)
def generate_password():
    password_entry.delete(0, 'end') # clear prior entry

    # pooled together letters, numbers, and symbols into a comprehensive list, including randint selection for lengths
    pools = {
        "letters": (list(string.ascii_letters), randint(8, 10)),
        "symbols": (list("!#$%&()*+"), randint(2,4)),
        "numbers": (list(string.digits), randint(2,4))
    }

    # generating password and assembling into a list
    password_list = [
        choice(chars)
        for chars, count in pools.values() #chars being the letter/number/symbol and count being the randint
        for _ in range(count)
    ]

    shuffle(password_list)

    password = "".join(password_list) # assemble
    # for char in password_list:
    #   password += char

    # print(f"Your password is: {password}")
    password_entry.insert(0, password) # append new entry 
    pyperclip.copy(password) # save to clipboard

# ---------------------------- SAVE WEBISTE/EMAIL/PASSWORD ------------------------------- #
def save():
        website = website_entry.get()
        email = email_entry.get()
        password = password_entry.get()

        if len(website) == 0 or len(email) == 0 or len(password) == 0:
            messagebox.showinfo(title="Error", message="Please fill every entry")
        else:
            is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: "
                                                                  f"\nWebsite: {website} "
                                                                  f"\nEmail: {email} "
                                                                  f"\nPassword: {password} "
                                                                  f"\nIs this ok to save?")

            if is_ok:
                with open("data.txt", "a") as f: # store in data.txt file
                    f.write(f"{website} | {email} | {password}\n")
                    website_entry.delete(0, 'end')
                    # email_entry.delete(0, 'end')
                    password_entry.delete(0, 'end')

        # print("Entries added!")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
logo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo) # x,y positions are an expected tuple argument

canvas.grid(column=1, row=0)

# Labels
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
email_username_label = Label(text="Email/Username:")
email_username_label.grid(column=0, row=2)
password_label = Label(text="Password:")
password_label.grid(column=0, row=3)

# Entries
website_entry = Entry(width=35)
website_entry.grid(column=1, row=1, columnspan=2, sticky="EW") # East West alignment tinkering
website_entry.focus()
email_entry = Entry(width=35)
email_entry.grid(column=1, row=2, columnspan=2, sticky="EW")
email_entry.insert(END, "test@mail.com") # index
password_entry = Entry(width=21)
password_entry.grid(column=1, row=3, sticky="EW")

# Buttons
generate_password_button = Button(text="Generate Password", command=generate_password)
generate_password_button.grid(column=2, row=3, sticky="EW", padx=2)
add_button = Button(text= "Add", width=36, command=save)
add_button.grid(column=1, row=4, columnspan=2, sticky="EW")

window.mainloop()
