import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config
from utils.generators import generate_unique_email
from locators.common import BUTTON_LOGIN_REGISTER, USER_AVATAR, USER_DISPLAY_NAME, ERROR_TEXT
from locators.auth import (
	BUTTON_NO_ACCOUNT,
	REG_INPUT_EMAIL,
	REG_INPUT_PASSWORD,
	REG_INPUT_PASSWORD_REPEAT,
	REG_BUTTON_SUBMIT,
)


@pytest.mark.registration
class TestRegistration:
	def test_user_can_register(self, open_base_url):
		driver = open_base_url

		# Открыть модалку вход/регистрация
		driver.find_element(*BUTTON_LOGIN_REGISTER).click()

		# Перейти на форму регистрации
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_NO_ACCOUNT)).click()

		# Заполнить поля регистрации
		email = generate_unique_email()
		driver.find_element(*REG_INPUT_EMAIL).send_keys(email)
		driver.find_element(*REG_INPUT_PASSWORD).send_keys("Qwerty123!")
		driver.find_element(*REG_INPUT_PASSWORD_REPEAT).send_keys("Qwerty123!")

		# Отправить форму
		driver.find_element(*REG_BUTTON_SUBMIT).click()

		# Проверка: переход на главную, видны аватар и имя User рядом с кнопкой «Разместить объявление»
		WebDriverWait(driver, 15).until(EC.visibility_of_element_located(USER_AVATAR))
		display_name = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_DISPLAY_NAME)).text
		assert display_name == config.EXPECTED_DISPLAY_NAME

	def test_registration_with_invalid_email_mask(self, open_base_url):
		driver = open_base_url

		driver.find_element(*BUTTON_LOGIN_REGISTER).click()
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_NO_ACCOUNT)).click()

		# Только Email + сабмит
		driver.find_element(*REG_INPUT_EMAIL).send_keys("invalid_email")
		driver.find_element(*REG_BUTTON_SUBMIT).click()

		# Проверка: Email, Пароль, Повторите пароль выделены красным, под Email — сообщение «Ошибка»
		error_text = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_TEXT)).text
		assert error_text == config.INVALID_INPUT_ERROR_TEXT

	def test_registration_existing_user(self, open_base_url):
		driver = open_base_url

		driver.find_element(*BUTTON_LOGIN_REGISTER).click()
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_NO_ACCOUNT)).click()

		# Заполнить существующими данными пользователя
		driver.find_element(*REG_INPUT_EMAIL).send_keys(config.TEST_USER_EMAIL)
		driver.find_element(*REG_INPUT_PASSWORD).send_keys(config.TEST_USER_PASSWORD)
		driver.find_element(*REG_INPUT_PASSWORD_REPEAT).send_keys(config.TEST_USER_PASSWORD)

		driver.find_element(*REG_BUTTON_SUBMIT).click()

		# Проверка: поля подсвечены красным, под Email — «Ошибка»
		error_text = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_TEXT)).text
		assert error_text == config.INVALID_INPUT_ERROR_TEXT
