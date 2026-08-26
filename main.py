import requests

weather_descriptions = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",

    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}

weather_icons = {
    0: "☀️",   # Clear sky
    1: "🌤️",  # Mainly clear
    2: "⛅",   # Partly cloudy
    3: "☁️",   # Overcast
    45: "🌫️", 48: "🌫️",  # Fog
    51: "🌧️", 53: "🌧️", 55: "🌧️", 56: "🌧️", 57: "🌧️",  # Drizzle
    61: "🌧️", 63: "🌧️", 65: "🌧️", 66: "🌧️", 67: "🌧️",  # Rain
    71: "❄️", 73: "❄️", 75: "❄️", 77: "❄️",              # Snow
    80: "🌧️", 81: "🌧️", 82: "🌧️",                     # Rain showers
    85: "❄️", 86: "❄️",                                # Snow showers
    95: "⛈️", 96: "⛈️", 99: "⛈️"                      # Thunderstorm
}

def get_coordinates(city):
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
    geocoding_params = {"name": city, "count": 5}
    try:
        response = requests.get(geocoding_url, params=geocoding_params, timeout=5)
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.RequestException as e:
        print(f"Unable to connect to the geocoding service.\nError: {e}")
        return None

    if "results" not in data or not data["results"]:
        print(f"No city found with the name '{city}'.")
        return None

    return data['results']

def get_weather_descriptions(weather_code):
    return weather_descriptions.get(weather_code, "Unknown weather")

def get_weather(lat, lon):
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,precipitation,cloud_cover,is_day,wind_direction_10m",
        "daily": "temperature_2m_max,temperature_2m_min,weather_code,precipitation_probability_max",
        "timezone": "auto"
             }
    try:
        response = requests.get(weather_url, params=weather_params, timeout=5)
        response.raise_for_status()
        weather_data = response.json()
        if "current" not in weather_data or "daily" not in weather_data:
            print("Weather data is incomplete.")
            return None
        
        current = weather_data['current']
        daily = weather_data['daily']
        if current.get("temperature_2m") is None:
            print("Temperature data is unavailable.")
            return None
        dates = daily['time']
        max_temp = daily["temperature_2m_max"]
        min_temp = daily["temperature_2m_min"]
        codes = daily['weather_code']
        rain_probs = daily['precipitation_probability_max']
        temperature = current["temperature_2m"]
        rel_humidity = current['relative_humidity_2m']
        app_temp = current['apparent_temperature']
        weather_code = current['weather_code']
        description = get_weather_descriptions(weather_code)
        wind_speed = current['wind_speed_10m']
        ppt = current['precipitation']
        cloud_cover = current['cloud_cover']
        is_day =  current['is_day']
        time = current['time']
        wind_direction = current['wind_direction_10m']
        return (temperature, rel_humidity, app_temp, weather_code, wind_speed, description, 
                ppt, cloud_cover, is_day, time, wind_direction,
                dates[:5],max_temp[:5],min_temp[:5],codes[:5],
                rain_probs[:5])
    except KeyError as e:
        print(f"Weather data is missing an expected field: {e}")
        return None
    
    except requests.exceptions.RequestException as e:
        print(f"Unable to connect to the weather service.\nError: {e}")
        return None

def unit_conversion(temperature, app_temp, max_temp, min_temp ):
    #temp, app_temp = temperature
    print("In which unit you want to see the temperature:")
    print("1. Celsius")
    print("2. Fahrenheit")
    while True:
        try:
            unit_choice = int(input("Enter your choice: "))
        except ValueError:
            print("The choice should be an integer only")
        else:
            if unit_choice<1 or unit_choice>2:
                print("Choice should be between 1 and 2 only")
                continue
            if unit_choice == 1:
                unit = "°C"  
                return temperature,app_temp, max_temp, min_temp ,unit
            elif unit_choice == 2:
                unit = "°F"
                temp_f = round((temperature * 9/5) + 32, 1) if temperature is not None else "N/A"
                app_temp_f = round((app_temp * 9/5) + 32, 1)
                max_f = [round((t * 9/5) + 32, 1) if t is not None else "N/A" for t in max_temp]
                min_f = [round((t * 9/5) + 32, 1) if t is not None else "N/A" for t in min_temp]
                return temp_f, app_temp_f, max_f, min_f, unit
            

def display_weather(weather, country, name, converted_temp, apptemp, max_temps, min_temps, unit):
    (
        temperature, rel_humidity, app_temp, weather_code, wind_speed, 
        description, ppt, cloud_cover, is_day, time, wind_direction,
        dates, _, _, codes, rain_probs
    ) = weather
   
    print(f"Location: {name}, {country}")          
    print(f"Temperature: {converted_temp}{unit} ")
    print(f"Relative humidity: {rel_humidity} %")
    print(f"Apparent Temperature: {apptemp}{unit} ")
    print(f"Wind Speed: {wind_speed} km/hr")
    print(f"Condition: {description}")
    print(f"Precipitation: {ppt}mm")
    print(f"Cloud Cover : {cloud_cover}")
    print("Day") if is_day == 1 else print("Night")
    print(f"The time is : {time}")
    direction = get_wind_direction(wind_direction)
    print(f"The wind direction is : {wind_direction} ({direction})")
    print("\n--- 5-DAY FORECAST ---")
    for date, h_temp, l_temp, code, prob in zip(dates, max_temps, min_temps, codes, rain_probs):
        cond = get_weather_descriptions(code)
        icon = get_weather_icon(code)
        print(f"{date}\nHigh: {h_temp}{unit}\nLow: {l_temp}{unit}\nRain: {prob}%\n{icon} {cond}")
        print()
    print("================================")

def get_wind_direction(deg):
    deg = deg % 360  # Keeps degree within 0 - 359 range

    if deg >= 337.5 or deg < 22.5:
        return "North"
    elif 22.5 <= deg < 67.5:
        return "Northeast"
    elif 67.5 <= deg < 112.5:
        return "East"
    elif 112.5 <= deg < 157.5:
        return "Southeast"
    elif 157.5 <= deg < 202.5:
        return "South"
    elif 202.5 <= deg < 247.5:
        return "Southwest"
    elif 247.5 <= deg < 292.5:
        return "West"
    elif 292.5 <= deg < 337.5:
        return "Northwest"

def get_weather_icon(weather_code):
    return weather_icons.get(weather_code, "❓")

while True:
    try:
        print("================================")
        print("        WEATHER APP             ")
        print("================================")
        print("1. Check Weather")
        print("2. Exit")

        user_choice = int(input("Enter your choice: "))

    except ValueError:
        print("The input should be 1 or 2 only")

    else:
        if user_choice == 1:
            city = input("Enter the name of the city: ")
            res = get_coordinates(city)

            if res is not None:

                # If only one city is found, select it automatically
                if len(res) == 1:
                    selected_city = res[0]

                # If multiple cities are found, ask the user to select one
                else:
                    print(f"Which {city} do you want to select?")

                    for i, item in enumerate(res, start=1):
                        name = item.get('name', 'Unknown city')
                        admin = item.get('admin1', '')
                        country = item.get('country', '')

                        if admin:
                            location_str = f"{name}, {admin}, {country}"
                        else:
                            location_str = f"{name}, {country}"

                        print(f"{i}. {location_str}")

                    while True:
                        try:
                            choice = int(
                                input(
                                    f"Enter your choice between 1 to {len(res)}: "
                                )
                            )
                        except ValueError:
                            print("Please enter integer only")
                        else:
                            if choice < 1 or choice > len(res):
                                print(
                                    f"Please enter between 1 to {len(res)} only"
                                )
                                continue
                            break

                    selected_city = res[choice - 1]

                # Get selected city's information
                lat = selected_city.get("latitude")
                lon = selected_city.get("longitude")
                country = selected_city.get(
                    "country", "Unknown Country"
                )
                name = selected_city.get(
                    "name", "Unknown City"
                )

                weather = get_weather(lat, lon)

                if weather is not None:
                    temperature = weather[0]
                    app_temp = weather[2]
                    max_temp = weather[12]
                    min_temp = weather[13]

                    converted_temp, apptemp, max_temps, min_temps, unit = (
                        unit_conversion(
                            temperature,
                            app_temp,
                            max_temp,
                            min_temp
                        )
                    )

                    display_weather(
                        weather,
                        country,
                        name,
                        converted_temp,
                        apptemp,
                        max_temps,
                        min_temps,
                        unit
                    )

                else:
                    print("Unable to retrieve weather information.")

        elif user_choice == 2:
            print("The program has been terminated")
            break

        else:
            print("Please enter 1 or 2 only")