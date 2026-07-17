import requests
import sys

def main():
    while True:
        print("\n1. Sprawdź pogodę w twoim mieście")
        print("2. Sprawdź najwyższą temperaturę w twoim kraju")
        print("3. Sprawdź prognoze w twoim mieście na najbliższe 3 dni")
        print("4. Wyjdź")

        try:
            user_choice = int(input("\nWybierz opcję: "))
        except ValueError:
            print("Wybierz poprawną opcję")
            continue

        if user_choice < 1 or user_choice > 4:
            print("Wybierz poprawną opcję")
            continue

        if user_choice == 1:
            town_weather()
            continue

        if user_choice == 2:
            country_highest_temp()
            continue

        if user_choice == 3:
            three_day_forecast()

        if user_choice == 4:
            break


def get_coordinates(place):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={place}&count=1&language=pl&format=json"

    data = checking_response(url)

    if "results" not in data:
        sys.exit("Błąd danych")

    return data["results"][0]["latitude"], data["results"][0]["longitude"]


def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"

    data = checking_response(url)

    if "current_weather" not in data:
        sys.exit("Błąd danych")

    return data["current_weather"]["temperature"]



def town_weather():
    user_town = input("\nW jakim mieście sprawdzić pogodę: ")
    latitude, longitude = get_coordinates(user_town)
    town_temperature = get_weather(latitude, longitude)
    print(f"\nTemperatura w mieście {user_town} wynosi {town_temperature} stopni celsjusza")


def country_highest_temp():
    poland = ["Warszawa", "Poznań", "Kraków", "Gdańsk", "Szczecin", "Bydgoszcz", "Wrocław"]
    current_highest = -100
    city_with_highest = None
    for city in poland:
        latitude, longitude = get_coordinates(city)
        city_temperature = get_weather(latitude, longitude)
        if city_temperature > current_highest:
            current_highest = city_temperature
            city_with_highest = city

    print(f"Najwyższa temperatura w Polsce wynosi {current_highest} stopni celsjusza w mieście {city_with_highest}")





def three_day_forecast():
    user_city = input("\nPrognoza 3 dniowa w mieście: ")
    latitude, longitude = get_coordinates(user_city)

    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=temperature_2m_max%timezone=auto"

    data = checking_response(url)

    if "daily" not in data:
        sys.exit("Błąd danych")

    print(f'\nJutro: {data["daily"]["temperature_2m_max"][0]} stopni celsjusza\n'
          f'Pojutrze: {data["daily"]["temperature_2m_max"][1]} stopni celsjusza\n'
          f'Za 3 dni: {data["daily"]["temperature_2m_max"][2]} stopni celsjusza\n')


def checking_response(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        sys.exit("Błąd połączenia")



if __name__ == "__main__":
    main()

