from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.login_page import LoginPage

class ProductPage(BasePage):
    PRODUCT1 = (By.XPATH, '//div[text()="Sauce Labs Backpack"]')
    PRODUCT2 = (By.XPATH, '//div[text()="Sauce Labs Bike Light"]')

    def product1_details(self):
        self.click(self.PRODUCT1)

    def product2_details(self):
        self.click(self.PRODUCT2)