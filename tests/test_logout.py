from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import *

PRE_EXISTING_USER_EMAIL = "123@123.com"
PRE_EXISTING_USER_PASSWORD = "123"

class TestLogout:
    def test_logout_positive(self, driver):
        wait = WebDriverWait(driver, 3)
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        driver.find_element(*SIGNUP_SIGNIN_BUTTON).click()
        driver.find_element(*SIGNIN_EMAIL_FIELD).send_keys(PRE_EXISTING_USER_EMAIL)
        driver.find_element(*SIGNIN_PASSWORD_FIELD).send_keys(PRE_EXISTING_USER_PASSWORD)
        driver.find_element(*LOGIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(USER_AVATAR))
        driver.find_element(*LOGOUT_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        assert driver.find_element(*SIGNUP_SIGNIN_BUTTON).is_displayed()
        driver.quit()