import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    def click_order_top(self):
        self.click(MainPageLocators.ORDER_BUTTON_TOP)

    def click_order_bottom(self):
        self.click(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def open_faq_answer(self, index: int):
        self.click(MainPageLocators.FAQ_QUESTION(index))

    def get_faq_answer_text(self, index: int) -> str:
        return self.find(MainPageLocators.FAQ_ANSWER(index)).text

    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)
