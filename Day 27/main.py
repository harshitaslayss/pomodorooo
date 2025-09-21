
from tkinter import *
window= Tk()
window.title("hello")
window.minsize(width=500, height=300)
window.config(padx=100,pady=50)

#Label
new_label= Label(text="I am a label", font=("sans serif", 24, "bold"))


new_label["text"]= "Hi!"
new_label.config(text="ssup",pady=80,padx=67)

new_label.grid(row=0,column=0)

#button

def click_button():
    new_label.config(text= input.get())

button= Button(text="Bite me", command=click_button)
button.grid(row=1, column=1)

button= Button(text="HURRRRR", command=click_button)
button.grid(row=0, column=2)

#input
input= Entry(width=10)
input.grid(row=2, column=3)








window.mainloop()




















# def hello_sum(*args):
#     n_sum=0
#     for n in args:
#         n_sum+= n
#     print(n_sum)
#
# hello_sum(24,38,28,28,90,738,2910,2812920,839)
