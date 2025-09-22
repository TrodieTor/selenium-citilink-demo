from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base


class Order_page(Base):
    """Страница оформления заказа"""

    def __init__(self, driver):
        """Инициализация драйвера"""
        super().__init__(driver)
        self.driver = driver

    # Locators
    product_title_name = "//span[@class='ProductTitle_Name__d5BYT ProductTitle_isCollapsed__4IU_l']"
    button_go_to_checkout_button = "//button[@class='e11203e30 css-fi4v85-Button--StyledButton-Button--Button ekx3zbi0']"
    button_continue_as_guest = "//button[@class='e11203e30 css-10hmcp9-Button--StyledButton-Button--Button ekx3zbi0']"

    # Getters
    def get_button_go_to_checkout_button(self):
        """Возвращает кнопку «Перейти к чекауту»"""
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.button_go_to_checkout_button))
        )

    def get_button_continue_as_guest(self):
        """Возвращает кнопку «Продолжить как гость»"""
        return WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.XPATH, self.button_continue_as_guest))
        )

    # Actions
    def click_button_go_to_checkout_button(self):
        """Нажимает кнопку «Перейти к чекауту»"""
        self.get_button_go_to_checkout_button().click()
        print("Button go to checkout is clicked")

    def click_button_continue_as_guest(self):
        """Нажимает кнопку «Продолжить как гость»"""
        self.get_button_continue_as_guest().click()
        print("Button continue as guest is clicked")

    # Methods
    def check_order_page(self):
        """Проверка страницы заказа и переход к чекауту"""
        self.assert_word(self.product_title_name, "24-ядерный")
        self.assert_word(self.product_title_name, "NVIDIA GeForce RTX 5080 для ноутбуков - 16 ГБ")
        self.click_button_go_to_checkout_button()
        self.click_button_continue_as_guest()