from selenium.webdriver.common.by import By


class MainPageLocators:
    QUESTION_0 = (By.ID, "accordion__heading-0")
    ANSWER_0 = (By.XPATH, "//*[@id='accordion__panel-0']/p")
    QUESTION_1= (By.ID, "accordion__heading-1")
    TOP_ORDER_BUTTON = (By.XPATH, ".//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']")
    SAMOKAT_LOGO = (By.XPATH, ".//a[@class='Header_LogoScooter__3lsAR']")
    YANDEX_LOGO = (By.XPATH, ".//a[@class='Header_LogoYandex__3TSOI']")