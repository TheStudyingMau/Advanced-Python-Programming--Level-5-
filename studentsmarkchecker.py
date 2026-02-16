# Student Marks Checker Programr

import os

def clearconsolelines():
    os.system('cls')

def checkmarks(score):
    if score > 80:
        print("It's a merit \t - A GRADE")
    
    if score > 60 and score < 80:
        print("You did okay \t - B GRADE")

    if score > 40 and score < 60:
        print("You could do better \t - C GRADE")

    if score < 40:
        print("FAILURE!")
    
while True:

    mark = input("Enter student marks: ")

    for letter in mark:

        while mark.isalpha() == True:
            break

        if mark == ".":
            float(mark)
        else:
            int(mark)

    checkmarks(mark)

