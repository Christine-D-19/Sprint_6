import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        with allure.step(f"Открыть страницу: {url}"):
            self.driver.get(url)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        with allure.step(f"Клик по элементу {locator}"):
            self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, value):
        with allure.step(f"Ввод '{value}' в поле {locator}"):
            el = self.find(locator)
            el.clear()
            el.send_keys(value)
            return el
