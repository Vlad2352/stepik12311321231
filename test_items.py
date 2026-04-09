import pytest
from selenium.webdriver.common.by import By

def test_add_to_cart_button_is_present(browser):
    """
    Проверяет наличие кнопки добавления в корзину на странице товара.
    Тест запускается с параметром --language для проверки локализации.
    """
    # Открываем страницу товара
    browser.get('http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/')
    
    # Для визуальной проверки во время рецензирования (раскомментируйте при необходимости):
    # import time
    # time.sleep(30)
    
    # Уникальный селектор для кнопки "Добавить в корзину" на этой странице
    add_to_cart_button = browser.find_element(
        By.CSS_SELECTOR, 
        'button.btn.btn-add-to-basket'
    )
    
    # Проверяем, что кнопка отображается на странице
    assert add_to_cart_button.is_displayed(), \
        "Кнопка 'Добавить в корзину' не найдена или не видима на странице"
