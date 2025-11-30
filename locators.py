from selenium import webdriver
from selenium.webdriver.common.by import By

# General elements
CREATE_LISTING_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
SEARCH_PAGE_INPUT = (By.XPATH, "//input[@name='name' and @placeholder='Я хочу купить...']")

#Unauthorized state
SIGNUP_SIGNIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
NEW_LISTING_UNAUTHORIZED_POPUP = (By.CLASS_NAME, "homePage_modal__zSdUB")
NEW_LISTING_UNAUTHORIZED_TEXT = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")

# Sign in modal window
SIGNIN_EMAIL_FIELD = (By.NAME, "email")
SIGNIN_PASSWORD_FIELD = (By.NAME, "password")
NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")

# Account creation form
CREATE_ACCOUNT_EMAIL_FIELD = (By.NAME, "email")
CREATE_ACCOUNT_PASSWORD1_FIELD = (By.NAME, "password")
CREATE_ACCOUNT_PASSWORD2_FIELD = (By.NAME, "submitPassword")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[@type='submit' and contains(text(), 'Создать аккаунт')]")
INPUT_ERROR_WARNING = (By.XPATH, "//span[contains(text(), 'Ошибка')]")
INPUT_ERROR_BORDER = (By.CSS_SELECTOR, ".input_inputError__fLUP9")

# Authorized state
USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
USER_NAME = (By.XPATH, "//p[contains(text(), 'User')]")
LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")

# New item listing creation form
NEW_ITEM_FORM_NAME = (By.XPATH, "//h1[text()='Новое объявление']")
NEW_ITEM_NAME_FIELD = (By.CSS_SELECTOR, "input[name='name'][placeholder='Название']")
NEW_ITEM_CATEGORY_DROPDOWN_BUTTON = (By.CSS_SELECTOR, "input[name='category'] ~ button.dropDownMenu_arrowDown__pfGL1")
NEW_ITEM_CATEGORY_OPTION_GARDENING = (By.XPATH, "//span[@class='undefined dropDownMenu_textColor__Nyo8k' and contains(text(), 'Садоводство')]")
NEW_ITEM_STATE_RADIO_BUTTON_USED = (By.XPATH, "//input[@type='radio' and @name='condition' and @value='Б/У']/following-sibling::div")
NEW_ITEM_CITY_DROPDOWN_BUTTON = (By.CSS_SELECTOR, "input[name='city'] ~ button.dropDownMenu_arrowDown__pfGL1")
NEW_ITEM_CITY_OPTION_SPB = (By.XPATH, "//span[@class='undefined dropDownMenu_textColor__Nyo8k' and contains(text(), 'Санкт-Петербург')]")
NEW_ITEM_DESCRIPTION_FIELD = (By.XPATH, "//textarea[@placeholder='Описание товара']")
NEW_ITEM_PRICE_FIELD = (By.NAME, "price")
NEW_ITEM_LISTING_POST_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")

# User profile
PROFILE_PAGE_TITLE = (By.XPATH, "//h1[contains(text(), 'Мой профиль')]")
PAGINATION_TOTAL_PAGE_COUNTER = (By.XPATH, "//p[contains(@class,'spanGlobal') and contains(text(),' из ')]")
PAGINATION_NEXT_PAGE_BUTTON = (By.CSS_SELECTOR, "button.arrowButton--right")
PAGINATION_NEXT_PAGE_BUTTON_DISABLED = (By.CSS_SELECTOR, "button.arrowButton--right")
PROFILE_LISTING_CARDS = (By.CSS_SELECTOR, ".profilePage_gridAndPaginaton__togPs .card")
PROFILE_CARD_ITEM_NAME = (By.CSS_SELECTOR, ".about h2")
PROFILE_CARD_CITY_NAME = (By.CSS_SELECTOR, ".about h3")
PROFILE_CARD_ITEM_PRICE = (By.CSS_SELECTOR, ".price h2")