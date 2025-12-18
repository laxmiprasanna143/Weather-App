import requests

API_KEY = "4a7a2b985042be7198d1ccb0ec63df14"   # paste your key here
BASE_URL = "https://home.openweathermap.org/api_keys"

city = input("Enter city name: ").strip()

try:
    response = requests.get(
        BASE_URL,
        params={
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        },
        timeout=10
    )

    if response.status_code == 200:
        data = response.json()

        print("\n--- Weather Report ---")
        print("City:", city)
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Condition:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")

    else:
        print("\n❌ Error from API")
        print("Status Code:", response.status_code)
        print("Message:", response.json())

except requests.exceptions.RequestException as e:
    print("\n❌ Request Error")
    print(e)
