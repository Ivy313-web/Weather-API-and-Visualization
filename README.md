# Weather-API-and-Visualization
Weather conditions can be visualized by using the weather API and Matplotlib to create intuitive images.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Weather Data Visualization System
A Python-based technical project that integrates real-time weather data fetching via REST APIs with advanced data visualization using NumPy and Matplotlib.

This system translates raw JSON payloads into intuitive graphical insights, including temperature distributions, wind vectors (Polar coordinates), and atmospheric pressure comparisons.

Key Features

- Real-time Data Fetching: Utilizes OpenWeatherMap API to retrieve live meteorological data using both City Name and Geo-coordinates (Lat/Lon).
- Mathematical Visualization: * Polar Projections: Maps wind direction (degrees) into radians using NumPy for accurate polar plotting.
- Bar Analytics: Comparative analysis of current, feels-like, and extreme temperatures.
- Pressure Monitoring: Comparative visualization of Sea Level vs. Ground Level atmospheric pressure.
- Timezone Logic: Implements datetime and timezone offsets to ensure data reflects the local time of the queried city.

Technical Stack

- Language: Python 3.8
- Data Handling: requests, json
- Computation: NumPy (for trigonometric conversions)
- Visualization: Matplotlib (Pyplot, Polar Axis)
- Time Handling: datetime, timezone, timedelta

Project Structure
main.py: The core engine handling API requests, error handling for invalid locations, and data parsing.

graphics_weather.py: A dedicated visualization module that encapsulates plotting logic for better code maintainability.

Sample Outputs

- The system generates three distinct visual reports:
- Temperature Graph: A bar chart showing the thermal profile of the city.
- Wind Compass: A polar plot indicating wind speed and the specific angle of wind direction.
- Pressure Level: A labeled comparison of sea and ground level hPa.

How to Run

Ensure you have the required libraries installed:

pip install requests numpy matplotlib
Insert your OpenWeatherMap API key in main.py.

