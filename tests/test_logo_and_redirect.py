import allure
from curl import *
from pages.main_page import MainPage

class TestLogoSamokat:
    
    @allure.title("Тест логотипа Самоката")   
    def test_logo_samokat_goes_to_expected_url(self,driver):
        main_page = MainPage(driver)
        main_page.click_on_order_button()
        main_page.click_on_samokat_logo()
        expected_url = main_site
        assert main_page.is_on_main_page(expected_url)

class TestLogoYandex:
    
    @allure.title("Тест логотипа Яндекса")
    def test_logo_yandex_redirects_to_dzen_in_new_window(self,driver):
        main_page = MainPage(driver)
        main_page.click_on_yandex_logo()
        dzen_handle = main_page.get_dzen_page_handle()
        main_page.switch_to_new_window(dzen_handle)
        assert dzen_site in main_page.is_on_dzen_page() 