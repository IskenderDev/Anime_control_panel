import aiohttp
API_URL = 'https://69ea108415c7e2d5126940d5.mockapi.io/anime'
API_URL_FAV = 'https://69ea108415c7e2d5126940d5.mockapi.io/fav_anime'

async def get_all_anime():
    async with aiohttp.ClientSession() as session:
        async with session.get(API_URL) as resp:
            data = await resp.json()
            return data

async def add_anime(anime_data):
    async with aiohttp.ClientSession() as session:
        async with session.post(API_URL, data=anime_data) as resp:
            data = await resp.json()
            return data

async def add_anime_fav(anime_data):
    async with aiohttp.ClientSession() as session:
        async with session.post(API_URL_FAV, data=anime_data) as resp:
            data = await resp.json()
            return data
