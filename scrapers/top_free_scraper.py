import pandas as pd
from bs4 import BeautifulSoup

from drivers.selenium_driver import get_driver
from utils.browser import scroll_page
from utils.parser import extract_apps
from config.settings import SCROLL_TOP_FREE, SCROLL_DELAY


TOP_FREE_CLASSES = {
                'VfPpkd-WsjYwc',
                'VfPpkd-WsjYwc-OWXEXe-INsAgc',
                'KC1dQ',
                'Usd1Ac',
                'AaN0Dd',
                'MPNOXb'
            }


def scrape_top_free(url: str) -> pd.DataFrame:
    driver = get_driver()
    driver.get(url)

    scroll_page(driver, SCROLL_TOP_FREE, SCROLL_DELAY)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    card_elements = soup.find_all('div', attrs={'role': 'listitem'})
    data = []

    for card in card_elements:
        children = card.find_all('div', recursive=False)   
        
        if children:
            first_child = children[0]
            classes = first_child.get('class', [])
            expected_classes = {
                'VfPpkd-WsjYwc',
                'VfPpkd-WsjYwc-OWXEXe-INsAgc',
                'KC1dQ',
                'Usd1Ac',
                'AaN0Dd',
                'MPNOXb'
            }
            actual_set = set(classes)
            if expected_classes.issubset(actual_set):
                apps_in_card = extract_apps(card)
                data.extend(apps_in_card) 
            else:
                continue

    driver.quit()
    return pd.DataFrame(data)
