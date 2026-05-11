from data import EXISTING_EMAIL, EXISTING_PASSWORD
from helpers import (
    generate_email,
    open_registration_form,
    fill_input,
    click_element,
    register_user,
    is_user_name_visible,
    get_error_message_text,
    get_error_inputs_count
)
from locators import AuthLocators


class TestRegistration:

    def test_user_registration(self, driver):
        email = generate_email()

        register_user(driver, email, "Password123")

        actual_result = is_user_name_visible(driver)

        expected_result = True

        assert actual_result == expected_result

    def test_registration_with_invalid_email(self, driver):
        
        open_registration_form(driver)

        fill_input(driver, AuthLocators.EMAIL_INPUT, "invalid_email")

        click_element(driver, AuthLocators.CREATE_ACCOUNT_BUTTON)

        actual_error_text = get_error_message_text(driver)

        expected_error_text = "Ошибка"

        assert actual_error_text == expected_error_text

    def test_registration_with_invalid_email_highlights_fields(self, driver):
        
        open_registration_form(driver)

        fill_input(driver, AuthLocators.EMAIL_INPUT, "invalid_email")

        click_element(driver, AuthLocators.CREATE_ACCOUNT_BUTTON)

        actual_error_inputs_count = get_error_inputs_count(driver)

        expected_error_inputs_count = 3

        assert actual_error_inputs_count == expected_error_inputs_count

    def test_registration_existing_user(self, driver):

        register_user(driver, EXISTING_EMAIL, EXISTING_PASSWORD)

        actual_error_text = get_error_message_text(driver)

        expected_error_text = "Ошибка"

        assert actual_error_text == expected_error_text