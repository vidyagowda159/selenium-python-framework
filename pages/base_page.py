from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

type Locator = tuple[str, str]  # newer syntax introduced in Python 3.12


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver

    def find_element(self, locator: Locator) -> WebElement:
        return self.driver.find_element(*locator)

    def find_elements(self, locator: Locator) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def enter_text(self, locator: Locator, text: str) -> None:
        self.find_element(locator).send_keys(text)

    def click_element(self, locator: Locator) -> None:
        self.find_element(locator).click()

    def is_visible(self, locator: Locator) -> bool:
        return self.find_element(locator).is_displayed()

    def get_text(self, locator: Locator) -> str:
        return self.find_element(locator).text

    def get_current_url(self) -> str:
        return self.driver.current_url
