from tkinter import * 
root = Tk()
root.title("Student Management System")
root.geometry("475x800")

# Config adjusts the background of the window.
root.configure(bg="plum1")

# Frame
frame = Frame(root, width="450", height="675", bg="white")
frame2 = Frame(frame, width="385", height="600", bg="lavender")


# Label
l1 = Label(
        frame,
        text="Student Management System",
        font=("Arial", 18, "bold"),
        bg="white",
        )

l2 = Label(
        frame2,
        text="New Student Registration",
        font=("Consolas", 18),
        bg="lavender",
        )

l3 = Label(
        frame2, 
        text="Student Name",
        font=("Consolas", 11),
        bg="lavender"
        )

l4 = Label(
        frame2, 
        text="Course Enrolled",
        font=("Consolas", 11),
        bg="lavender"
        )


l5 = Label(
        frame2, 
        text="Mobile Number",
        font=("Consolas", 11),
        bg="lavender"
        )

l6 = Label(
        frame2, 
        text="Email Id",
        font=("Consolas", 11),
        bg="lavender"
        )

l7 = Label(
        frame2, 
        text="Home Address",
        font=("Consolas", 11),
        bg="lavender"
        )

l8 = Label(
        frame2, 
        text="Parent Details",
        font=("Consolas", 11),
        bg="lavender"
        )



# Entries



# Buttons




# Placement
frame.place(relx=0.5, rely=0.55, anchor=CENTER) 
frame2.place(relx=0.5, rely=0.53, anchor=CENTER)

l1.place(relx=0.5, rely=0.038, anchor=CENTER)
l2.place(relx=0.5, rely=0.1, anchor=CENTER)

l3.place(relx=0.23, rely=0.22, anchor=CENTER)
l4.place(relx=0.2, rely=0.32, anchor=CENTER)
l5.place(relx=0.22, rely=0.42, anchor=CENTER)
l6.place(relx=0.26, rely=0.52, anchor=CENTER)
l7.place(relx=0.23, rely=0.62, anchor=CENTER)
l8.place(relx=0.22, rely=0.72, anchor=CENTER)

# Output Window size is fixed

root.resizable(0,0) 

# Syntax responsible for running the code

root.mainloop()