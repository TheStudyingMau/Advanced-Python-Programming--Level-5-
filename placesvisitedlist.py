# "Places You've Visited" List Maker

import os

def clearconsolelines():
    os.system('cls')

list = []

while True:
    answer = input("\nEnter the places you've visited and I'll make a list: ")
    print("Enter 'quit' to close the program.")

    if answer.isdigit() == True or answer == "":
        clearconsolelines()
        print("Please try again.")
        continue
        
    if answer.lower() == "quit":
        clearconsolelines()
        print("Closing program...")
        break
    
    else:
        clearconsolelines()
        list.append(answer.lower())

    print("\nHere are the list of places you've visited: ")

    for item in list:
        print(item.title())
    

