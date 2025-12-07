import allure
from base_page import BasePage
from locators_of_order_page import OrderPageLocators
from selenium.webdriver.common.by import By

class OrderPage(BasePage):

    @allure.step("Заполнить форму заказа")
    def fill_order_form(self, name, surname, address, metro, phone):
        self.send_keys_to_input(OrderPageLocators.NAME_INPUT, name)
        self.send_keys_to_input(OrderPageLocators.SURNAME_INPUT, surname)
        self.send_keys_to_input(OrderPageLocators.ADDRESS_INPUT, address)
        self.click_on_element(OrderPageLocators.METRO_INPUT)
        self.send_keys_to_input(OrderPageLocators.METRO_INPUT, metro)
        popup_locator = (By.XPATH, f"//div[contains(text(),'{metro}')]")
        self.click_on_element(popup_locator)
        self.send_keys_to_input(OrderPageLocators.PHONE_INPUT, phone)

    @allure.step("Кликнуть на кнопку Далее")    
    def click_on_next_button(self):
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)  

    @allure.step("Заполнить форму аренды")    
    def fill_rent_form(self, date, comment):
        self.send_keys_to_input(OrderPageLocators.RECEIVE_DATE_INPUT, date)
        self.click_on_element(OrderPageLocators.RECEIVE_DATE_OPTION)  # Закрыть календарь
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_INPUT)
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_INPUT_OPTION)
        self.click_on_element(OrderPageLocators.COLOR_CHECKBOX_BLACK)
        self.send_keys_to_input(OrderPageLocators.COMMENT_INPUT, comment)

    @allure.step("Кликнуть на кнопку Заказать")    
    def click_on_order_button(self):
        self.click_on_element(OrderPageLocators.ORDER_BUTTON)
    
    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.YES_BUTTON)
    
    @allure.step("Проверить оформление заказа")
    def order_confirmed(self):
        self.get_attribute_of_element(OrderPageLocators.CONFIRM_MESSAGE, "text")
    
    