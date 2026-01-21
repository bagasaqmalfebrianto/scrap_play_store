import time

def scroll_page(driver, n_scroll=5, delay=3):
    for _ in range(n_scroll):
        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )
        time.sleep(delay)
