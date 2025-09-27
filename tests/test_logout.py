from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config
from locators.common import BUTTON_LOGIN_REGISTER, USER_AVATAR, BUTTON_LOGOUT
from locators.auth import LOGIN_INPUT_EMAIL, LOGIN_INPUT_PASSWORD, LOGIN_BUTTON_SUBMIT


class TestLogout:
	def test_user_can_logout(self, open_base_url):
		driver = open_base_url

		# Логин существующим пользователем
		driver.find_element(*BUTTON_LOGIN_REGISTER).click()
		driver.find_element(*LOGIN_INPUT_EMAIL).send_keys(config.TEST_USER_EMAIL)
		driver.find_element(*LOGIN_INPUT_PASSWORD).send_keys(config.TEST_USER_PASSWORD)
		driver.find_element(*LOGIN_BUTTON_SUBMIT).click()

		WebDriverWait(driver, 15).until(EC.visibility_of_element_located(USER_AVATAR))

		# Нажать «Выйти»
		driver.find_element(*BUTTON_LOGOUT).click()

		# Проверить: аватар и имя не отображаются, есть «Вход и регистрация»
		button_text = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_LOGIN_REGISTER)).text
		assert button_text == "Вход и регистрация"
