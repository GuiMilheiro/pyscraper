import requests
from .utils import random_headers

def buscar_todos(base_url: str, token: str = None, params: dict = None) -> list[dict]:
    headers = random_headers()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    todos = []
    pagina = 1

    while True:
        p = {"page": pagina, "per_page": 100, **(params or {})}
        r = requests.get(base_url, headers=headers, params=p, timeout=10)
        r.raise_for_status()
        dados = r.json()
        if not dados:
            break
        todos.extend(dados)
        pagina += 1
        print(f"Página {pagina} — {len(todos)} registros")

    return todos