from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from base.base_class import Base


class Main_page(Base):
    """Page Object для главной страницы Citilink"""

    base_url = "https://www.citilink.ru/"

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    authorization_button = "(//div[@class = 'app-catalog-1ts79ul-Flex--StyledFlex eyflofv0'])[1]"
    popup_authorization_by_email_button = "//button[@class = 'app-catalog-2x7lp8-ButtonAsAnchor--StyledButtonAsAnchor-Button--StyledSwitcherButton ewnsik50']"
    email_field = "//input[@type = 'email']"
    password_field = "//input[@type = 'password']"
    login_submit_button = "//button[@class = 'e11203e30 app-catalog-n6znuz-Button--StyledButton-Button--Button ekx3zbi0']"
    catalog_menu_button = "(//a[@data-meta-name = 'DesktopHeaderFixed__catalog-menu'])"
    products_for_gamers_field = "(//div[contains(@class, 'MenuItem')][contains(., 'Товары для геймеров')])[2]"
    laptop_for_gamers = "(//a[@data-meta-name='DesktopMenu__sub-category'])[1]"

    # Getters
    def get_authorization_button(self):
        """Кнопка авторизации"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.authorization_button)))

    def get_popup_authorization_by_email_button(self):
        """Кнопка входа по email"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.popup_authorization_by_email_button)))

    def get_email_field(self):
        """Поле для email"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.email_field)))

    def get_password_field(self):
        """Поле для пароля"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.password_field)))

    def get_login_submit_button(self):
        """Кнопка подтверждения входа"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.login_submit_button)))

    def get_catalog_menu_button(self):
        """Кнопка каталога"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.catalog_menu_button)))

    def get_products_for_gamers_field(self):
        """Раздел 'Товары для геймеров'"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.products_for_gamers_field)))

    def get_laptop_for_gamers(self):
        """Категория 'Ноутбуки для геймеров'"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.laptop_for_gamers)))

    # Actions
    def click_authorization_button(self):
        """Клик по кнопке авторизации"""
        self.get_authorization_button().click()
        print("Click authorization button")

    def click_popup_authorization_by_email_button(self):
        """Клик по кнопке входа через email"""
        self.get_popup_authorization_by_email_button().click()
        print("Click authorization by email")

    def input_email_field(self, email):
        """Ввод email"""
        self.get_email_field().send_keys(email)
        print("Input Email")

    def input_password_field(self, password):
        """Ввод пароля"""
        self.get_password_field().send_keys(password)
        print("Input password")

    def click_login_submit_button(self):
        """Клик по кнопке входа"""
        self.get_login_submit_button().click()
        print("Click login")

    def click_catalog_menu_button(self):
        """Клик по кнопке каталога"""
        self.get_catalog_menu_button().click()
        print("Click catalog menu")

    def navigate_products_for_gamers_field(self):
        """Наведение на раздел 'Товары для геймеров'"""
        action_navigate = ActionChains(self.driver)
        action_navigate.move_to_element(self.get_products_for_gamers_field()).perform()
        print("Cursor on the field")

    def click_laptop_for_gamers(self):
        """Клик по категории 'Ноутбуки для геймеров'"""
        self.get_laptop_for_gamers().click()
        print("Click products laptops for gamers")

    # Methods
    """Данный метод нестабильный при частом входе в один и тот же аккаунт"""
    def authorization(self):
        """Авторизация пользователя"""
        self.driver.get(self.base_url)
        self.driver.maximize_window()
        self.click_authorization_button()
        self.click_popup_authorization_by_email_button()
        self.input_email_field("Put your Email")
        self.input_password_field("Put your password")
        self.click_login_submit_button()

    def go_to_catalog_laptop_for_gamers(self):
        """Переход в каталог ноутбуков для геймеров"""
        self.driver.get(self.base_url)
        self.driver.maximize_window()
        self.click_catalog_menu_button()
        self.navigate_products_for_gamers_field()
        self.click_laptop_for_gamers()