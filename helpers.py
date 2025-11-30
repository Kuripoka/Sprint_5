import random
import string

def generate_valid_email():
    number = random.randint(0, 999_999)
    return f"autotest{number}test@test.com"

def generate_invalid_email():
    number = random.randint(0, 999_999)
    return f"autotest{number}test.com"

def generate_password():
    number = random.randint(0, 999_999)
    return f"{number}"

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

def normalize_price(text):
        normalized_price = text.replace(" ", "").replace("₽", "")
        return normalized_price