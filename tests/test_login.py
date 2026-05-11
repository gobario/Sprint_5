from helpers import login_user, is_user_name_visible


class TestLogin:

    def test_login_user(self, driver):

        login_user(driver)

        actual_result = is_user_name_visible(driver)

        expected_result = True

        assert actual_result == expected_result