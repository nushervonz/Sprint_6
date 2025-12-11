import allure
from curl import *
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import PersonalData, RentData   

class TestOrder:

    @allure.title("Тест заказа с верхней кнопки <Заказать>")    
    def test_order_from_top_button(self,driver):
        main_page = MainPage(driver)
        main_page.click_on_order_button()
        order_page = OrderPage(driver)
        order_page.fill_order_form(PersonalData.username, PersonalData.usersurname, PersonalData.user_address,
                                   PersonalData.user_metro, PersonalData.user_phone)
        order_page.click_on_next_button()
        order_page.fill_rent_form_first_option(RentData.date1, RentData.comment1)
        order_page.click_on_order_button()
        order_page.click_on_yes_button()
        assert order_page.order_confirmed()
    
    @allure.title("Тест заказа с нижней кнопки <Заказать>")
    def test_order_from_bottom_button(self,driver):
        main_page = MainPage(driver)
        main_page.scroll_to_bottom_order_button()
        main_page.click_on_bottom_order_button()
        order_page = OrderPage(driver)
        order_page.fill_order_form(PersonalData.username2, PersonalData.usersurname2, PersonalData.user_address2,
                                   PersonalData.user_metro2, PersonalData.user_phone2)
        order_page.click_on_next_button()
        order_page.fill_rent_form_second_option(RentData.date2, RentData.comment2)
        order_page.click_on_order_button()
        order_page.click_on_yes_button()
        assert order_page.order_confirmed()
    