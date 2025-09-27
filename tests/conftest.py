import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

import config
from locators.common import BUTTON_LOGIN_REGISTER


@pytest.fixture
def driver():
	options = Options()
	browser = webdriver.Chrome(options=options)
	browser.maximize_window()
	yield browser
	# Явно закрываем драйвер после каждого теста
	browser.quit()


@pytest.fixture
def open_base_url(driver):
	"""Открывает базовый URL и ожидает загрузку шапки."""
	driver.get(config.BASE_URL)
	WebDriverWait(driver, 15).until(
		EC.presence_of_element_located(BUTTON_LOGIN_REGISTER)
	)
	return driver
