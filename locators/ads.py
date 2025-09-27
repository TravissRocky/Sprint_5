from selenium.webdriver.common.by import By

AD_TITLE_INPUT = (By.XPATH, '//input[@placeholder="Название"]')
AD_DESCRIPTION_TEXTAREA = (By.XPATH, '//textarea[@placeholder="Описание товара"]')
AD_PRICE_INPUT = (By.XPATH, '//input[@placeholder="Стоимость"]')
AD_CATEGORY_DROPDOWN = (By.XPATH, '//input[@name="category"]/following-sibling::button')
AD_CATEGORY_OPTION = (By.XPATH, '//button[normalize-space()="Книги"]')  # конкретная опция категории
AD_CITY_DROPDOWN = (By.XPATH, '//input[@name="city"]/following-sibling::button')
AD_CITY_OPTION = (By.XPATH, '//button[normalize-space()="Санкт-Петербург"]')  # конкретная опция города
AD_CONDITION_RADIO_NEW = (By.XPATH, '//input[@name="condition" and (@value="Новое" or @value="Новый")]/following-sibling::label')
AD_CONDITION_RADIO_USED = (By.XPATH, '//input[@name="condition" and @value="Б/У"]/following-sibling::label')
AD_PUBLISH_BUTTON = (By.XPATH, '//button[normalize-space()="Опубликовать"]')

# Мои объявления
MY_ADS_SECTION = (By.XPATH, "//h1[normalize-space()='Мои объявления']")
MY_AD_CARD_TITLES = (By.XPATH, "//div[contains(@class,'card')]//h2")