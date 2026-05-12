import time
from selenium import webdriver

def visit_site():
    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5001/")

        driver.add_cookie({
            "name": "session",
            "value": "admin"
        })

        driver.get("http://127.0.0.1:5001/comments")

        print("[BOT] visited comments page")

        time.sleep(5)
    finally:
        driver.quit()

while True:
    visit_site()
    time.sleep(15)
y