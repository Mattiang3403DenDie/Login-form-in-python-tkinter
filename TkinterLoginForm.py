#use it in python 3.12 or better(works for 3.8 too)
from tkinter import *

windcolor = "#1C1B1A"

def comma():
	print("done")
	return 0

win=Tk()

win.config(bg=windcolor)

win.title("Login")

win.geometry("200x300")

title = Label(win,text="Login form",fg="magenta",bg=windcolor,font=("Sans Serif",19))

user = Label(win,text="username",font=("arial",10))

pswdlab = Label(win,text="password",font=("arial",10))

username = Entry()

pswd = Entry()

buttonLog=Button(win,text="Login",command=comma)

title.pack(pady=25)

user.pack()

username.pack(pady=25)

pswdlab.pack()

pswd.pack(pady=25)

buttonLog.pack(pady=25)

win.mainloop()
