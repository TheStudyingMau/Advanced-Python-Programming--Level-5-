# PYTHON LOG IN PROGRAM

import os

def clearconsolelines():
    os.system('cls')

password = ""


while password != "12345" or password == "":
    print("Log In\nUsername: MichaleReeves101")
    password = input("Enter password: ")
    if password != "12345":
        clearconsolelines()
        print("Error. Try again.")

clearconsolelines()
print("Welcome Back, MichaleReeves101")