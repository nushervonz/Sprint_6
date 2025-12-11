import allure
from pages.base_page import BasePage
from locators.locators_of_order_page import OrderPageLocators
from selenium.webdriver.common.by import By

class OrderPage(BasePage):

    @allure.step("Заполнить форму заказа")
    def fill_order_form(self, name, surname, address, metro, phone):
        self.send_keys_to_input(OrderPageLocators.NAME_INPUT, name)
        self.send_keys_to_input(OrderPageLocators.SURNAME_INPUT, surname)
        self.send_keys_to_input(OrderPageLocators.ADDRESS_INPUT, address)
        self.click_on_element(OrderPageLocators.METRO_INPUT)
        self.send_keys_to_input(OrderPageLocators.METRO_INPUT, metro)
        popup_locator = OrderPageLocators.metro_option(metro)
        self.click_on_element(popup_locator)
        self.send_keys_to_input(OrderPageLocators.PHONE_INPUT, phone)

    @allure.step("Кликнуть на кнопку Далее")    
    def click_on_next_button(self):
        self.click_on_element(OrderPageLocators.NEXT_BUTTON)  

    @allure.step("Заполнить форму аренды самоката - вариант 1")    
    def fill_rent_form_first_option(self, date, comment):
        self.send_keys_to_input(OrderPageLocators.RECEIVE_DATE_INPUT, date)
        self.click_on_element(OrderPageLocators.RECEIVE_DATE_OPTION1) 
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_INPUT)
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_INPUT_OPTION1)
        self.click_on_element(OrderPageLocators.COLOR_CHECKBOX_BLACK)
        self.send_keys_to_input(OrderPageLocators.COMMENT_INPUT, comment)

    
    @allure.step("Заполнить форму аренды самоката - вариант 2")    
    def fill_rent_form_second_option(self, date, comment):
        self.send_keys_to_input(OrderPageLocators.RECEIVE_DATE_INPUT, date)
        self.click_on_element(OrderPageLocators.RECEIVE_DATE_OPTION2) 
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_INPUT)
        self.click_on_element(OrderPageLocators.RENTAL_PERIOD_INPUT_OPTION2)
        self.click_on_element(OrderPageLocators.COLOR_CHECKBOX_GREY)
        self.send_keys_to_input(OrderPageLocators.COMMENT_INPUT, comment)


    @allure.step("Кликнуть на кнопку Заказать")    
    def click_on_order_button(self):
        self.click_on_element(OrderPageLocators.ORDER_BUTTON)
    
    @allure.step("Подтвердить заказ")
    def click_on_yes_button(self):
        self.click_on_element(OrderPageLocators.YES_BUTTON)
    
    @allure.step("Проверить оформление заказа")
    def order_confirmed(self): 
        return self.element_is_displayed(OrderPageLocators.CONFIRM_MESSAGE)