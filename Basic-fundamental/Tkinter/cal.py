from tkinter import *

window = Tk()

window.geometry("250x300")

e = Entry(window, width=25, borderwidth=5)
e.place(x=12, y=10)

def click(num):
    result = e.get()
    e.delete(0, END)
    e.insert(0, str(result) + str(num))

##button
b = Button(window, text="1", width=5, command=lambda: click(1))
b.place(x=10, y=60)

b = Button(window, text="2", width=5, command=lambda: click(2))
b.place(x=80, y=60)

b = Button(window, text="3", width=5, command=lambda: click(3))
b.place(x=150, y=60)

b = Button(window, text="4", width=5, command=lambda: click(4))
b.place(x=10, y=100)

b = Button(window, text="5", width=5, command=lambda: click(5))
b.place(x=80, y=100)

b = Button(window, text="6", width=5, command=lambda: click(6))
b.place(x=150, y=100)

b = Button(window, text="7", width=5, command=lambda: click(7))
b.place(x=10, y=140)

b = Button(window, text="8", width=5, command=lambda: click(8))
b.place(x=80, y=140)

b = Button(window, text="9", width=5, command=lambda: click(9))
b.place(x=150, y=140)

b = Button(window, text="0", width=5, command=lambda: click(0))
b.place(x=10, y=180)

def add():
    n1 = e.get()
    global math
    math = "addition"
    global i
    i =int(n1)
    e.delete(0, END)

b = Button(window, text="+", width=5, command=add)
b.place(x=80, y=180)

def subtract():
    n1 = e.get()
    global math
    math = "subtraction"
    global i
    i =int(n1)
    e.delete(0, END)

b = Button(window, text="-", width=5, command=subtract)
b.place(x=150, y=180)

def multiply():
	n1 = e.get()
	global math
	math = "multiplication"
	global i
	i =int(n1)
	e.delete(0, END)

b = Button(window, text="*", width=5, command=multiply)
b.place(x=10, y=220)

def divide():
	n1 = e.get()
	global math
	math = "division"
	global i
	i =int(n1)
	e.delete(0, END)

b = Button(window, text="/", width=5, command=divide)
b.place(x=80, y=220)

def equal():
	n2 = e.get()
	e.delete(0, END)
	if math == "addition":
		e.insert(0, i + int(n2))
	elif math == "subtraction":
		e.insert(0, i - int(n2))
	elif math == "multiplication":
		e.insert(0, i * int(n2))
	elif math == "division":
		e.insert(0, i / int(n2))

b = Button(window, text="=", width=5, command=equal)
b.place(x=150, y=220)

def clear():
	e.delete(0, END)
	global i
	global math
	i = 0
	math = None

b = Button(window, text="Clear", width=22, command=clear)
b.place(x=10, y=260)


mainloop()

