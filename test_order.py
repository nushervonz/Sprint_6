import allure
from curl import *
from main_page import MainPage
from order_page import OrderPage    
from data import PersonalData

class TestOrder:
    @allure.title("Тест оформления заказа")    
    def test_order(self,driver):
        main_page = MainPage(driver)
        main_page.click_on_order_button()
        order_page = OrderPage(driver)
        order_page.fill_order_form("Иван", "Иванов", "ул. Пушкина, д. Колотушкина", "Бульвар Рокоссовского", "+79991234567")
        order_page.click_on_next_button()
        order_page.fill_rent_form("19.12.2025", "Позвонить за 5 минут до приезда")
        order_page.click_on_order_button()
        order_page.confirm_order()
        confirmed_message = 'Заказ оформлен'
        assert confirmed_message in order_page.order_confirmed()