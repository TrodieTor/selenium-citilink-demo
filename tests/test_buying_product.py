from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from pages.main_page import Main_page
from pages.catalog_laptop_for_gamers import Catalog_laptop_for_gamers_page
from pages.order_page import Order_page
from pages.checkout_page import Checkout_page


def test_buying_a_gaming_laptop_without_authorization(set_up):
    """Тест покупки игрового ноутбука без авторизации"""

    options = webdriver.ChromeOptions()
    options.add_argument('--incognito')
    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install())
    )

    # Переход в каталог ноутбуков для геймеров
    mp = Main_page(driver)
    mp.go_to_catalog_laptop_for_gamers()

    # Применение фильтров и добавление ноутбука в корзину
    clfg = Catalog_laptop_for_gamers_page(driver)
    clfg.check_catalog_laptop_for_gamers()

    # Проверка страницы заказа и переход к оформлению
    op = Order_page(driver)
    op.check_order_page()

    # Заполнение формы чекаута
    cp = Checkout_page(driver)
    cp.check_checkout_page()