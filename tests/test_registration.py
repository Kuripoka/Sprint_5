from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import PRE_EXISTING_USER_EMAIL, PRE_EXISTING_USER_PASSWORD
from helpers import generate_valid_email, generate_invalid_email, generate_password
from locators import *

class TestRegistration:
    def test_user_registration_positive(self, driver):
        wait = WebDriverWait(driver, 3)
        email = generate_valid_email()
        password = generate_password()
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        driver.find_element(*SIGNUP_SIGNIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(CREATE_ACCOUNT_EMAIL_FIELD))
        driver.find_element(*CREATE_ACCOUNT_EMAIL_FIELD).send_keys(email)
        driver.find_element(*CREATE_ACCOUNT_PASSWORD1_FIELD).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_PASSWORD2_FIELD).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(USER_AVATAR))
        assert driver.find_element(*USER_AVATAR).is_displayed()
    
    def test_user_registration_invalid_email(self, driver):
        wait = WebDriverWait(driver, 3)
        invalid_email = generate_invalid_email()
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        driver.find_element(*SIGNUP_SIGNIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(CREATE_ACCOUNT_EMAIL_FIELD))
        driver.find_element(*CREATE_ACCOUNT_EMAIL_FIELD).send_keys(invalid_email)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(INPUT_ERROR_WARNING))
        EXPECTED_ERROR_BORDER_COLOR = "rgb(255, 105, 114)"
        assert (
            driver.find_element(*INPUT_ERROR_WARNING).is_displayed()
            and driver.find_element(*INPUT_ERROR_BORDER).value_of_css_property("border-color") == EXPECTED_ERROR_BORDER_COLOR
        )
    
    def test_same_user_registration(self, driver):
        wait = WebDriverWait(driver, 3)
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        driver.find_element(*SIGNUP_SIGNIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(CREATE_ACCOUNT_EMAIL_FIELD))
        driver.find_element(*CREATE_ACCOUNT_EMAIL_FIELD).send_keys(PRE_EXISTING_USER_EMAIL)
        driver.find_element(*CREATE_ACCOUNT_PASSWORD1_FIELD).send_keys(PRE_EXISTING_USER_PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_PASSWORD2_FIELD).send_keys(PRE_EXISTING_USER_PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(INPUT_ERROR_WARNING))
        EXPECTED_ERROR_BORDER_COLOR = "rgb(255, 105, 114)"
        assert (
            driver.find_element(*INPUT_ERROR_WARNING).is_displayed()
            and driver.find_element(*INPUT_ERROR_BORDER).value_of_css_property("border-color") == EXPECTED_ERROR_BORDER_COLOR
        )