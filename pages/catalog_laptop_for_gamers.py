from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from base.base_class import Base


class Catalog_laptop_for_gamers_page(Base):
    """Page Object для каталога ноутбуков для геймеров"""

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators
    button_all_filters = "//button[@class = 'e22t0ek0 app-catalog-bxoijy-Button--StyledButton-Button--Button ekx3zbi0']"
    price_max_slider = "(//div[@class= 'rc-slider-handle rc-slider-handle-2'])[2]"
    button_show_all_gpu = "(//div[@data-meta-name='FilterDropdown' and @data-meta-value='Модель видеокарты']//button[@data-meta-name='FilterGroup__show-all'])[2]"
    find_gpu_field = "//input[@class='app-catalog-nhbd05 ewc40ag0']"
    check_box_core_processor = "(//div[@data-meta-name = 'FilterLabel' and @data-meta-value = '24-ядерный'])[2]"
    check_box_gpu = "//span[@data-meta-name='FilterLabel__highlighted']"
    button_confirm_filters = "//button[@class = 'e11203e30 app-catalog-mecp4c-Button--StyledButton-Button--Button ekx3zbi0']"
    first_product = "//div[@class='app-catalog-18v0w1v-StyledName e17y4iou0']"
    button_add_to_cart = "//button[@class='e1yzfrwe0 app-catalog-10rqwk7-Button--StyledButton-Button--Button-StyledTabletActionButton ekx3zbi0']"
    button_go_to_cart = "//div[@class='app-catalog-k7pod1-Flex--StyledFlex']"

    # Getters
    def get_button_all_filters(self):
        """Кнопка 'Все фильтры'"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_all_filters)))

    def get_price_max_slider(self):
        """Слайдер максимальной цены"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.price_max_slider)))

    def get_button_show_all_gpu(self):
        """Кнопка 'Показать все видеокарты'"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_show_all_gpu)))

    def get_find_gpu_field(self):
        """Поле поиска видеокарты"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.find_gpu_field)))

    def get_check_box_core_processor(self):
        """Чекбокс выбора процессора"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.check_box_core_processor)))

    def get_check_box_gpu(self):
        """Чекбокс выбора GPU"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.check_box_gpu)))

    def get_button_confirm_filters(self):
        """Кнопка 'Применить фильтры'"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_confirm_filters)))

    def get_button_add_to_cart(self):
        """Кнопка 'Добавить в корзину'"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_add_to_cart)))

    def get_button_go_to_cart(self):
        """Кнопка 'Перейти в корзину'"""
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_go_to_cart)))

    # Actions
    def click_button_all_filters(self):
        """Клик по кнопке 'Все фильтры'"""
        self.get_button_all_filters().click()
        print("Button all filters clicked")

    def move_slider(self):
        """Перемещение слайдера цены"""
        actions = ActionChains(self.driver)
        actions.click_and_hold(self.get_price_max_slider()).move_by_offset(-100, 0).release().perform()
        print("Slider is moved")

    def click_get_check_box_core_processor(self):
        """Выбор процессора"""
        actions = ActionChains(self.driver)
        actions.move_to_element(self.get_check_box_core_processor()).perform()
        self.get_check_box_core_processor().click()
        print("Processor core selected")

    def click_button_show_all_gpu(self):
        """Открыть список видеокарт"""
        actions = ActionChains(self.driver)
        actions.move_to_element(self.get_button_show_all_gpu()).perform()
        self.get_button_show_all_gpu().click()
        print("Button show all is clicked")

    def input_find_gpu_field(self, gpu_name):
        """Ввод названия видеокарты"""
        self.get_find_gpu_field().send_keys(gpu_name)
        print("Input gpu name")

    def click_get_check_box_gpu(self):
        """Выбор GPU"""
        actions = ActionChains(self.driver)
        actions.move_to_element(self.get_check_box_gpu()).perform()
        self.get_check_box_gpu().click()
        print("GPU selected")

    def click_get_button_confirm_filters(self):
        """Применить фильтры"""
        actions = ActionChains(self.driver)
        actions.move_to_element(self.get_button_confirm_filters()).perform()
        self.get_button_confirm_filters().click()
        print("Filters applied")

    def click_get_button_add_to_cart(self):
        """Добавить товар в корзину"""
        element = self.get_button_add_to_cart()
        actions = ActionChains(self.driver)
        actions.scroll_by_amount(0, 200).pause(0.3).move_to_element(element).click().perform()
        print("The item has been added to the cart")

    def click_get_button_go_to_cart(self):
        """Перейти в корзину"""
        element = self.get_button_go_to_cart()
        actions = ActionChains(self.driver)
        actions.scroll_by_amount(0, 200).pause(0.3).move_to_element(element).click().perform()
        print("Go to cart")

    # Methods
    def check_catalog_laptop_for_gamers(self):
        """Применение фильтров и добавление ноутбука в корзину"""
        self.click_button_all_filters()
        self.move_slider()
        self.click_get_check_box_core_processor()
        self.click_button_show_all_gpu()
        self.input_find_gpu_field("NVIDIA GeForce RTX 5080 для ноутбуков - 16 ГБ")
        self.click_get_check_box_gpu()
        self.click_get_button_confirm_filters()
        self.assert_word(self.first_product, "24-ядерный")
        self.assert_word(self.first_product, "NVIDIA GeForce RTX 5080 для ноутбуков - 16 ГБ")
        self.click_get_button_add_to_cart()
        self.click_get_button_go_to_cart()