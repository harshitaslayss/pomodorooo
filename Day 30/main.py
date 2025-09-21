from tkinter import *
from random import randint,choice,shuffle
from tkinter import messagebox

import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_pass():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

    password_list= [choice(letters) for _ in range(randint(8,10))]+ [choice(symbols) for _ in range(randint(2,4))]+ [choice(numbers) for _ in range(randint(2,4))]
    shuffle(password_list)

    password= "".join(password_list)
    password_input.insert(0,password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    website= website_input.get()
    username= username_input.get()
    password= password_input.get()
    new_data= {
        website: {
            "email": username,
            "password": password
        }
    }

    if len(website)==0 or len(password)==0:
        messagebox.showinfo(title="Oops :/",message="Please make sure you haven't left any fields empty.")
    else:
        is_ok=  messagebox.askokcancel(title= website,message=f"These are the details entered:\nUsername: {username}\nPassword: {password}\nIs it okay to save?  ")
        if is_ok:
            try:
                with open("data.json","r") as file:
                #read existing file
                    data= json.load(file)
            except FileNotFoundError:
                with open("data.json", "w") as file:
                    json.dump(new_data,file,indent=4)
            else:
                #update existing data
                data.update(new_data)
                with open("data.json", "w") as file:
                #load into file
                    json.dump(data, file, indent=4)
            finally:
                website_input.delete(0,END)
                password_input.delete(0,END)

# ---------------------------- SEARCH BUTTON ------------------------------- #
def search_website():
    website = website_input.get()
    try:
        with open("data.json") as file:
            data= json.load(file)
    except FileNotFoundError:
        messagebox.showinfo(title="error",message="No data file found.")
    else:
        if website in data:
            email= data[website]["email"]
            password= data[website]["password"]
            messagebox.showinfo(title=website,message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="error", message="No details for {website} found.")



# ---------------------------- UI SETUP ------------------------------- #

window= Tk()
window.title("Password Manager")
window.config(padx=20,pady=20)

logo_img= PhotoImage(file="logo.png")

canvas= Canvas(width=200,height=200)
canvas.create_image(100,100,image= logo_img)
canvas.grid(row=0,column=1)

website_label= Label(text="Website:")
website_label.grid(row=1,column=0)
username_label= Label(text="Email/Username:")
username_label.grid(row=2,column=0)
password_label= Label(text="Password:")
password_label.grid(row=3,column=0)

website_input= Entry(width=33)
website_input.grid(row=1,column=1)
website_input.focus()
username_input= Entry(width=52)
username_input.grid(row=2,column=1,columnspan=2)
password_input= Entry(width=33)
password_input.grid(row=3,column=1)

search_button= Button(text="Search",width=14,command=search_website)
search_button.grid(row=1,column=2)
generate_password= Button(text="Generate Password", command=generate_pass)
generate_password.grid(row=3,column=2)
add_button= Button(text="Add",width=45,command=save)
add_button.grid(row=4, column=1,columnspan=3)


window.mainloop()