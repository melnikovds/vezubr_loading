from faker import Faker
import random

faker = Faker("ru_RU")


class PointData:
    @staticmethod
    def point_address():
        return str(faker.address())

    @staticmethod
    def point_name():
        return faker.company()

    @staticmethod
    def point_comment():
        return faker.sentence(nb_words=6)

    @staticmethod
    def point_type():
        return random.randint(1, 2)

    @staticmethod
    def point_status():
        return random.choice([True, False])

    @staticmethod
    def max_height():
        return random.randint(2, 8)
