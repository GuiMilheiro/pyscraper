from playwright.sync_api import sync_playwright

def scrape_com_js(url: str, seletor: str, aguardar: str = None) -> list[dict]:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        if aguardar:
            page.wait_for_selector(aguardar)
        else:
            page.wait_for_load_state("networkidle")
        itens = page.query_selector_all(seletor)
        dados = [{"texto": i.inner_text()} for i in itens]
        browser.close()
        return dados