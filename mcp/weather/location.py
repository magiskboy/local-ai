import os
import httpx


class LocationService:
    def __init__(self) -> None:
        api_key = os.getenv('GEOAPIFY_API_KEY')
        if not api_key:
            raise RuntimeError('GEOAPIFY_API_KEY is not set')
        self.client = httpx.AsyncClient(base_url='https://api.geoapify.com', params={'apiKey': api_key})

    async def get_location(self) -> dict:
        response = await self.client.get('/v1/ipinfo')

        response.raise_for_status()
        data = response.json()
        return {
            'city': data.get('city'),
            'continent': data.get('continent'),
            'country': data.get('country'),
            'subdivisions': data.get('subdivisions'),
            'state': data.get('state')
        }
