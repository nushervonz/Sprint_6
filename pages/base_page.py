import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Подождать видимости элемента")
    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Скролл до элемента")
    def scroll_to_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        element.click()
    
    @allure.step("Получить текст элемента")
    def get_text_of_element(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        return element.text
    
    @allure.step("Ввести текст в поле ввода")
    def send_keys_to_input(self, locator, keys, timeout=10):
        element = self.wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(keys)
    
    @allure.step("Получить текущий URL страницы")
    def get_current_url(self):
        return self.driver.current_url
    
    @allure.step("Получить дескриптор текущего окна")
    def current_window_handle(self):
        return self.driver.current_window_handle

    @allure.step("Переключиться на указанное окно")
    def switch_to_window(self, window_handle):
        handles = self.driver.window_handles
        for handle in handles:
            if handle != window_handle:
                self.driver.switch_to.window(handle)
                break
    
    @allure.step("Проверить, что элемент отображается")
    def element_is_displayed(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        return element.is_displayed()
        