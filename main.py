from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

#Password Generator Project
def password_generator():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o',
               'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E',
               'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U',
               'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letter = [random.choice(letters) for i in range(nr_letters)]
    password_symbol = [random.choice(symbols) for j in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for k in range(nr_numbers)]

    password_list = password_letter + password_symbol + password_numbers
    random.shuffle(password_list)

    password = "".join(password_list)
    password_entry.delete(0, "end")
    password_entry.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {
        website:
        {
        "email": email,
        "password": password
        }
    }

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showerror("Error","Please enter all required information")
    else:
        is_okay = messagebox.askokcancel(title = website,message = (f"These are the details you entered: "
                                                       f"\nEmail: {email}\nPassword: "
                                                       f"{password} \n Is it okay to save?"))
        if is_okay:
            try:
                with open("password.json", "r") as file:
                    data = json.load(file)
            except (FileNotFoundError, json.JSONDecodeError):
                with open("password.json", "w") as file:
                    json.dump(new_data, file, indent=4)
            else:
                data.update(new_data)
                with open("password.json","w") as file:
                    json.dump(data, file, indent=4)

            finally:
                website_entry.delete(0, "end")
                password_entry.delete(0, "end")

# ---------------------------- FIND PASSWORD------------------------------- #

def find_password():
    website = website_entry.get()
    try:
        with open("password.json", "r") as file:
            data  = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        messagebox.showerror("Error","No data files found")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title = f"{website}",
                                message = f"Email: {email} \nPassword: {password}")
        else:
            messagebox.showerror("Error","Data is not available")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50, )

canvas = Canvas(window,height= 200, width =200, highlightthickness=0)
lock = PhotoImage(file = "logo.png")
canvas.create_image(100,100, image=lock)
canvas.grid(row=0, column=1)

label1 = Label(window, text="Website:",padx=10)
label1.grid(row=1, column=0)
label2 = Label(window, text="Email/Username:",padx=10)
label2.grid(row=2, column=0)
label3 = Label(window, text="Password:",padx=10)
label3.grid(row=3, column=0)

website_entry = Entry(window)
website_entry.config(width = 20)
website_entry.grid(row =1, column = 1, sticky ="ew")
website_entry.focus_set()
email_entry = Entry(window)
email_entry.config(width = 30)
email_entry.grid(row =2, column = 1, columnspan = 2, sticky ="ew")
email_entry.insert(0, "venkatmav18@gmail.com")
password_entry = Entry(window)
password_entry.config(width = 20)
password_entry.grid(row =3, column = 1, sticky ="ew")

search_button = Button( text = "Search", width = 16, command = find_password)
search_button.grid(row = 1, column = 2, sticky ="ew")
password_button = Button(text = "Generate Password",width= 16, command = password_generator)
password_button.grid(row = 3, column = 2, sticky = "ew")
add_button = Button(text = "Add",width = 34, command = save_password)
add_button.grid(row = 4, column = 1, columnspan = 2, sticky = "ew")

window.mainloop()
