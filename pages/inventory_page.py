from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage


class InventoryPage(BasePage):
    products_title = By.CLASS_NAME, "title"
    app_logo = By.CLASS_NAME, "app_logo"
    burger_icon = By.ID, "react-burger-menu-btn"
    shopping_cart_icon = By.CLASS_NAME, "shopping_cart_link"
    inventory_list = By.CLASS_NAME, "inventory_list"
    inventory_item = By.CLASS_NAME, "inventory_item"
    logout_button = By.ID, "logout_sidebar_link"

    # Page title displays Products.
    def get_product_title(self) -> str:
        return self.get_text(self.products_title)

    # Burger (menu) button is visible.
    def is_menu_bar_visible(self) -> bool:
        return self.is_visible(self.burger_icon)

    # Shopping cart icon is visible.
    def is_shopping_cart_icon_visible(self) -> bool:
        return self.is_visible(self.shopping_cart_icon)

    # App logo is visible.
    def is_app_logo_visible(self) -> bool:
        return self.is_visible(self.app_logo)

    # Inventory list is displayed.
    def is_inventory_list_displayed(self) -> bool:
        return self.is_visible(self.inventory_list)

    # At least one inventory item is present.
    def get_inventory_items(self) -> list[WebElement]:
        return self.find_elements(self.inventory_item)

    def open_menu(self) -> None:
        self.click_element(self.burger_icon)

    # Logout option is available after opening the menu.
    def is_logout_option_visible(self) -> bool:
        wait_ = WebDriverWait(self.driver, 60)
        element = wait_.until(EC.visibility_of_element_located(self.logout_button))
        return element.is_displayed()
