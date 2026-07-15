import requests
import json
import pandas as pd
import matplotlib.pyplot as plt

# URL = "https://api.open-meteo.com/v1/forecast"
# params = {
#     "latitude" : 50.91194,
#     "longitude" : 34.80333,
#     "current_weather" : "true"
# }
#
# response = requests.get(URL, params=params)
# if response.status_code == 200:
#     print("Дані отримано")
# else:
#     print(f"Дані не отримано, код помилки {response.status_code}")
#
# data_weather = response.json()
# print(json.dumps(data_weather, indent=4))

URL = "https://api.open-meteo.com/v1/forecast"
params = {
     "latitude" : 50.4501,
     "longitude" : 30.5234,
     "hourly" : "temperature_2m,wind_speed_10m"
}
response = requests.get(URL, params=params)
data_weather = response.json()
raw_data=response.json()
# for i in range(5):
#     print(data_weather["hourly"]["time"][i], data_weather["hourly"]["temperature_2m"][i])
data_weather=pd.DataFrame(raw_data["hourly"])
# temp_more_20 = data_weather[ data_weather["temperature_2m"] >20 ]
# temp_more_20.to_csv("temp_more_than_20.csv", index=False)
# print(temp_more_20)
# print(data_weather.describe())

fig, aboba = plt.subplots()
aboba.plot(data_weather["time"], data_weather["temperature_2m"], marker="o", color="purple")
aboba.set_title("Показники температури")
aboba.set_xlabel("Час")
aboba.set_ylabel("Температура")
plt.show()