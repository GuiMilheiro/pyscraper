import requests
from bs4 import BeautifulSoup
from .utils import safe_get, random_delay

def scrape_pagina(url: str, seletor: str = "body") -> list[dict]:
    response = safe_get(requests.Session(), url)
    soup = BeautifulSoup(response.text, "html.parser")
    elementos = soup.select(seletor)
    return [{"texto": el.get_text(strip=True), "html": str(el)} for el in elementos]

def scrape_multiplas_paginas(base_url: str, total_paginas: int, seletor: str = "body") -> list[dict]:
    todos = []
    session = requests.Session()
    for pagina in range(1, total_paginas + 1):
        url = f"{base_url}?page={pagina}"
        response = safe_get(session, url)
        soup = BeautifulSoup(response.text, "html.parser")
        itens = soup.select(seletor)
        todos.extend([{"pagina": pagina, "texto": el.get_text(strip=True)} for el in itens])
        random_delay()
    return todos