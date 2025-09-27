from selenium.webdriver.common.by import By

# Шапка сайта
BUTTON_LOGIN_REGISTER = (By.XPATH, '//button[text()="Вход и регистрация"]')
BUTTON_POST_AD = (By.XPATH, '//button[normalize-space()="Разместить объявление"]')
USER_AVATAR = (By.CSS_SELECTOR, 'button.circleSmall')
USER_DISPLAY_NAME = (By.XPATH, '//h3[normalize-space()="User."]')
BUTTON_LOGOUT = (By.XPATH, '//button[contains(text(),"Выйти")]')

# Модальные окна
MODAL_TITLE = (By.XPATH, '//h1[normalize-space()="Чтобы разместить объявление, авторизуйтесь"]')

# Общие элементы форм
INPUT_FIELD = (By.XPATH, '//div[contains(@class,"input_inputError")]//input')
ERROR_TEXT = (By.XPATH, '//span[text()="Ошибка"]')
