# PYTHON AREA OF A CIRCLE CALCULATOR

import os
import math

gate1 = True
confirm = ""

def clearconsolelines():
    # This code clears everything on console.
    os.system('cls')

while True:
    while gate1 == True:
        print("CALCULATE THE AREA OF THE CIRCLE TODAY")
        print("\n' πr²' is the equation to find the area of the circle.")
        radius = input("Please enter the radius of the circle: ")

        if radius.isalpha() == True:
            clearconsolelines()
            print("Please enter the radius in digits")

        if radius == "":
            clearconsolelines()

        if radius.isalpha() == False and radius != "":
            clearconsolelines()
            gate1 = False
            break
    
    radius = int(radius)
    answer = (math.pi * (radius ** 2))

    print("Calculating your answer...")
    print(f"The area of the circle with {radius} as its radius measurement is {round(answer,1)}.")

    while confirm != "yes" and confirm != "no":
        confirm = input("Would you like to continue calculating?\n-yes \t-no\n")
        clearconsolelines()

    if confirm == "no":
        print("Closing program...")
        break

    if confirm == "yes":
        gate1 = True
        confirm = ""


