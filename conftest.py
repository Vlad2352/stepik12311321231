import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    """Добавляет параметр --language в командную строку pytest"""
    parser.addoption(
        '--language',
        action='store',
        default='en',
        help='Language for the interface (e.g., en, es, fr, ru)'
    )

@pytest.fixture(scope='function')
def browser(request):
    """Фикстура для создания и закрытия браузера с настройкой языка"""
    language = request.config.getoption('--language')
    
    options = Options()
    # Устанавливаем язык интерфейса для Chrome
    options.add_argument(f'--lang={language}')
    options.add_experimental_option('prefs', {
        'intl.accept_languages': language
    })
    
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(10)
    
    yield browser
    
    browser.quit()
