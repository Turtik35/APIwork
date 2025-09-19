import requests

api_key = "8544b5569935d30378130d8cedac4f6f"
lat1, lon1 = 36.699210517529785, -90.26950549499415
def get_Weather(lat, lon):
    baseUrl = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric&lang=ru"
    r = requests.get(baseUrl)
    print(r.status_code)
    data = r.json()
    print(data)

get_Weather(lat1, lon1)
