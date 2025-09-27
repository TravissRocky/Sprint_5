from selenium.webdriver.common.by import By

# Модалка вход/регистрация
BUTTON_NO_ACCOUNT = (By.XPATH, '//button[normalize-space()="Нет аккаунта"]')

# Регистрация
REG_INPUT_NAME = (By.XPATH, '//input[@placeholder="Введите имя"]')
REG_INPUT_EMAIL = (By.XPATH, '//input[@placeholder="Введите Email"]')
REG_INPUT_PASSWORD = (By.XPATH, '//input[@placeholder="Пароль"]')
REG_INPUT_PASSWORD_REPEAT = (By.XPATH, '//input[@placeholder="Повторите пароль"]')
REG_BUTTON_SUBMIT = (By.XPATH, '//button[normalize-space()="Создать аккаунт"]')

# Авторизация
LOGIN_INPUT_EMAIL = (By.XPATH, '//input[@placeholder="Введите Email"]')
LOGIN_INPUT_PASSWORD = (By.XPATH, '//input[@placeholder="Пароль"]')
LOGIN_BUTTON_SUBMIT = (By.XPATH, '//button[normalize-space()="Войти"]')
