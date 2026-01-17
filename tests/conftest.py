import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://parabank.parasoft.com/parabank/index.htm;jsessionid=1400F2C5E71F5962BE904FD412C7089B")
    driver.maximize_window()
    yield driver
    driver.quit()
