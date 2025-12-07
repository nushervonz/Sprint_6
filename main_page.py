import allure
from base_page import BasePage
from locators_of_main_page import MainPageLocators


class MainPage(BasePage):
    @allure.step("Прокрутить до вопроса")
    def scrol_to_question(self):
        self.scroll_to_element(MainPageLocators.QUESTION_0)

    @allure.step("Кликнуть на вопрос")
    def click_on_question(self):
        self.click_on_element(MainPageLocators.QUESTION_0)

    @allure.step("Проверить текст ответа")
    def check_answer_text(self, expected_text):
        actual_text = self.get_text_of_element(MainPageLocators.ANSWER_0)
        return actual_text == expected_text
    
    @allure.step("Кликнуть на верхнюю кнопку Заказать")
    def click_on_order_button(self):
        self.click_on_element(MainPageLocators.TOP_ORDER_BUTTON)
    
    @allure.step("Кликнуть на логотип Самоката")
    def click_on_samokat_logo(self):
        self.click_on_element(MainPageLocators.SAMOKAT_LOGO)
    
    @allure.step("Кликнуть на логотип Яндекса")
    def click_on_yandex_logo(self):
        self.click_on_element(MainPageLocators.YANDEX_LOGO)

    @allure.step("Проверить, что на главной странице")
    def is_on_main_page(self, expected_url):
        return self.driver.current_url == expected_url
    
    