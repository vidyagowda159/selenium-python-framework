from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from .base_page import BasePage
from .inventory_page import InventoryPage


class LoginPage(BasePage):
    username_textbox = (By.ID, "user-name")
    password_textbox = (By.ID, "password")
    login_button = (By.ID, "login-button")

    def enter_username(self, username: str) -> None:
        self.enter_text(self.username_textbox, username)

    def enter_password(self, password: str) -> None:
        self.enter_text(self.password_textbox, password)

    def click_login(self) -> None:
        self.click_element(self.login_button)

    def login(self, username: str, password: str) -> InventoryPage:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return InventoryPage(self.driver)
