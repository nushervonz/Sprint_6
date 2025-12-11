from selenium.webdriver.common.by import By

class OrderPageLocators:
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    RECEIVE_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RECEIVE_DATE_OPTION1 = (By.XPATH, "//*[@id='root']/div/div[2]/div[2]/div[1]/div[2]/div[2]/div/div/div[2]/div[2]/div[3]/div[5]")
    RECEIVE_DATE_OPTION2 = (By.XPATH, "//*[@id='root']/div/div[2]/div[2]/div[1]/div[2]/div[2]/div/div/div[2]/div[2]/div[3]/div[6]")
    RENTAL_PERIOD_INPUT = (By.XPATH, "//div[@class='Dropdown-placeholder'][text()='* Срок аренды']")
    RENTAL_PERIOD_INPUT_OPTION1 = (By.XPATH, "//div[@class='Dropdown-option'][text()='двое суток']")
    RENTAL_PERIOD_INPUT_OPTION2 = (By.XPATH, "//div[@class='Dropdown-option'][text()='трое суток']")
    COLOR_CHECKBOX_GREY = (By.ID, "grey") 
    COLOR_CHECKBOX_BLACK = (By.ID, "black")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']/button[2]")
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")
    CONFIRM_MESSAGE = (By.XPATH, "//div[text()='Заказ оформлен']")
    
    @staticmethod
    def metro_option(metro_name):
        return By.XPATH, f"//div[contains(text(),'{metro_name}')]"
    

