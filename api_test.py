# import requests
# url = "https://jsonplaceholder.typicode.com/posts?userId=1"#https://jsonplaceholder.typicode.com/posts?userId=1
#                                                             #└────────────── endpoint ──────────────┘└ parameter ┘
# response=requests.get(url)
# print(response.status_code)
# print(response.json())
# '''?--->query parameters start here
# latitude=19.07<--parameter 1
# &<--separates parameters
# longitude=72.88<--parameter 2
# ?latitude=19.07&longitude=72.88 is called the query string
# latitude=19.07 longitude=72.88 both are query parameters
# '''

# THis the method to separate the endpoint from the query parameters
# url = "https://jsonplaceholder.typicode.com/posts"
# params={
#     "userId":2
# }
# response = requests.get(url,params=params)
# print(response.status_code)
# print(response.json())



# url = "https://api.open-meteo.com/v1/forecast"

# params = {
#     "latitude": 19.07283,
#     "longitude": 72.88261,
#     "current": "temperature_2m"
# }

# response = requests.get(url, params=params)

# print(response.status_code)

# data = response.json()

# #print(data)

# temperature = data['current'] ['temperature_2m']
# print(temperature)


# import requests
# city = "Mumbai"
# url = "https://geocoding-api.open-meteo.com/v1/search"
# params = {
#     "name": city,#Name: Search for the city
#     "count": 1#count : gives us only the first result 
# }
# response = requests.get(url,params=params)
# print(response.status_code)
# data=response.json()
# print(data)

# latitude = data['results'][0]['latitude']
# longitude = data['results'][0]['longitude']
# print(longitude)
# print(latitude)



import requests

def get_coordinates(city):
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
    geocoding_params = {"name": city, "count": 1}

    try:
        response = requests.get(geocoding_url, params=geocoding_params, timeout=5)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Unable to connect to the geocoding service.\nError: {e}")
        return None, None

    if "results" not in data or not data["results"]:
        print(f"No city found with the name '{city}'.")
        return None, None

    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]
    print(f"Latitude: {latitude}")
    print(f"Longitude: {longitude}")
    
    return latitude, longitude


def get_weather(lat, lon):
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m"
    }

    try:
        response = requests.get(weather_url, params=weather_params, timeout=5)
        response.raise_for_status()
        weather_data = response.json()
        
        temperature = weather_data["current"]["temperature_2m"]
        print(f"Temperature: {temperature} °C")
        return temperature
    except requests.exceptions.RequestException as e:
        print(f"Unable to connect to the weather service.\nError: {e}")
        return None


# Main execution flow
city = input("Enter the name of the city: ")
lat, lon = get_coordinates(city)

# Check if valid coordinates were returned
if lat is not None and lon is not None:
    get_weather(lat, lon)


# import requests
# url = "https://this-is-not-a-real-api-example.com"

# try:
#     response = requests.get(url, timeout=5)
#     response.raise_for_status()

#     print("Request successful!")
#     print(response.status_code)

# except requests.exceptions.RequestException as e:
#     print("Request failed!")
#     print(e)