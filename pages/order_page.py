import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):

    def fill_first_page(self, data: dict):
        self.type(OrderPageLocators.NAME, data["name"])
        self.type(OrderPageLocators.SURNAME, data["surname"])
        self.type(OrderPageLocators.ADDRESS, data["address"])

        self.click(OrderPageLocators.METRO)
        self.click(OrderPageLocators.METRO_OPTION(data["metro"]))

        self.type(OrderPageLocators.PHONE, data["phone"])
        self.click(OrderPageLocators.NEXT_BUTTON)

    def fill_second_page(self, data: dict):
        self.type(OrderPageLocators.DATE, data["date"])

        self.click(OrderPageLocators.RENT)
        self.click(OrderPageLocators.RENT_OPTION(data["rent"]))

        if data["color"] == "black":
            self.click(OrderPageLocators.COLOR_BLACK)
        else:
            self.click(OrderPageLocators.COLOR_GREY)

        self.type(OrderPageLocators.COMMENT, data["comment"])
        self.click(OrderPageLocators.ORDER_BUTTON)
        self.click(OrderPageLocators.CONFIRM_YES)

    def is_success_modal_displayed(self) -> bool:
        title = self.find(OrderPageLocators.SUCCESS_TITLE)
        return title.is_displayed()
