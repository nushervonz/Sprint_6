import allure
from pages.base_page import BasePage
from locators.locators_of_main_page import MainPageLocators    


class MainPage(BasePage):
    

    @allure.step("Кликнуть на вопрос")
    def click_on_question(self, question_number):
        question_locator = MainPageLocators.question_number(question_number)
        self.scroll_to_element(question_locator)
        self.click_on_element(question_locator)
    

    @allure.step("Проверить текст ответа")
    def get_text_of_answer(self, answer_number, expected_text):
        answer_locator = MainPageLocators.answer_number(answer_number)
        actual_text = self.get_text_of_element(answer_locator)
        return actual_text == expected_text        
    
    @allure.step("Кликнуть на верхнюю кнопку Заказать")
    def click_on_order_button(self):
        self.click_on_element(MainPageLocators.TOP_ORDER_BUTTON)
    
    @allure.step("Прокрутить до нижней кнопки Заказать")
    def scroll_to_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
 
    @allure.step("Кликнуть на нижнюю кнопку Заказать")
    def click_on_bottom_order_button(self):
        self.click_on_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
    
    @allure.step("Кликнуть на логотип Самоката")
    def click_on_samokat_logo(self):
        self.click_on_element(MainPageLocators.SAMOKAT_LOGO)
    
    @allure.step("Кликнуть на логотип Яндекса")
    def click_on_yandex_logo(self):
        self.click_on_element(MainPageLocators.YANDEX_LOGO)

    @allure.step("Проверить, что на главной странице")
    def is_on_main_page(self, url):
        return self.get_current_url() == url 

    @allure.step("Получить дескриптор окна страницы Дзен")    
    def get_dzen_page_handle(self):
        return self.current_window_handle()
    
    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self, window_handle):
        self.switch_to_window(window_handle)
    
    @allure.step("Проверить, что на странице Дзен")
    def is_on_dzen_page(self):
        self.wait_for_element(MainPageLocators.DZEN_LOGO)
        return self.get_current_url()