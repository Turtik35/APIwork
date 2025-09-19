import requests
import tkinter as tk
import random
from tkintermapview import TkinterMapView


class Application:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Wither")
        self.root.geometry(f"{random.randint(200, 1500)}x{random.randint(500, 750)}")
        self.api_key = "8544b5569935d30378130d8cedac4f6f"
        self.lat, self.lon = -33.9203460, 150.9252749

        self.menu_bar = tk.Menu(self.root)
        self.root.config(menu=self.menu_bar)

        self.favourites_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.menu_bar.add_cascade(label="Favourites", menu=self.favourites_menu)
        self.favourites_menu.add_command(label="Clear Favourites", command=self.clear_favourites)

        self.frame = tk.Frame(self.root, height=100)
        self.frame.pack(fill="x", padx=5, pady=5)

        self.label1 = tk.Label(self.frame, text="Choose a city:")
        self.label1.grid(row=0, column=0, padx=5, pady=5)
        self.cityEntry = tk.Entry(self.frame, width=30)
        self.cityEntry.grid(row=0, column=1, padx=5, pady=5)
        self.searchButton = tk.Button(self.frame, text="Search", command=self.searchInfo)
        self.searchButton.grid(row=0, column=2, padx=5, pady=5)
        self.infoLabel = tk.Label(self.frame, text="Info about the city")
        self.infoLabel.grid(row=1, column=0, padx=5, pady=5, columnspan=3)
        self.favouriteButton = tk.Button(self.frame, text="Add to favourites", command=self.add_to_favourites)
        self.favouriteButton.grid(row=2, column=0, padx=5, pady=5, columnspan=3)
        self.map = TkinterMapView(self.root, width=1200, height=600)
        self.map.pack(expand=True, fill="both", padx=5, pady=5)
        self.map.set_position(self.lat, self.lon)
        self.map.set_zoom(10)
        self.map.add_left_click_map_command(self.map_clicked)

        self.info = None

        self.favourites = {}

    def searchInfo(self):
        city = self.cityEntry.get()
        if city:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            self.search(url)

    def map_clicked(self, coords):
        self.lat, self.lon = coords
        url = (f"https://api.openweathermap.org/data/2.5/weather?lat={self.lat}&lon={self.lon}&appid={self.api_key}"
               f"&units=metric")
        self.search(url)

    def search(self, url):
        try:
            response = requests.get(url)
            data = response.json()
            self.info = {
                "name": data["name"] if data["name"] else "unknown place",
                "temp": round(data["main"]["temp"]),
                "main": data["weather"][0]["main"],
                "desc": data["weather"][0]["description"]
            }
            self.lat, self.lon = data["coord"]["lat"], data["coord"]["lon"]
            self.map.set_position(self.lat, self.lon)
            self.infoLabel.config(
                text=f"name: {self.info["name"]}, temperature: {self.info["temp"]}ºC, Weather: {self.info["main"]},"
                     f" Weather description: {self.info["desc"]}")
        except:
            self.infoLabel.config(text="error")

    def add_to_favourites(self):
        if self.info and self.info["name"] not in self.favourites:
            city = self.info["name"]
            self.favourites[city] = self.lat, self.lon
            self.favourites_menu.add_command(label=city,
                                             command=lambda: self.show_favourites(city))
        elif self.info["name"] == "unknown place":
            city = self.info["name"]
            self.favourites[city] = self.lat, self.lon
            self.favourites_menu.deletecommand("unknown place")
            self.favourites_menu.add_command(label=city,
                                             command=lambda: self.show_favourites(city))

    def show_favourites(self, town):
        self.lat, self.lon = self.favourites[town]
        url = (f"https://api.openweathermap.org/data/2.5/weather?lat={self.lat}&lon={self.lon}&appid={self.api_key}"
               f"&units=metric")
        self.search(url)

    def clear_favourites(self):
        self.favourites = {}
        self.favourites_menu.delete(1,"end")

    def run(self):
        self.root.mainloop()


if __name__ == '__main__':
    app = Application()
    app.run()

# apps = Application()
# apps.run()
# ap = Application()
# ap.run()
# aps = Application()
# aps.run()
#
# for x in range(100):
#     ape = Application()
#     ape.run()
