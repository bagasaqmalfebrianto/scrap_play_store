import pandas as pd
from bs4 import BeautifulSoup

from drivers.selenium_driver import get_driver
from utils.browser import scroll_page
from utils.parser import extract_apps
from config.settings import SCROLL_SIMILAR, SCROLL_DELAY


SIMILAR_CLASSES = {
    'VfPpkd-WsjYwc','VfPpkd-WsjYwc-OWXEXe-INsAgc',
    'KC1dQ','Usd1Ac','AaN0Dd','Y8RQXd'
}


def scrape_similar(url: str) -> pd.DataFrame:
    driver = get_driver()
    driver.get(url)

    scroll_page(driver, SCROLL_SIMILAR, SCROLL_DELAY)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    cards = soup.select("div[role='listitem']")

    data = []
    for card in cards:
        first = card.find("div", recursive=False)
        if not first:
            continue
        if not SIMILAR_CLASSES.issubset(set(first.get("class", []))):
            continue

        data.extend(extract_apps(card))

    driver.quit()
    return pd.DataFrame(data)
