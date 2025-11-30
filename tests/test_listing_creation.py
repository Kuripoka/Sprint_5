from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import *

class TestListingCreation:
    def test_listing_creation_unauthorized(self, driver):
        wait = WebDriverWait(driver, 3)
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        driver.find_element(*CREATE_LISTING_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(NEW_LISTING_UNAUTHORIZED_POPUP))
        assert (
            driver.find_element(*NEW_LISTING_UNAUTHORIZED_POPUP).is_displayed()
            and driver.find_element(*NEW_LISTING_UNAUTHORIZED_TEXT).is_displayed()
        )
        driver.quit()

    def test_listing_positive(self, driver, item_generator):
        PRE_EXISTING_USER_EMAIL = "existinguser@test.com"
        PRE_EXISTING_USER_PASSWORD = "existingUser"
        wait = WebDriverWait(driver, 3)
        
        wait.until(expected_conditions.visibility_of_element_located(SIGNUP_SIGNIN_BUTTON))
        driver.find_element(*SIGNUP_SIGNIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(SIGNIN_EMAIL_FIELD))       
        driver.find_element(*SIGNIN_EMAIL_FIELD).send_keys(PRE_EXISTING_USER_EMAIL)
        driver.find_element(*SIGNIN_PASSWORD_FIELD).send_keys(PRE_EXISTING_USER_PASSWORD)
        driver.find_element(*LOGIN_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(USER_AVATAR))
        
        driver.find_element(*CREATE_LISTING_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(NEW_ITEM_FORM_NAME))
        scroll_to_element = driver.find_element(*NEW_ITEM_LISTING_POST_BUTTON)
        driver.execute_script("arguments[0].scrollIntoView(true);", scroll_to_element)
        driver.find_element(*NEW_ITEM_NAME_FIELD).send_keys(item_generator["name"])
        driver.find_element(*NEW_ITEM_DESCRIPTION_FIELD).send_keys(item_generator["description"])
        driver.find_element(*NEW_ITEM_PRICE_FIELD).send_keys(item_generator["price"])
        driver.find_element(*NEW_ITEM_CATEGORY_DROPDOWN_BUTTON).click()
        driver.find_element(*NEW_ITEM_CATEGORY_OPTION_GARDENING).click()
        driver.find_element(*NEW_ITEM_CITY_DROPDOWN_BUTTON).click()
        driver.find_element(*NEW_ITEM_CITY_OPTION_SPB).click()
        driver.find_element(*NEW_ITEM_STATE_RADIO_BUTTON_USED).click()
        driver.find_element(*NEW_ITEM_LISTING_POST_BUTTON).click()
        wait.until(expected_conditions.visibility_of_element_located(SEARCH_PAGE_INPUT))      
        driver.execute_script("window.scrollTo(0, 0);")
        
        driver.find_element(*USER_AVATAR).click()
        wait.until(expected_conditions.visibility_of_element_located(PROFILE_PAGE_TITLE))
        wait.until(expected_conditions.presence_of_element_located(PROFILE_LISTING_CARDS))
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        wait.until(expected_conditions.presence_of_element_located(PAGINATION_TOTAL_PAGE_COUNTER))
        
        cards = driver.find_elements(*PROFILE_LISTING_CARDS)
        assert len(cards) >= 1
        
        def normalize_price(text):
            normalized_price = text.replace(" ", "").replace("₽", "")
            return normalized_price
                
        created_card_found = False
        while True:
                wait.until(expected_conditions.visibility_of_all_elements_located(PROFILE_LISTING_CARDS))
                cards = driver.find_elements(*PROFILE_LISTING_CARDS)
                for card in cards:
                    name_text  = card.find_element(*PROFILE_CARD_ITEM_NAME).text.strip()
                    city_text  = card.find_element(*PROFILE_CARD_CITY_NAME).text.strip()
                    raw_price = card.find_element(*PROFILE_CARD_ITEM_PRICE).text.strip()
                    price_text = normalize_price(raw_price)

                    if (
                        name_text == item_generator["name"]
                        and city_text == "Санкт-Петербург"
                        and price_text == item_generator["price"]
                    ):
                        created_card_found = True
                        break
                if created_card_found:
                    break
                next_button = driver.find_element(*PAGINATION_NEXT_PAGE_BUTTON)
                if next_button.get_attribute("disabled"):
                    break
                next_button.click()
                wait.until(
                    expected_conditions.visibility_of_all_elements_located(
                        PROFILE_LISTING_CARDS
                    )
                )
        assert created_card_found
        driver.quit()