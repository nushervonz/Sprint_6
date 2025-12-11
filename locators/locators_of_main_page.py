from selenium.webdriver.common.by import By


class MainPageLocators:
    
    TOP_ORDER_BUTTON = (By.XPATH, ".//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']")
    SAMOKAT_LOGO = (By.XPATH, ".//a[@class='Header_LogoScooter__3lsAR']")
    YANDEX_LOGO = (By.XPATH, ".//a[@class='Header_LogoYandex__3TSOI']")
    BOTTOM_ORDER_BUTTON = (By.XPATH, ".//div[@class='Home_FinishButton__1_cWm']/button[text()='Заказать']")
    DZEN_LOGO = (By.XPATH, "//*[@id='dzen-header']/div[1]/a")  

    @staticmethod
    def question_number(number):
        return By.ID, f"accordion__heading-{number}"
    
    @staticmethod
    def answer_number(number):
        return By.ID, f"accordion__panel-{number}"
    
    