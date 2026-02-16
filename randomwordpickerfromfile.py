# Random Word Picker From File

from tkinter import * # Imports Tkinter in Python
root = Tk() # Stores the Tkinter GUI in root

# Root configuration
root.title("File Reader")
root.geometry('500x500')
root.configure(bg="#1D1D23")

import random # Imports Random

###########################################################
# Main Stuff

def openfile(): # Open File Function
    
    t1.delete("1.0", "end") # Clears existing text

    with open ('file.txt') as file_handler:
        contents = file_handler.readlines() # Contents hold the entire data of the file
        ranread = random.choice(contents) # Randomly chooses a word from my file.
        t1.insert(END, ranread) # Inserts file text in textbox.

t1 = Text( root, width="50", height="20", bg="white" ) # Textbox
t1.pack(pady=50)

b1 = Button( root, text="Open File", bg="#B2BCCB", width="35", font=("Helvetica", 10), command=openfile ) # Button
b1.pack()

###########################################################

root.mainloop() # Plays the tkinter GUI.