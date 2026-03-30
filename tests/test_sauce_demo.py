import pytest
from pages.login_page import SauceDemoPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def test_sauce_demo_flow(driver):
    page = SauceDemoPage()

    # Step 1 & 2: Login and verify SWAG LABS
    page.login(driver, "standard_user", "secret_sauce")
    assert "Swag Labs" in page.verify_swag_labs(driver)

    # Step 3: Add item to cart
    page.add_item_to_cart(driver)

    # Step 4: Click cart and verify navigation
    page.open_cart(driver)
    assert "cart" in driver.current_url.lower()
    time.sleep(3)

    # Step 5: Logout
    driver.back()  # go back to inventory page
    page.open_menu(driver)
    time.sleep(3)
    page.logout(driver)

    assert "saucedemo" in driver.current_url.lower()