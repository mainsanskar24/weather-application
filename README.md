# 🌤️ Weather Application

A console-based Python weather application that uses the Open-Meteo API to retrieve current weather conditions and a 5-day forecast for a selected city.

## Features

* 🔎 Search for a city by name
* 🌍 Select between multiple cities with the same name
* 📍 Automatically select the city when only one result is found
* 🌡️ Display current temperature
* 🥵 Display apparent/feels-like temperature
* 💧 Display relative humidity
* 💨 Display wind speed and direction
* 🌧️ Display current precipitation
* ☁️ Display cloud cover
* 🌞 Display day/night status
* 🕐 Display local time of the selected location
* 🌦️ Display weather conditions with weather icons
* 📅 Display a 5-day weather forecast
* 🌡️ Celsius and Fahrenheit support
* 🌧️ Display precipitation probability for forecast days
* ⚠️ Handle invalid user input
* 🌐 Handle API connection errors
* 🔍 Handle cities that cannot be found
* 🛡️ Handle incomplete or unexpected API responses
* 🧭 Convert wind direction from degrees to compass directions

## Technologies Used

* Python
* Requests
* Open-Meteo API

## Requirements

* Python 3.x
* `requests` library

Install the required Python package:

```bash
pip install -r requirements.txt
```

## How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Open the project folder

```bash
cd weather-application
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## How It Works

1. Enter the name of a city.
2. The application uses the Open-Meteo Geocoding API to find matching locations.
3. If multiple locations have the same name, the application displays the available locations for selection.
4. If only one location is found, it is selected automatically.
5. The selected location's latitude and longitude are sent to the Open-Meteo Weather API.
6. The application retrieves current weather information and a 5-day forecast.
7. The user can choose between Celsius and Fahrenheit.
8. The weather information is displayed in the console.

## Weather Information

The application displays:

### Current Weather

* Temperature
* Apparent temperature
* Relative humidity
* Wind speed
* Wind direction
* Weather condition
* Precipitation
* Cloud cover
* Day/Night status
* Local time

### 5-Day Forecast

* Date
* Maximum temperature
* Minimum temperature
* Precipitation probability
* Weather condition
* Weather icon

## API

This project uses the [Open-Meteo API](https://open-meteo.com/) for weather and geocoding data.

The application uses:

* Open-Meteo Geocoding API for searching cities
* Open-Meteo Forecast API for current weather and daily forecast data

No API key is required.

## Example

```text
================================
        WEATHER APP
================================
1. Check Weather
2. Exit
Enter your choice: 1

Enter the name of the city: Mumbai

In which unit you want to see the temperature:
1. Celsius
2. Fahrenheit
Enter your choice: 1

Location: Mumbai, India
Temperature: 28.4°C
Relative humidity: 77 %
Apparent Temperature: 32.4°C
Wind Speed: 14.6 km/hr
Condition: Light drizzle
Precipitation: 0.1mm
Cloud Cover: 50
Day
The time is: 2026-08-26T16:00
The wind direction is: 273 (West)

--- 5-DAY FORECAST ---

2026-08-26
High: 29.1°C
Low: 26.1°C
Rain: 100%
🌧️ Moderate drizzle
```

## Error Handling

The application handles several common errors, including:

* Invalid menu input
* Invalid city selection
* Invalid temperature unit selection
* City not found
* Geocoding API connection failure
* Weather API connection failure
* Missing weather data
* Missing expected API fields
* Unexpected API responses

## Project Structure

```text
weather-application/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Project Status

**Completed ✅**

This project was created as a console-based Python project to practice:

* Python functions
* Lists and dictionaries
* Loops and conditional statements
* User input validation
* Exception handling
* API requests
* JSON data handling
* Working with external APIs
* Temperature conversion
* Processing and displaying API data

## Future Improvements

Possible future improvements could include:

* Hourly forecast
* Sunrise and sunset information
* Better console UI
* Weather history
* GUI version
* More detailed weather statistics

---

Made with Python 🐍
