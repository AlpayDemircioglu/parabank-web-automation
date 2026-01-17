from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class TestBasariliGiris():
    def __init__(self,driver):
        self.driver = driver
        self.driver.wait = WebDriverWait(driver,10)
    # LOCATERLAR
    username_secim_locater = (By.NAME, "username")
    password_secim_locater = (By.NAME, "password")
    login_giris_locater = (By.CLASS_NAME, "button")

    def test_basarili_giris_denemesi(self):
        self.driver.find_element(*self.username_secim_locater).send_keys("demo_user_123")
        self.driver.find_element(*self.password_secim_locater).send_keys("Test1234")
        self.driver.find_element(*self.login_giris_locater).click()

