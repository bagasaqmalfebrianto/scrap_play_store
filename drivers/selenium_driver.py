from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import subprocess

def get_driver(headless=True):
    options = Options()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--log-level=3")
    options.add_argument("--disable-logging")

    options.add_experimental_option(
        "excludeSwitches",
        ["enable-logging"]
    )

    service = Service(
        ChromeDriverManager().install(),
        log_output=subprocess.DEVNULL  # ⬅️ WAJIB
    )

    return webdriver.Chrome(
        service=service,
        options=options
    )
