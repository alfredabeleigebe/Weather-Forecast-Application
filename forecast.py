import requests
def get_coordinates(city_name):
    geo_code_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1"
    geo_response = requests.get(geo_code_url)
    geo_data = geo_response.json()
    if not geo_data.get("results"):
        print(f"Could not find {city_name}.")
        while geo_data.get("results") is None:
            city_name = input("Please enter a valid city name: ").capitalize()
            geo_code_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1"
            geo_response = requests.get(geo_code_url)
            geo_data = geo_response.json()
    forecast_latitude = geo_data["results"][0]["latitude"]
    forecast_longitude = geo_data["results"][0]["longitude"]
    forecast_url = f"https://api.open-meteo.com/v1/forecast?latitude={forecast_latitude}&longitude={forecast_longitude}&current=temperature_2m,relative_humidity_2m,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=auto"
    forecast_response = requests.get(forecast_url)
    forecast_data = forecast_response.json()
    print(f"The current temperature in {city_name} ({geo_data['results'][0].get('admin1', '')}) is {forecast_data['current']['temperature_2m']}°C.\nRelative humidity: {forecast_data['current']['relative_humidity_2m']}%\nWind speed: {forecast_data['current']['wind_speed_10m']} km/h\nToday's forecast: High {forecast_data['daily']['temperature_2m_max'][0]}°C, Low {forecast_data['daily']['temperature_2m_min'][0]}°C, Rain {forecast_data['daily']['precipitation_sum'][0]} mm\n---")
    return city_name

def run():
       print("Welcome to the Weather Forecast App!")
       try:
          city_name = input("Enter the city name: ").capitalize()
          if city_name:
               city_name = get_coordinates(city_name)
          elif not city_name:     
               print("City name cannot be empty.")
               return

       except ValueError:
            print("Invalid input. Please enter a valid city name.")
            return

       user_choice = input("To check for more results, under this city name click '1': \nTo check for another city click '2': ").capitalize()
       while user_choice not in ['1', '2']:
            user_choice = input("Invalid choice. Please enter '1' or '2': ")
       if user_choice == '1':
            geo_code_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=10"
            geo_response = requests.get(geo_code_url)
            geo_data = geo_response.json()
            if not geo_data.get("results"):
                      print(f"There arent any more results for {city_name}.")
                      return
            diverse=[]  
            for city in geo_data["results"]:
                 different_places = {"name": city["name"] + " " + city["country"], "admin1": city.get("admin1", ""), "latitude": city["latitude"], "longitude": city["longitude"]}
                 diverse.append(different_places)
            for place in diverse:
               url = f"https://api.open-meteo.com/v1/forecast?latitude={place['latitude']}&longitude={place['longitude']}&current=temperature_2m,relative_humidity_2m,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=auto"
               response = requests.get(url)
               data = response.json()
               print(f"The current temperature in {place['name']} ({place['admin1']}) is {data['current']['temperature_2m']}°C.\nRelative humidity: {data['current']['relative_humidity_2m']}%\nWind speed: {data['current']['wind_speed_10m']} km/h\nToday's forecast: High {data['daily']['temperature_2m_max'][0]}°C, Low {data['daily']['temperature_2m_min'][0]}°C, Rain {data['daily']['precipitation_sum'][0]} mm\n---")
       elif user_choice == '2':
            run()
run()
