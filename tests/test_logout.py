from helpers import (
    login_user,
    logout_user,
    is_login_button_visible
)


class TestLogout:

    def test_logout_user(self, driver):

        login_user(driver)

        logout_user(driver)

        actual_result = is_login_button_visible(driver)

        expected_result = True

        assert actual_result == expected_result