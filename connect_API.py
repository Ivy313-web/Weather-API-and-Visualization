import requests
API_KEY = 'OPEN_WEATHER_API'#find the API key in .env file
import graphics_weather

while True:
    def get_location(API_KEY, location):
        url = f'https://api.openweathermap.org/data/2.5/weather?q={location}&appid={API_KEY}'
        response = requests.get(url)
        data = response.json()
        try:
            if data['message']:
                return None
        except:
            lat = data['coord']['lat']
            lon = data['coord']['lon']
            return f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}'


    def get_weather():
        while True:
            location = input('Enter the location where you want to search the weather: ').lower().strip()
            valid_location = get_location(API_KEY, location)
            if valid_location is not None:
                return valid_location
            else:
                print('Invalid location')


    response = requests.get(get_weather())
    data = response.json()
    status = data['weather'][0]['description']
    true_temp = round(data['main']['temp'] - 273.15, 2)
    feel_like = round(data['main']['feels_like'] - 273.15, 2)
    min_temp = round(data['main']['temp_min'] - 273.15, 2)
    max_temp = round(data['main']['temp_max'] - 273.15, 2)
    sea_level = data['main']['sea_level']
    grnd_level = data['main']['grnd_level']
    wind_speed = data['wind']['speed']
    wind_deg = data['wind']['deg']
    clouds_percent = data['clouds']['all']
    city_name = data['name']
    today_dt = data['dt']
    temps = {
        'Current temp': true_temp,
        'Feels like': feel_like,
        'Min temp': min_temp,
        'Max temp': max_temp,
    }
    timezone_offset = data['timezone']

    print(status, true_temp, feel_like, min_temp, max_temp, sea_level, grnd_level, wind_speed, wind_deg, clouds_percent,
          city_name)
    graphics_weather.temperture_graph(temps, timezone_offset, today_dt, status,city_name)
    graphics_weather.wind_picture(wind_speed, wind_deg)
    graphics_weather.sea_grnd_graph(sea_level, grnd_level)
    while True:
        ask = input('Do you want to check again? Y/N: ').lower().strip()
        if ask == 'y':
            get_weather()
        elif ask == 'n':
            print('Thank you for your using')
            break
        else:
            print('Please tell me only y or n')
            continue

    break
