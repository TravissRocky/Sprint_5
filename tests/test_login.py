from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config
from locators.common import BUTTON_LOGIN_REGISTER, USER_AVATAR, USER_DISPLAY_NAME
from locators.auth import LOGIN_INPUT_EMAIL, LOGIN_INPUT_PASSWORD, LOGIN_BUTTON_SUBMIT


class TestLogin:
	def test_user_can_login(self, open_base_url):
		driver = open_base_url

		# Открыть модалку вход/регистрация
		driver.find_element(*BUTTON_LOGIN_REGISTER).click()

		# Заполнить форму авторизации и войти
		driver.find_element(*LOGIN_INPUT_EMAIL).send_keys(config.TEST_USER_EMAIL)
		driver.find_element(*LOGIN_INPUT_PASSWORD).send_keys(config.TEST_USER_PASSWORD)
		driver.find_element(*LOGIN_BUTTON_SUBMIT).click()

		# Проверить, что на главной видны аватар и имя User
		WebDriverWait(driver, 15).until(EC.visibility_of_element_located(USER_AVATAR))
		display_name = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_DISPLAY_NAME)).text
		assert display_name == config.EXPECTED_DISPLAY_NAME
