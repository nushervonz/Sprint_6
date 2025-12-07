import allure
from curl import *
from main_page import MainPage


class TestLogoSamokat:
    
    @allure.title("Тест логотипа Самоката")   
    def test_logo_samokat(self,driver):
        main_page = MainPage(driver)
        main_page.click_on_order_button()
        main_page.click_on_samokat_logo()
        expected_url = "https://qa-scooter.praktikum-services.ru/"
        assert main_page.is_on_main_page(expected_url)

class TestLogoYandex:
    
    @allure.title("Тест логотипа Яндекса")
    def test_logo_yandex(self,driver):
        main_page = MainPage(driver)
        main_page.click_on_yandex_logo()
        expected_url = "https://dzen.ru/?yredirect=true"
        assert main_page.is_on_main_page(expected_url)