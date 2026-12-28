# weather-api-integration
# Weather API Integration

A simple Python-based weather application that retrieves and displays current weather information for a user-specified city using the Open-Meteo API.

## Features

- Accepts a city name as user input.
- Retrieves geographical coordinates using the Open-Meteo Geocoding API.
- Fetches current weather information using the Open-Meteo Forecast API.
- Displays temperature, humidity, wind speed and weather conditions.
- Handles invalid city names and API connection errors.

## Technologies Used

- **Python** – Main programming language.
- **Requests** – For sending HTTP requests to the APIs.
- **Open-Meteo API** – For retrieving geographical and weather information.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Obsidian8921/weather-api-integration.git
```

### 2. Navigate to the Project Directory

```bash
cd weather-api-integration
```

### 3. Install the Required Dependency

```bash
pip install requests
```

## How to Run

Run the following command in your terminal:

```bash
python main.py
```

Enter the name of the city when prompted.

The application will retrieve and display the current weather information for the selected city.

## API Used

This project uses the following Open-Meteo APIs:

- **Geocoding API:** https://geocoding-api.open-meteo.com/
- **Weather Forecast API:** https://api.open-meteo.com/

Open-Meteo provides weather data without requiring an API key.

## Project Structure

```text
weather-api-integration/
│
├── main.py
├── .env.example
├── .gitignore
└── README.md
```

## Error Handling

The application includes basic error handling for:

- Invalid or unrecognised city names.
- Network connection issues.
- Unsuccessful API requests.
