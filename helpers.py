import random
import time
import string
from faker import Faker

class Generator:

    @staticmethod
    def email():
        prefix = str(int(time.time()))
        faker = Faker()
        username = faker.user_name()
        email = f"{username}_{prefix}@example.com"
        return email

    @staticmethod
    def password():
        faker = Faker()
        password = faker.password(length=10)
        return password

    @staticmethod
    def name():
        faker = Faker()
        return faker.name()

    @staticmethod
    def user_data():
        return {
            "email": Generator.email(),
            "password": Generator.password(),
            "name": Generator.name()
        }

    @staticmethod
    def random_invalid_id(length=24):
        invalid_id = '"' + ''.join(random.choices(string.ascii_lowercase + string.digits, k=length)) + '"'
        return {"ingredients": invalid_id}

    @staticmethod
    def generate_invalid_body():
        return        {
        "email": Generator.email(),
        "name": Generator.name()
        }
