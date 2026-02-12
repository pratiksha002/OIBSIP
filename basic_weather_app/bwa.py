import requests
city = input("ENTER A CITY:")
api_key = "e226d43610814ca3b6174117261002"
url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
response = requests.get(url)
data = response.json()

temperature = data["current"]["temp_c"]
condition = data["current"]["condition"]["text"]
humidity = data["current"]["humidity"]

print("\nWeather in", city)
print("Temperature in", city, "is", temperature, "°C")
print("Condition in", city, "is", condition)
print("Humidity in", city, "is", humidity, "%")