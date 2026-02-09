from data.urls import BASE_URL, DZEN_URL_PART
from pages.main_page import MainPage


class TestLogos:

    def test_scooter_logo_opens_home(self, driver):
        page = MainPage(driver)
        page.open(BASE_URL)

        page.click_order_top()
        page.click_scooter_logo()

        assert driver.current_url == BASE_URL

    def test_yandex_logo_opens_dzen_in_new_tab(self, driver):
        page = MainPage(driver)
        page.open(BASE_URL)

        page.click_yandex_logo()

        driver.switch_to.window(driver.window_handles[-1])

        assert DZEN_URL_PART in driver.current_url
