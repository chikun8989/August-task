import asyncio

import aiohttp

async def fetch(url, session):
    
    async with session.get(url) as response:
        return await response.text()
        
async def main():
    async with aiohttp.ClientSession() as session:
        task1 = fetch("https://api.github.com",session)
        task2 = fetch("https://api.facebook.com",session)
        
        result = await asyncio.gather(task1,task2)
        
        print(result)
        
asyncio.run(main())