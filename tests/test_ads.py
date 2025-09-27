from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config
from locators.common import BUTTON_LOGIN_REGISTER, MODAL_TITLE, USER_AVATAR, BUTTON_POST_AD
from locators.auth import LOGIN_INPUT_EMAIL, LOGIN_INPUT_PASSWORD, LOGIN_BUTTON_SUBMIT
from locators.ads import (
	AD_TITLE_INPUT,
	AD_DESCRIPTION_TEXTAREA,
	AD_PRICE_INPUT,
	AD_CATEGORY_DROPDOWN,
	AD_CATEGORY_OPTION,
	AD_CITY_DROPDOWN,
	AD_CITY_OPTION,
	AD_CONDITION_RADIO_USED,
	AD_PUBLISH_BUTTON,
	MY_ADS_SECTION,
	MY_AD_CARD_TITLES,
)
from locators.profile import PROFILE_LINK_MY_ADS


class TestAds:
	def test_create_ad_unauthorized(self, open_base_url):
		driver = open_base_url

		# Нажать «Разместить объявление»
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_POST_AD)).click()

		# Проверка: модалка «Чтобы разместить объявление, авторизуйтесь»
		modal_title = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MODAL_TITLE)).text
		assert modal_title == config.AUTH_REQUIRED_MODAL_TITLE_TEXT

	def test_create_ad_authorized(self, open_base_url):
		driver = open_base_url

		# Авторизация
		driver.find_element(*BUTTON_LOGIN_REGISTER).click()
		driver.find_element(*LOGIN_INPUT_EMAIL).send_keys(config.TEST_USER_EMAIL)
		driver.find_element(*LOGIN_INPUT_PASSWORD).send_keys(config.TEST_USER_PASSWORD)
		driver.find_element(*LOGIN_BUTTON_SUBMIT).click()
		WebDriverWait(driver, 15).until(EC.visibility_of_element_located(USER_AVATAR))

		# Открыть форму создания объявления
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_POST_AD)).click()

		# Заполнить форму объявления
		WebDriverWait(driver, 10).until(EC.presence_of_element_located(AD_TITLE_INPUT))
		driver.find_element(*AD_TITLE_INPUT).send_keys("Тестовый товар")
		driver.find_element(*AD_DESCRIPTION_TEXTAREA).send_keys(config.DEFAULT_AD_DESCRIPTION)
		driver.find_element(*AD_PRICE_INPUT).send_keys(str(config.DEFAULT_AD_PRICE))

		# Выбор категории
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_CATEGORY_DROPDOWN)).click()
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_CATEGORY_OPTION)).click()

		# Выбор города
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_CITY_DROPDOWN)).click()
		WebDriverWait(driver, 10).until(EC.element_to_be_clickable(AD_CITY_OPTION)).click()

		# Состояние
		driver.find_element(*AD_CONDITION_RADIO_USED).click()

		# Публикация
		driver.find_element(*AD_PUBLISH_BUTTON).click()

		driver.refresh()

		# Перейти в профиль пользователя
		driver.find_element(*PROFILE_LINK_MY_ADS).click()

		# Проверить наличие созданного объявления в «Мои объявления»
		WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MY_ADS_SECTION))
		WebDriverWait(driver, 15).until(EC.presence_of_element_located(MY_AD_CARD_TITLES))
		titles = [el.text for el in driver.find_elements(*MY_AD_CARD_TITLES)]
		assert "Тестовый товар" in titles
