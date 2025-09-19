import requests
import random
import json


TOKEN = "984dc10d217152327c718be6a8152b9b"
baseURL = f"https://superheroapi.com/api/{TOKEN}/"

def getHero(heroID: int):
    URL = f"{baseURL}{heroID}"
    r = requests.get(URL)
    print(r.status_code)
    data = r.json()
    with open(f"heroes/{data['name']}_id_{data['id']}.json","w") as su:
        json.dump(data,su,indent=4)

def readJson(fileName:str):
    with open(fileName, "r") as su:
        data = json.load(su)
    return data

# repeat = 3
# while repeat != 0:
#     getHero(random.randint(1, 700))
#     repeat -= 1

info = readJson("heroes/Luke Campbell_id_417.json")
print(info)
