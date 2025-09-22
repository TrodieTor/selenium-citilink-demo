from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base


class Checkout_page(Base):
    """Page Object для страницы оформления заказа"""

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    field_name = "//input[@name='firstName']"
    field_lastname = "//input[@name='lastName']"
    field_phone = "//input[@name='phone']"
    delivery_button = ("//label[@class='elaacyp0 euonzdo0 css-1dp05yb-Label--Label-RadioButton--StyledRadioButton"
                       "-RadioButton--StyledRadioButtonComponent-withRadioContext--isItemDisabled e1qcyipg0']")
    street_field = "//input[@name='street']"
    house_number_field = "//input[@name='courier-delivery-new-address-form_house']"
    email_field = "//input[@name='email']"

    # Getters
    def get_field_name(self):
        """Поле ввода имени"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.field_name)))

    def get_field_lastname(self):
        """Поле ввода фамилии"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.field_lastname)))

    def get_field_phone(self):
        """Поле ввода телефона"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.field_phone)))

    def get_delivery_button(self):
        """Кнопка выбора доставки"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.delivery_button)))

    def get_street_field(self):
        """Поле ввода улицы"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.street_field)))

    def get_house_number_field(self):
        """Поле ввода номера дома"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.house_number_field)))

    def get_email_field(self):
        """Поле ввода email"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.email_field)))

    # Actions
    def input_field_name(self, name):
        """Ввод имени"""
        self.get_field_name().send_keys(name)
        print("Input name")

    def input_field_lastname(self, lastname):
        """Ввод фамилии"""
        self.get_field_lastname().send_keys(lastname)
        print("Input lastname")

    def input_field_phone(self, phone):
        """Ввод телефона"""
        self.get_field_phone().send_keys(phone)
        print("Input phone")

    def click_delivery_button(self):
        """Клик по кнопке выбора доставки"""
        self.get_delivery_button().click()
        print("Delivery button is clicked")

    def input_street_field(self, street):
        """Ввод улицы"""
        self.get_street_field().send_keys(street)
        print("Input street")

    def input_house_number_field(self, house):
        """Ввод номера дома"""
        self.get_house_number_field().send_keys(house)
        print("Input house")

    def input_email_field(self, email):
        """Ввод email"""
        self.get_email_field().send_keys(email)
        print("Input Email")

    # Methods
    def check_checkout_page(self):
        """Проверка оформления заказа с тестовыми данными"""
        self.input_field_name("Test")
        self.input_field_lastname("Testovich")
        self.click_delivery_button()
        self.input_street_field("Test str")
        self.input_house_number_field("88")
        self.input_email_field("test@test.com")