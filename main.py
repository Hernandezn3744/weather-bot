import requests
import logging
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set up basic logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# get nasa's picture of the day
def get_apod(api_key):
    """
    Fetch NASA's Astronomy Picture of the Day.
    
    Args:
        api_key (str): NASA API key
    
    Returns:
        str: Formatted APOD report
    """
    base_url = "https://api.nasa.gov/planetary/apod"
    
    params = {
        'api_key': api_key
    }
    
    logging.info("Fetching NASA Astronomy Picture of the Day...")
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract relevant information
        title = data['title']
        date = data['date']
        explanation = data['explanation']
        media_type = data['media_type']
        url = data['url']
        
        # Create report
        report = f"""
NASA Astronomy Picture of the Day
{'=' * 40}
Date: {date}
Title: {title}
Type: {media_type.capitalize()}
URL: {url}

Description:
{explanation}
"""
        
        logging.info("APOD data retrieved successfully")
        return report
        
    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to fetch APOD data: {e}")
        return None

# get weather function
def get_weather_report(zip_code, api_key):
    """
    Fetch weather data from OpenWeather API and create a brief report.
    
    Args:
        zip_code (str): ZIP code with optional country code (e.g., "10001" or "10001,US")
        api_key (str): OpenWeather API key
    
    Returns:
        str: Formatted weather report
    """
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'zip': zip_code,
        'appid': api_key,
        'units': 'imperial'  # Use 'metric' for Celsius
    }
    
    logging.info(f"Fetching weather data for ZIP code {zip_code}...")
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract relevant information
        location = data['name']
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description']
        wind_speed = data['wind']['speed']
        
        # Convert sunrise and sunset from Unix timestamp to readable time
        sunrise_timestamp = data['sys']['sunrise']
        sunset_timestamp = data['sys']['sunset']
        sunrise = datetime.fromtimestamp(sunrise_timestamp).strftime('%I:%M %p')
        sunset = datetime.fromtimestamp(sunset_timestamp).strftime('%I:%M %p')
        
        # Create report
        report = f"""
Weather Report for {location}
{'=' * 40}
Temperature: {temp}°F (Feels like: {feels_like}°F)
Conditions: {description.capitalize()}
Humidity: {humidity}%
Wind Speed: {wind_speed} mph
Sunrise: {sunrise}
Sunset: {sunset}
"""
        
        logging.info("Weather data retrieved successfully")
        return report
        
    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to fetch weather data: {e}")
        return None

def main():
    # Get API key and ZIP code from environment variables
    OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
    ZIP_CODE = os.getenv("ZIP_CODE")
    NASA_API_KEY = os.getenv("NASA_API_KEY")
    
    # check for openweather key
    if not OPENWEATHER_API_KEY:
        logging.error("API key not found. Please set OPENWEATHER_API_KEY environment variable.")
        return
    
    # check for zip code
    if not ZIP_CODE:
        logging.error("ZIP code not found. Please set ZIP_CODE environment variable.")
        return
    
    # check for nasa apod key
    if not NASA_API_KEY:
        logging.error("NASA API key missing. Please set NASA_API_KEY environment variable.")
        return
    
    # generate report and nasa's apod
    report = get_weather_report(ZIP_CODE, OPENWEATHER_API_KEY)
    pic = get_apod(NASA_API_KEY)

    # print report
    if report:
        print(report)
        print(pic)
    else:
        print("Could not generate weather report. Check logs for details.")

if __name__ == "__main__":
    main()