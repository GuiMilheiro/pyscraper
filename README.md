# 🕷️ pyscraper

> Toolkit para extração massiva de dados web e consumo de APIs REST.
> Reduz em ~80% o tempo de coleta manual com scraping assíncrono.

## Instalação

```bash
pip install git+https://github.com/GuiMilheiro/pyscraper
```

## Uso rápido

```python
from scraper.static import scrape_pagina
from scraper.async_scraper import scrape_em_massa
import asyncio

# Site estático
dados = scrape_pagina("https://exemplo.com")

# Em massa
urls = ["https://exemplo.com/1", "https://exemplo.com/2"]
resultados = asyncio.run(scrape_em_massa(urls))
```

## Funcionalidades
- Scraping de sites estáticos (BeautifulSoup)
- Scraping assíncrono em larga escala (httpx + asyncio)
- Sites com JavaScript (Playwright)
- Consumo de APIs REST com paginação automática
- Retry automático com backoff exponencial
- Rate limiting configurável

## Configuração
Copie `.env.example` para `.env` e ajuste as variáveis.

## Licença
MIT