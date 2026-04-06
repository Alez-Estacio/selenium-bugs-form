from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.bugs_form_page import BugsFormPage
from data.test_data import FORM_DATA


def test_register_form():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    try:
        form_page = BugsFormPage(driver)
        form_page.load()
        form_page.complete_form(FORM_DATA)

        # Verificaciones simples antes del submit
        assert form_page.get_value(form_page.LAST_NAME) == FORM_DATA["last_name"]
        assert form_page.get_value(form_page.PHONE) == FORM_DATA["phone"]
        assert form_page.get_value(form_page.EMAIL) == FORM_DATA["email"]

        # Envío del formulario
        form_page.submit()

    finally:
        driver.quit()