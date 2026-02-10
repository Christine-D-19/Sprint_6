from selenium.webdriver.common.by import By


class MainPageLocators:
    ORDER_BUTTON_TOP = (By.XPATH, "//button[contains(@class,'Button_Button') and text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[contains(@class,'Button_Button') and text()='Заказать'])[2]")

    FAQ_QUESTION = lambda index: (By.ID, f"accordion__heading-{index}")
    FAQ_ANSWER = lambda index: (By.ID, f"accordion__panel-{index}")

    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class,'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class,'Header_LogoYandex')]")
