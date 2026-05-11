from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_AND_REGISTRATION_BUTTON = (By.XPATH, "//*[contains(text(), 'Вход и регистрация')]")
    CREATE_AD_BUTTON = (By.XPATH, "//*[contains(text(), 'Разместить объявление')]")
    USER_NAME = (By.XPATH, "//*[contains(text(), 'User')]")
    LOGOUT_BUTTON = (By.XPATH, "//*[contains(text(), 'Выйти')]")

class AuthLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
    REPEAT_PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Повторите пароль']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//*[contains(text(), 'Нет аккаунта')]")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//*[contains(text(), 'Создать аккаунт')]")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Ошибка')]")
    ERROR_INPUTS = (
        By.XPATH, "//*[contains(@class, 'input_inputError__fLUP9')]"
    )
class AdLocators:
    AUTH_REQUIRED_MODAL_TITLE = (By.XPATH, "//*[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
    TITLE_INPUT = (By.XPATH, "//input[@placeholder='Название']")
    DESCRIPTION_TEXTAREA = (By.XPATH, "//textarea[@placeholder='Описание товара']")
    PRICE_INPUT = (By.XPATH, "//input[@placeholder='Стоимость']")
    CATEGORY_DROPDOWN = (By.XPATH, "(//*[contains(@class, 'dropDownMenu_arrowDown')])[1]")
    CITY_DROPDOWN = (By.XPATH, "(//*[contains(@class, 'dropDownMenu_arrowDown')])[2]")
    PUBLISH_BUTTON = (By.XPATH, "//*[contains(text(), 'Опубликовать')]")
    MY_ADS_BLOCK = (By.XPATH, "//*[contains(@class, 'grid_threeColumns__ldn5D')]")
    CATEGORY_OPTION = (By.XPATH, "//*[normalize-space()='Книги']")
    CITY_OPTION = (By.XPATH, "//*[normalize-space()='Новосибирск']")