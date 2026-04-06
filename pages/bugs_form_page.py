from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class BugsFormPage(BasePage):
    URL = "https://qa-practice.netlify.app/bugs-form"

    FIRST_NAME = (By.XPATH, "//label[contains(.,'First Name')]/following-sibling::input")
    LAST_NAME = (By.XPATH, "//label[contains(.,'Last Name')]/following-sibling::input")
    PHONE = (By.XPATH, "//label[contains(.,'Phone')]/following-sibling::input")
    COUNTRY = (By.TAG_NAME, "select")
    EMAIL = (By.XPATH, "//label[contains(.,'Email')]/following-sibling::input")
    PASSWORD = (By.XPATH, "//label[contains(.,'Password')]/following-sibling::input")
    TERMS = (By.XPATH, "//label[contains(.,'terms and conditions')]")
    REGISTER = (By.XPATH, "//button[contains(.,'Register')]")

    def load(self):
        self.open(self.URL)

    def fill_first_name(self, value):
        self.type(self.FIRST_NAME, value)

    def fill_last_name(self, value):
        self.type(self.LAST_NAME, value)

    def fill_phone(self, value):
        self.type(self.PHONE, value)

    def select_country(self, value):
        self.select_text(self.COUNTRY, value)

    def fill_email(self, value):
        self.type(self.EMAIL, value)

    def fill_password(self, value):
        self.type(self.PASSWORD, value)

    def accept_terms(self):
        self.js_click(self.TERMS)

    def submit(self):
        self.click(self.REGISTER)

    def complete_form(self, data):
        self.fill_first_name(data["first_name"])
        self.fill_last_name(data["last_name"])
        self.fill_phone(data["phone"])
        self.select_country(data["country"])
        self.fill_email(data["email"])
        self.fill_password(data["password"])
        self.accept_terms()