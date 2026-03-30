from selenium.webdriver.common.by import By
from utils.common_utils import *

class SauceDemoPage:

    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_btn = (By.ID, "login-button")

    swag_label = (By.CLASS_NAME, "app_logo")

    add_to_cart_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")

    menu_btn = (By.ID, "react-burger-menu-btn")
    logout_btn = (By.ID, "logout_sidebar_link")

    def login(self, driver, user, pwd):
        enter_text(driver, self.username, user)
        enter_text(driver, self.password, pwd)
        click_element(driver, self.login_btn)

    def verify_swag_labs(self, driver):
        return get_text(driver, self.swag_label)

    def add_item_to_cart(self, driver):
        click_element(driver, self.add_to_cart_btn)

    def open_cart(self, driver):
        click_element(driver, self.cart_icon)

    def open_menu(self, driver):
        click_element(driver, self.menu_btn)

    def logout(self, driver):
        click_element(driver, self.logout_btn)