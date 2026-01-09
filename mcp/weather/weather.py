import os
import httpx

class WeatherService:
    def __init__(self) -> None:
        api_key = os.getenv('WEATHER_API_KEY')
        if not api_key:
            raise RuntimeError('WEATHER_API_KEY is not set')

        self.client = httpx.AsyncClient(base_url='https://api.weatherapi.com/v1', params={'key': api_key})

    async def get_weather(self, location: str) -> dict:
        response = await self.client.get('/current.json', params={'q': location, 'aqi': 'yes'})
        response.raise_for_status()
        data = response.json()
        try:
            return_data = {
                'temp_c': data['current']['temp_c'],
                'temp_f': data['current']['temp_f'],
                'condition': data['current']['condition']['text'],
                'wind_mph': data['current']['wind_mph'],
                'wind_kph': data['current']['wind_kph'],
                'wind_degree': data['current']['wind_degree'],
                'wind_dir': data['current']['wind_dir'],
                'humidity': data['current']['humidity'],
                'cloud': data['current']['cloud'],
                'uv': data['current']['uv'],
                'air_quality': data['current']['air_quality']
            }
            return return_data
        except Exception:
            return data
