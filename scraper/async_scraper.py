import asyncio
import httpx
from bs4 import BeautifulSoup
from .utils import random_headers

async def fetch(client: httpx.AsyncClient, url: str) -> dict:
    try:
        r = await client.get(url, timeout=15)
        soup = BeautifulSoup(r.text, "html.parser")
        return {
            "url": url,
            "status": r.status_code,
            "title": soup.find("title").get_text(strip=True) if soup.find("title") else "",
        }
    except Exception as e:
        return {"url": url, "erro": str(e)}

async def scrape_em_massa(urls: list[str]) -> list[dict]:
    async with httpx.AsyncClient(headers=random_headers()) as client:
        tasks = [fetch(client, url) for url in urls]
        return await asyncio.gather(*tasks)