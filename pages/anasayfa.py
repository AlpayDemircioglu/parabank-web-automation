from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Anasayfa:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # LOCATORLAR

    basarili_kayit_oldunuz_mesaji_locater = (By.CSS_SELECTOR, "h1.title")

    anasayfadaki_kayit_ol_butonu_locater = (By.LINK_TEXT, "Register")

    first_name_kayit_locater = (By.ID, "customer.firstName")
    last_name_kayit_locater = (By.ID, "customer.lastName")
    adress_kayit_locater = (By.ID, "customer.address.street")
    city_kayit_locater = (By.ID, "customer.address.city")
    state_kayit_locater = (By.ID, "customer.address.state")
    zip_code_kayit_locater = (By.ID, "customer.address.zipCode")
    phone_kayit_locater = (By.ID, "customer.phoneNumber")
    ssn_kayit_locater = (By.ID, "customer.ssn")
    username_kayit_locater = (By.ID, "customer.username")
    password_kayit_locater = (By.ID, "customer.password")
    confirm_kayit_locater = (By.ID, "repeatedPassword")

    register_butonu_locater = (By.CSS_SELECTOR, 'input[value="Register"]')

    def basarili_kayit_denemesi(self):
        # Register linkini bekle ve  tıkla
        self.wait.until(
            EC.element_to_be_clickable(self.anasayfadaki_kayit_ol_butonu_locater)
        ).click()

        # Form yüklendi mi?
        self.wait.until(
            EC.visibility_of_element_located(self.first_name_kayit_locater)
        )

        self.driver.find_element(*self.first_name_kayit_locater).send_keys("Alpay")
        self.driver.find_element(*self.last_name_kayit_locater).send_keys("Demircioglu")
        self.driver.find_element(*self.adress_kayit_locater).send_keys("Demo Sokak")
        self.driver.find_element(*self.city_kayit_locater).send_keys("Istanbul")
        self.driver.find_element(*self.state_kayit_locater).send_keys("TR")
        self.driver.find_element(*self.zip_code_kayit_locater).send_keys("34000")
        self.driver.find_element(*self.phone_kayit_locater).send_keys("5555555555")
        self.driver.find_element(*self.ssn_kayit_locater).send_keys("123456")
        self.driver.find_element(*self.username_kayit_locater).send_keys("demo_user_123")
        self.driver.find_element(*self.password_kayit_locater).send_keys("Test1234")
        self.driver.find_element(*self.confirm_kayit_locater).send_keys("Test1234")

        self.driver.find_element(*self.register_butonu_locater).click()

        












































