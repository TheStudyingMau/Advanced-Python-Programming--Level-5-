# Weather Application using Tkinter and OpenWeatherMap API

from tkinter import * # Imports Tkinter to the Python file
import requests # Importing data from OpenWeatherMap API for Dubai, UAE.

bgcolor = "#FFF0F0" # Stores the consistent bgcolor as an accessible variable.

# Tkinter window setup
root = Tk()
root.geometry("600x600")
root.title("Weather Information")
root.configure(bg=bgcolor)

# Variables
city = "" # City variable
cities = ["Dubai", "Hyderabad", "London", "Atlanta"]
choice = StringVar(value="None")  # Shared variable for radio buttons

##############################################

# OpenWeatherMap Api endpoint
api_key = "e2ce175490aaa8bab5b254c15d57b5ba"  # Given API key

###############################################

# Functions

def cleartextbox():
    t1.config(state='normal')
    t1.delete('1.0', END)

def WeatherInfo():
    selected_city = choice.get()
    city = selected_city  # Updates the city variable with the selected city  
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric" # Rebuilds the URL with the selected city
    response = requests.get(url) # Gets the data from the API
    data = response.json()

    if response.status_code == 200 and city != "None": # If the response is a success
        cleartextbox()
        t1.config(state='normal')
        t1.insert(END, f"Weather Info for {selected_city}, {data['sys']['country']}:\n")
        t1.insert(END, f"Temperature: {data['main']['temp']} °C\n")
        t1.insert(END, f"Humidity: {data['main']['humidity']} %\n")
        t1.insert(END, f"Conditions: {data['weather'][0]['description']}\n")
        t1.insert(END, f"Sunrise: {data['sys']['sunrise']}\n")
        t1.config(state='disabled')

    elif city == "None": # If no city is selected
        cleartextbox()
        t1.config(state='normal')
        t1.insert(END, "Please select a city to get weather information.\n")
        t1.config(state='disabled')

    else: # Any other response code means failure.
        t1.config(state='normal')
        t1.insert(END, f"Failed to get data from the weather API. Status Code: {response.status_code}")
        t1.config(state='disabled')

################################################

# Tkinter GUi
f1 = Frame(root, bg=bgcolor)
f1.pack()

f2 = Frame(root, bg=bgcolor)
f2.pack(pady=20)

Label(f1, text="Select a city to get weather info.", bg="#282B65", fg="white", font=('Helvetica', 15)).pack()
Button(f2, text=f"Get Weather Info", command=WeatherInfo, bg='#242424', fg="white", font=('Helvetica', 14)).pack()

t1 = Text(f2, state='disabled', height=17, bg="white", font=('Helvetica', 12))
t1.pack(pady=20)

##############################################

# System Logic

for c in cities: # Automated Radiobuttons
    Radiobutton(f1, text=c, bg=bgcolor, font=('Helvetica', 15), value=c, variable=choice).pack(anchor='w')

t1.config(state='normal')
t1.insert(END, "Please select a city to get weather information.\n")
t1.config(state='disabled')

root.resizable(0,0) # GUI Window is fixed
root.mainloop() 