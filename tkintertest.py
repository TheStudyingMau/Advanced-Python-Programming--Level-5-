from tkinter import * 
root = Tk()
root.geometry("400x200")

# Create a frame
frame = Frame(root, width=1200, height=400, bg="red")

# Adds a label inside the frame
label = Label(frame, text="Hello! こんにちは!", 
              fg="white", bg="red", font=("Arial",30, "bold"))

# Arranging Elements in a specific layout.
frame.place(relx=0.5, rely=0.5, anchor=CENTER) # Center the frame in the window
label.place(relx=0.5, rely=0.5, anchor=CENTER) # Center the label in the frame

root.mainloop()