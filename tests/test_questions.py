import pytest
import allure
from curl import *
from pages.main_page import MainPage
from data import AnswerData
class TestQuestions:
    
    @allure.title("Тест на раскрытие вопросов и проверку ответов")
    @pytest.mark.parametrize('question_number, answer_number, expected_text', AnswerData.answers)
    
    def test_questions_and_answers(self, driver, question_number, answer_number, expected_text):
        
        main_page = MainPage(driver)
        
        main_page.click_on_question(question_number)
        
        assert main_page.get_text_of_answer(answer_number, expected_text)