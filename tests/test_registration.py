from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import *

class TestRegistration:
    def test_user_registration_positive(self, driver, valid_email, password):
        wait = WebDriverWait(driver, 3)
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        driver.find_element(*SIGNUP_SIGNIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(CREATE_ACCOUNT_EMAIL_FIELD))
        driver.find_element(*CREATE_ACCOUNT_EMAIL_FIELD).send_keys(valid_email)
        driver.find_element(*CREATE_ACCOUNT_PASSWORD1_FIELD).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_PASSWORD2_FIELD).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(USER_AVATAR))
        assert driver.find_element(*USER_AVATAR).is_displayed()
        driver.quit()
    
    def test_user_registration_invalid_email(self, driver, invalid_email):
        wait = WebDriverWait(driver, 3)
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
        driver.quit()
    
    def test_same_user_registration(self, driver):
        PRE_EXISTING_USER_EMAIL = "123@123.com"
        PRE_EXISTING_USER_PASSWORD = "123"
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
        driver.quit()