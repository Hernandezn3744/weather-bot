# Daily Weather & NASA APOD Email Automation

A Python script that fetches local weather and NASA's Astronomy Picture of the Day, automated to run daily via cron and delivered straight to your inbox.

## What It Does

- Fetches current weather conditions for your ZIP code (temperature, humidity, wind, sunrise/sunset)
- Gets NASA's Astronomy Picture of the Day with description
- Runs automatically on a schedule via crontab
- Emails the report to you using mailutils

## Why I Built This

This project demonstrates practical automation skills by combining API integration, task scheduling, and email delivery - all essential tools for real-world development and testing workflows.

Built with assistance from Claude AI to learn API integration, error handling, and Linux automation.

## Setup

### Prerequisites

- Python 3.6+
- See requirements.txt for package
- Linux/Unix system with cron
- mailutils (for email functionality)

### Installation

1. **Clone the repository**

2. **Install Python dependencies**
- See requirements.txt

3. **Install mailutils** (if not already installed)
   ```bash
   # Ubuntu/Debian
   sudo apt-get install mailutils
   
   # macOS
   brew install mailutils
   ```

4. **Get your API keys**
   - OpenWeather API: [https://openweathermap.org/api](https://openweathermap.org/api) (free tier available)
   - NASA API: [https://api.nasa.gov/](https://api.nasa.gov/) (instant approval, also free)

5. **Create your `.env` file**

   Edit `.env`:
   ```
   OPENWEATHER_API_KEY=your_openweather_key_here
   NASA_API_KEY=your_nasa_key_here
   ZIP_CODE=your_zip_code
   ```

## Usage

### Run Manually

Test the script first, you should see output like:
```
Weather Report for Your City
========================================
Temperature: 72°F (Feels like: 70°F)
Conditions: Clear sky
Humidity: 45%
Wind Speed: 5.2 mph
Sunrise: 06:45 AM
Sunset: 07:30 PM

NASA Astronomy Picture of the Day
========================================
Date: 2025-10-24
Title: The Horsehead Nebula
Type: Image
URL: https://...
Description:
[NASA's description of the astronomical phenomenon]
```

### Automate with Cron

Set up the script to run daily and email you the results.

1. **Make the script executable** (optional but cleaner)
   ```bash
   chmod +x main.py
   ```

2. **Edit your crontab**
   ```bash
   crontab -e
   ```

3. **Add a cron job**
   
   Run daily at 8 AM and email results:
   ```bash
   0 8 * * * /usr/bin/python3 /full/path/to/your/main.py | mail -s "Daily Weather & NASA APOD" your-email@example.com
   ```
   
   **Note:** Replace `/full/path/to/your/main.py` with the actual path to your script.

4. **Verify it's scheduled**
   ```bash
   crontab -l
   ```

### Cron Schedule Examples

```bash
# Every day at 8 AM
0 8 * * * /path/to/script | mail -s "Subject" email@example.com

# Every day at 6 AM and 6 PM
0 6,18 * * * /path/to/script | mail -s "Subject" email@example.com

# Every Monday at 9 AM
0 9 * * 1 /path/to/script | mail -s "Subject" email@example.com
```

## Technical Details

**APIs Used:**
- OpenWeather API for real-time weather data
- NASA APOD API for astronomy content

**Automation Stack:**
- Python for data fetching and formatting
- Cron for scheduling
- Mailutils for email delivery

**Key Features:**
- Environment variable management for secure API key storage
- Comprehensive error handling and logging
- Unix timestamp conversion for readable sunrise/sunset times
- Formatted reports for easy readability

## Project Structure

```
weather-nasa-automation/
├── main.py              # Main script
├── README.md            # You are here
├── LICENSE              # MIT License
├── .gitignore           # Keep .env private
└── .env                 # Your actual keys (not tracked by git)
```

## Security Note

The `.env` file contains your API keys and is included in `.gitignore` to prevent accidental exposure. Never commit API keys to version control!

## Skills Demonstrated

- **API Integration**: Working with external APIs and handling responses
- **Automation**: Scheduling tasks with cron
- **Error Handling**: Implementing try-catch blocks and logging
- **Environment Management**: Secure credential handling with dotenv
- **Linux Tools**: Using mailutils and cron for practical automation
- **Version Control**: Git/GitHub workflow and best practices

## License

MIT

## Acknowledgments

Built with assistance from Claude AI and DeepSeek to learn API integration, automation, and deployment best practices.
