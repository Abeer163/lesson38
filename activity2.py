from tkinter import *
from datetime import date 

window = Tk()

window.title("hi welcome to tkinter")
window.geometry("400x300")

lbl = Label(text="hey there",fg="white", bg="green",height=1,width=300)

name_lbl = Label(text="full name", bg="lightblue")
name_entry = Entry()

def display():
    name = name_entry.get()
    global message
    message = "welcome to the Application!\nTodays date is: "
    greet = "hello "+name+"\n"

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(height=3)

btn = Button(text="begin",command=display,height=1,bg="purple",fg="white")

btn.pack()
lbl.pack()
name_lbl.pack()
name_entry.pack()
text_box.pack()

window.mainloop()