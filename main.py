# ---------------------------------------------- EL PYTHONCITO XD 🛰️🐍🐍🐍🐍!!!!
import requests
from tkinter import *
from tkinter import ttk
import webbrowser
import pyperclip

google_earth_url = "https://earth.google.com/web/@4.82711889,-54.07842578,8521.69526557a,24964539.56343412d,35y,0.23123157h,0t,0r/data=CgRCAggBOgMKATBCAggASg0I____________ARAA?authuser=0"

# ------------------------------------ FUNCTIONS
def location_iss():
    url = "http://api.open-notify.org/iss-now.json"
    data = requests.get(url).json()

    lat = float(data["iss_position"]["latitude"])
    lon = float(data["iss_position"]["longitude"])

    latitude_write.config(text=lat)
    longitude_write.config(text=lon)

    location = f"{lat}, {lon}"
    pyperclip.copy(location)

    copied_label = Label(window, text="Copied to clipboard ✅", fg="green", font=("Courier", 10))
    copied_label.config(pady=5)
    copied_label.grid(column=0, row=4, columnspan=3)
    window.after(1500, copied_label.destroy)

def open_google_earth():
    webbrowser.open(google_earth_url)

# ------------------------------------ GUI
window = Tk()
window.title("Location ISS 🚀")
window.geometry("+600+200")
window.config(padx=50, pady=50)

# ------------------------- Canvas
canvas = Canvas(width=350, height=320)
iss_img = PhotoImage(file="./images/satellite.png")
canvas.create_image(150, 170, image=iss_img)

title_canvas = canvas.create_text(175, 20,
                                  text="International Space Station\nISS",
                                  font=("Courier", 15, "bold"),
                                  justify="center")
canvas.grid(column=0, row=0, columnspan=3)

# ------------------------- Labels
lat_label = Label(text="Latitude:", font=("Courier", 14, "bold"))
lat_label.grid(column=0, row=1, sticky="e")

lon_label = Label(text="Longitude:", font=("Courier", 14, "bold"))
lon_label.grid(column=0, row=2, sticky="e")

latitude_write = Label(text="0.0", font=("Courier", 14))
latitude_write.grid(column=1, row=1, sticky="w")

longitude_write = Label(text="0.0", font=("Courier", 14))
longitude_write.grid(column=1, row=2, sticky="w")

# ------------------------ Buttons
location_btn = ttk.Button(text="Get location", command=location_iss)
location_btn.grid(column=2, row=1)

earth_img = PhotoImage(file="./images/earth.png")
earth_btn = Button(image=earth_img, command=open_google_earth)
earth_btn.grid(column=2, row=2)
# -----------------------------
window.mainloop()
