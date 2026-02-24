from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME_FIELD = (By.NAME, 'user-name')
    PASSWORD_FIELD = (By.NAME, 'password')
    LOGIN_BTN = (By.NAME, 'login-button')

    def login(self, username, password):
        self.write(self.USERNAME_FIELD, username)
        self.write(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BTN)