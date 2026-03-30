from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

TIMEOUT = 10

def wait_for_element_visible(driver, locator):
    return WebDriverWait(driver, TIMEOUT).until(
        EC.visibility_of_element_located(locator)
    )

def wait_for_element_clickable(driver, locator):
    return WebDriverWait(driver, TIMEOUT).until(
        EC.element_to_be_clickable(locator)
    )

def enter_text(driver, locator, value):
    element = wait_for_element_visible(driver, locator)
    element.clear()
    element.send_keys(value)

def click_element(driver, locator):
    element = wait_for_element_clickable(driver, locator)
    element.click()

def get_text(driver, locator):
    element = wait_for_element_visible(driver, locator)
    return element.text

def wait_for_url_contains(driver, text):
    WebDriverWait(driver, TIMEOUT).until(
        EC.url_contains(text)
    )

def is_element_present(driver, locator):
    return len(driver.find_elements(*locator)) > 0