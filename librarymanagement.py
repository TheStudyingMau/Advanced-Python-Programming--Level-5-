# Library Management System GUI using Tkinter
from tkinter import *
 
bgcolor = "#CACAE0" # Stores the consistent bgcolor as an accessible variable.

root = Tk()
root.geometry("600x600")
root.configure(bg=bgcolor)
######################
# Frames

f1 = Frame(root, highlightbackground="black", highlightthickness=1, bg=bgcolor)
f1.pack(side='top', fill='x')
f1.grid_columnconfigure(0, weight=1)

f2 = Frame(root, bg=bgcolor)
f2.pack(side='top', fill='x')
f2.grid_columnconfigure(0, weight=1)
f2.grid_columnconfigure(1, weight=1)  
f2.grid_columnconfigure(2, weight=1)
f2.rowconfigure(0,weight=0)

f3 = Frame(f2, bg=bgcolor)
f3.grid(row=2, columnspan=3, sticky=EW, padx=20)
f3.grid_columnconfigure(0, weight=1)
f3.grid_columnconfigure(1, weight=1)
f3.grid_columnconfigure(2, weight=1)

######################
# Widgets

l1 = Label(f1, text="Simple Library System", bg=bgcolor, font=('Helvetica', 13,'bold'))
l1.grid(pady=3)

l2 = Label(f2, text="Library Management", bg=bgcolor, font=('Helvetica', 20, 'bold'))
l2.grid(row=0, column=0, columnspan=3, pady=25)

l3 = Label(f2, text="Enter Book Title:", bg=bgcolor, font=('Helvetica',12))
l3.grid(row=1, column=0, sticky=E, padx=(0,10))

e1 = Entry(f2, width=35, bg='white', font=('Helvetica',12))
e1.grid(row=1, column=1, sticky=EW, pady=15)

b1 = Button(f3, text="Add Book", font=('Helvetica',10), command=lambda: addbook())
b1.grid(row=0, column=0, sticky=EW)

b2 = Button(f3, text="Vew Books", font=('Helvetica',10), command=lambda: displaybooks())
b2.grid(row=0, column=1, sticky=EW)

b3 = Button(f3, text="Clear All", font=('Helvetica',10), command=lambda: clear())
b3.grid(row=0, column=2, sticky=EW)

t1 = Text(f2, state='disabled', height=17, bg="white", font=('Helvetica', 12))
t1.grid(row=3, sticky=EW, columnspan=3, padx=20, pady=15)
######################

booklibrary = []

class Book:
    def __init__(self,name):
        self.name = name

    def info(self):
        print(self.name)

def displaybooks():
    t1.config(state='normal')

    for item in booklibrary:
        t1.insert(END, item + '\n')

    t1.config(state='disabled')

def clear():
    booklibrary.clear()

    t1.config(state='normal')
    t1.delete('1.0', END)
    t1.config(state='disabled')

def addbook():
    entry = e1.get()

    try:
        booklibrary.append(entry)
    except:
        return None

######################
root.resizable(0,0) # Output Window size is fixed
root.mainloop()