import random
import pytest
import string
from selenium import webdriver
URL = "https://qa-desk.stand.praktikum-services.ru/"

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URL)
    return driver

@pytest.fixture
def valid_email():
    number = random.randint(0, 999_999)
    return f"autotest{number}test@test.com"



@pytest.fixture
def invalid_email():
    number = random.randint(0, 999_999)
    return f"autotest{number}test.com"


@pytest.fixture
def password():
    number = random.randint(0, 999_999)
    return f"{number}"

@pytest.fixture
def item_generator():
    chars = string.ascii_letters + string.digits
    name = "item_"
    description = "description_"
    for i in range(8):
        name += random.choice(chars)
    for i in range(20):
        description += random.choice(chars)
    price = str(random.randint(1, 99999))
    return {
        "name": name,
        "description": description,
        "price": price
    }