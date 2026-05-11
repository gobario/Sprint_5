import random
import string

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import EXISTING_EMAIL, EXISTING_PASSWORD
from locators import MainPageLocators, AuthLocators, AdLocators
from selenium.common.exceptions import StaleElementReferenceException


def wait(driver):
    return WebDriverWait(driver, 10)


def generate_email():
    random_part = ''.join(
        random.choices(
            string.ascii_lowercase + string.digits,
            k=8
        )
    )

    return f"user_{random_part}@test.com"


def click_element(driver, locator):
    for _ in range(3):
        try:
            element = wait(driver).until(
                EC.element_to_be_clickable(locator)
            )

            element.click()
            return

        except StaleElementReferenceException:
            continue

    element = wait(driver).until(
        EC.element_to_be_clickable(locator)
    )
    element.click()


def fill_input(driver, locator, value):
    input_field = wait(driver).until(
        EC.visibility_of_element_located(locator)
    )

    input_field.clear()

    input_field.send_keys(value)


def click_by_visible_text(driver, text):
    locator = (By.XPATH, f"//*[normalize-space()='{text}']")

    click_element(driver, locator)

    click_element(driver, locator)


def open_registration_form(driver):
    click_element(driver, MainPageLocators.LOGIN_AND_REGISTRATION_BUTTON)

    click_element(driver, AuthLocators.NO_ACCOUNT_BUTTON)


def register_user(driver, email, password):

    open_registration_form(driver)

    fill_input(driver, AuthLocators.EMAIL_INPUT, email)

    fill_input(driver, AuthLocators.PASSWORD_INPUT, password)

    fill_input(driver, AuthLocators.REPEAT_PASSWORD_INPUT, password)

    click_element(driver, AuthLocators.CREATE_ACCOUNT_BUTTON)


def login_user(driver, email=EXISTING_EMAIL, password=EXISTING_PASSWORD):

    click_element(driver, MainPageLocators.LOGIN_AND_REGISTRATION_BUTTON)

    fill_input(driver, AuthLocators.EMAIL_INPUT, email)

    fill_input(driver, AuthLocators.PASSWORD_INPUT, password)

    click_element(driver, AuthLocators.LOGIN_BUTTON)


def logout_user(driver):

    click_element(driver, MainPageLocators.LOGOUT_BUTTON)


def is_user_name_visible(driver):

    wait(driver).until(
        EC.visibility_of_element_located(MainPageLocators.USER_NAME)
    )

    return driver.find_element(*MainPageLocators.USER_NAME).is_displayed()


def is_login_button_visible(driver):

    wait(driver).until(
        EC.visibility_of_element_located(MainPageLocators.LOGIN_AND_REGISTRATION_BUTTON)
    )

    return driver.find_element(
        *MainPageLocators.LOGIN_AND_REGISTRATION_BUTTON
    ).is_displayed()


def is_auth_required_modal_visible(driver):

    wait(driver).until(
        EC.visibility_of_element_located(AdLocators.AUTH_REQUIRED_MODAL_TITLE)
    )

    return driver.find_element(
        *AdLocators.AUTH_REQUIRED_MODAL_TITLE
    ).is_displayed()


def get_error_message_text(driver):
    
    wait(driver).until(
        EC.visibility_of_element_located(AuthLocators.ERROR_MESSAGE)
    )

    
    return driver.find_element(*AuthLocators.ERROR_MESSAGE).text


def get_error_inputs_count(driver):
    
    wait(driver).until(
        EC.visibility_of_element_located(AuthLocators.ERROR_MESSAGE)
    )

    return len(driver.find_elements(*AuthLocators.ERROR_INPUTS))


def create_ad(driver, title, description, price, category, city, condition):
    
    click_element(driver, MainPageLocators.CREATE_AD_BUTTON)

    
    fill_input(driver, AdLocators.TITLE_INPUT, title)

    
    fill_input(driver, AdLocators.DESCRIPTION_TEXTAREA, description)

    
    fill_input(driver, AdLocators.PRICE_INPUT, price)

    
    click_element(driver, AdLocators.CATEGORY_DROPDOWN)
    click_element(driver, AdLocators.CATEGORY_OPTION)

    click_element(driver, AdLocators.CITY_DROPDOWN)
    click_element(driver, AdLocators.CITY_OPTION)

    
    click_by_visible_text(driver, condition)

    
    click_element(driver, AdLocators.PUBLISH_BUTTON)


def is_ad_visible_on_main_page(driver, title):
    ad_title_locator = (
        By.XPATH,
        f"//*[contains(text(), '{title}')]"
    )

    wait(driver).until(
        EC.visibility_of_element_located(ad_title_locator)
    )

    return driver.find_element(*ad_title_locator).is_displayed()