# Login Page Mock-UP GUI

from tkinter import * # import tkinter to python
from PIL import  Image, ImageTk # import PIL for image access
root = Tk() # storing gui in a variable for access

root.title("Login Form")
root.geometry('600x600')
root.configure(bg="#341D1F")
#############################
# Main Stuff

img = ImageTk.PhotoImage(Image.open('Images/shaw.jpg').resize((125,125))) # Gets the image and stores in variable.
label = Label(root, image = img) # Stores image in a label.
label.pack(pady=50) # Responsible for image placement

t1 = Text( root, width="50", height="2", bg='white', font=('Helvetica', 10) ) # username textarea
t1.pack()

t2 = Text( root, width="50", height="2", bg='white', font=('Helvetica', 10) ) # password textarea
t2.pack() 

b1 = Button( root, text="Login" ,width="50", height="2", bg="#FF0000", font=('Helvetica', 10, 'bold') ) # button 
b1.pack(pady=25)

####################
root.mainloop() # plays the python GUI