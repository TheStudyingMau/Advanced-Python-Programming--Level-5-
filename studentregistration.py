from tkinter import * # Imports Tkinter to the Python file
from tkinter import ttk # Imports the ttk module to the Python file
from PIL import  Image, ImageTk # Imports Image and ImageTK from PIL for image access.
root = Tk() # Stores Tkinter GUI to an accessible variable
root.geometry('800x600') # Sets the dimension of the Tkinter GUI
root.configure(bg="cyan")


###########################

# Images
img = ImageTk.PhotoImage(Image.open('Images/hollow.jpg'))

# Frame
f1 = Frame(root, width="600", height="500", bg="cyan")
f1.place(relx=0.5, rely=0.5, anchor="center")
f1.columnconfigure(1, weight=1)

f2 = Frame(f1, width="50")
f2.grid(row=5, column=1, sticky="w")

# Labels
l1 = Label(f1, text="Student Registration Form", bg="cyan", font=('Helvetica', 25, 'bold'))

l2 = Label(f1, text="Name", bg="cyan", font=('Helvetica', 15))
l3 = Label(f1, text="Father Names", bg="cyan", font=('Helvetica', 15))
l4 = Label(f1, text="Postal Address", bg="cyan", font=('Helvetica', 15))
l5 = Label(f1, text="Personal Address", bg="cyan", font=('Helvetica', 15))
l6 = Label(f1, text="Sex", bg="cyan", font=('Helvetica', 15))
l7 = Label(f1, text="City", bg="cyan", font=('Helvetica', 15))
l8 = Label(f1, text="Course", bg="cyan", font=('Helvetica', 15))
l9 = Label(f1, text="District", bg="cyan", font=('Helvetica', 15))
l10 = Label(f1, text="State", bg="cyan", font=('Helvetica', 15))
l11 = Label(f1, text="PinCode", bg="cyan", font=('Helvetica', 15))
l12 = Label(f1, text="EmailId", bg="cyan", font=('Helvetica', 15))
l13 = Label(f1, text="DOB", bg="cyan", font=('Helvetica', 15))
l14 = Label(f1, text="MobileNO", bg="cyan", font=('Helvetica', 15))

# Entry
e1 = Entry(f1, bg="white", width=100)
e2 = Entry(f1, bg="white", width=100)
e3 = Entry(f1, bg="white", width=100)
e4 = Entry(f1, bg="white", width=100)
e5 = Entry(f1, bg="white")
e6 = Entry(f1, bg="white")
e7 = Entry(f1, bg="white")
e8 = Entry(f1, bg="white")
e9 = Entry(f1, bg="white")
e10 = Entry(f1, bg="white")
e11 = Entry(f1, bg="white")
e12 = Entry(f1, bg="white")
e13 = Entry(f1, bg="white")
e14 = Entry(f1, bg="white")

# Radio Buttons 
r1 = Radiobutton(f2, text="Male", bg="cyan", font=('Helvetica', 15))
r2 = Radiobutton(f2, text="Female", bg="cyan", font=('Helvetica', 15))

# Buttons 
b1 = Button(root, text="Reset")
b2 = Button(root, text="Submit Form")

# Combo Box Lists

list1 = ['Dubai', 'Abu Dhabi', 'Sharjah', 'Al Ain', 'Fujairah', 'Ras Al Khaimah']
list2 = ['Creative Computing', 'Cyber Security', 'Business', 'Accounting', 'Psychology']
list3 = ['Deira', 'Bur Dubai', 'Business Bay', 'Downtown Dubai', 'Jumeirah', 'AL Quoz']
list4 = ['Dubai', 'Abu Dhabi', 'Sharjah', 'Al Ain', 'Fujairah', 'Ras Al Khaimah']

# Combo Boxes

c1 = ttk.Combobox(f1, values=list1, width=30, font=('Helvetica', 12))
c1.set('Select')

c2 = ttk.Combobox(f1, values=list2, width=30, font=('Helvetica', 12))
c2.set('Select')

c3 = ttk.Combobox(f1, values=list3, width=30, font=('Helvetica', 12))
c3.set('Select')

c4 = ttk.Combobox(f1, values=list4, width=30, font=('Helvetica', 12))
c4.set('Select')


# Layout
l1.grid(row=0, column=0, columnspan=2, pady=(15,0))

l2.grid(row=1, column=0, padx=(0,50), pady=(0,5), sticky="w")
e1.grid(row=1, column=1, ipady=5)
l3.grid(row=2, column=0, padx=(0,50), pady=(0,5), sticky="w")
e2.grid(row=2, column=1, ipady=5)
l4.grid(row=3, column=0, padx=(0,50), pady=(0,5), sticky="w")
e3.grid(row=3, column=1, ipady=5)
l5.grid(row=4, column=0, padx=(0,50), pady=(0,5), sticky="w")
e4.grid(row=4, column=1, ipady=5)
l6.grid(row=5, column=0, padx=(0,50), pady=(0,5), sticky="w")
r1.pack(side="left")
r2.pack(side="left")
l7.grid(row=6, column=0, padx=(0,50), pady=(0,5), sticky="w")
c1.grid(row=6, column=1, sticky="w")
l8.grid(row=7, column=0, padx=(0,50), pady=(0,5), sticky="w")
c2.grid(row=7, column=1, sticky="w")
l9.grid(row=8, column=0, padx=(0,50), pady=(0,5), sticky="w")
c3.grid(row=8, column=1, sticky="w")
l10.grid(row=9, column=0, padx=(0,50), pady=(0,5), sticky="w")
c4.grid(row=9, column=1, sticky="w")

###########################
root.mainloop() # Runs the TKinter GUI