from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By


class Base:
    """Базовый класс для всех Page Object"""

    def __init__(self, driver):
        """Инициализация драйвера"""
        self.driver = driver

    def assert_word(self, xpath, expected_text, timeout=15):
        """Проверка, что в элементе содержится ожидаемый текст"""

        def text_in_element(driver):
            try:
                element = driver.find_element(By.XPATH, xpath)
                value = element.text.strip().replace("\n", " ")
                if expected_text in value:
                    return element
                return False
            except:
                return False

        element = WebDriverWait(self.driver, timeout).until(text_in_element)
        value_word = element.text.strip().replace("\n", " ")
        print("Good value word")
        print("Expected:", expected_text)
        print("Actual  :", value_word)
