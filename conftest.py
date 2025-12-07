import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from curl import *


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    
    prefs = {
    "profile.default_content_setting_values.cookies": 2
    }
    options.add_experimental_option("prefs", prefs)
    browser = webdriver.Chrome(options=options)
    browser.get(main_site)
    yield browser
    browser.quit()
