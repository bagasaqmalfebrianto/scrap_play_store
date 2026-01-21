import pandas as pd
from bs4 import BeautifulSoup

from drivers.selenium_driver import get_driver
from utils.browser import scroll_page
from utils.parser import extract_apps
from config.settings import SCROLL_SEARCH, SCROLL_DELAY


def scrape_search(url: str) -> pd.DataFrame:
    driver = get_driver()
    driver.get(url)

    scroll_page(driver, SCROLL_SEARCH, SCROLL_DELAY)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    cards = soup.find_all("div", jsname="O2DNWb")

    data = []
    for card in cards:
        data.extend(extract_apps(card))

    driver.quit()
    return pd.DataFrame(data)
