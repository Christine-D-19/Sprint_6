import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data.urls import BASE_URL
from data.order_data import ORDER_DATA


ENTRY_POINTS = [
    "top",
    "bottom"
]


class TestOrder:

    @pytest.mark.parametrize("entry", ENTRY_POINTS)
    @pytest.mark.parametrize("data", ORDER_DATA)
    def test_order_flow_positive(self, driver, entry, data):
        main = MainPage(driver)
        main.open(BASE_URL)

        if entry == "top":
            main.click_order_top()
        else:
            main.click_order_bottom()

        order = OrderPage(driver)
        order.fill_first_page(data)
        order.fill_second_page(data)

        assert order.is_success_modal_displayed()
