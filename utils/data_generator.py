import random
import string
from faker import Faker
faker = Faker()

class DataGenerator:
    @staticmethod
    def generate_random_str(length):
        return faker.text(40)

    @staticmethod
    def generate_random_int(min, max):
        return random.randint(min, max)

    @staticmethod
    def generate_random_location():
        locations = ["MSK", "SPB"]
        return random.choice(locations)

    @staticmethod
    def generate_random_movie_title():
        return f"{faker.text(10)} {random.randint(1, 20)}"

