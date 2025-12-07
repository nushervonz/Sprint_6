import allure
from curl import *
from main_page import MainPage
from locators_of_main_page import MainPageLocators

class TestQuestions:
    @allure.title("Тест на проверку вопроса и ответа")
    def test_questions(self,driver):
        main_page = MainPage(driver)
        main_page.scrol_to_question()
        main_page.click_on_question()
        answer1 = main_page.get_text_of_element(MainPageLocators.ANSWER_0)
        assert answer1 == "Сутки — 400 рублей. Оплата курьеру — наличными или картой."