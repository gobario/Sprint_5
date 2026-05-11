from helpers import (
    click_element,
    login_user,
    create_ad,
    is_auth_required_modal_visible,
    is_ad_visible_on_main_page
)

from locators import MainPageLocators

from data import (
    AD_TITLE,
    AD_DESCRIPTION,
    AD_PRICE,
    AD_CATEGORY,
    AD_CITY,
    AD_CONDITION
)


class TestAds:

    def test_create_ad_unauthorized_user(self, driver):

        click_element(driver, MainPageLocators.CREATE_AD_BUTTON)

        actual_result = is_auth_required_modal_visible(driver)

        expected_result = True

        assert actual_result == expected_result

    def test_create_ad_authorized_user(self, driver):

        login_user(driver)

        create_ad(
            driver=driver,
            title=AD_TITLE,
            description=AD_DESCRIPTION,
            price=AD_PRICE,
            category=AD_CATEGORY,
            city=AD_CITY,
            condition=AD_CONDITION
        )

        actual_result = is_ad_visible_on_main_page(driver, AD_TITLE)

        expected_result = True

        assert actual_result == expected_result