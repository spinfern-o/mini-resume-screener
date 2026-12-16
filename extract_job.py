import re
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright
from baml_client import b
from baml_client.types import JobCriterion

async def extract_job_from_url(url: str) -> list[JobCriterion]:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        try:
            page = await browser.new_page()
            await page.goto(url, wait_until="domcontentloaded")
            await page.wait_for_timeout(2000)
            html = await page.content()
        finally:
            await browser.close()
    
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()
    clean_text = soup.get_text(separator="\n", strip=True)

    start_pattern = re.compile(
        r"(?i)(key\s+(?:job\s+)?responsibilities|responsibilities|what\s+you(?:'ll|\s+will)\s+do|basic\s+qualifications|minimum\s+qualifications|qualifications|requirements)"
    )

    match = start_pattern.search(clean_text)
    relevant_text = clean_text[match.start():][:12000] if match else clean_text[:12000]

    result = await b.ExtractJobCriteria(relevant_text)
    return result