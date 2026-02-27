from faker import Faker
from russian_names import RussianNames
import random
from datetime import datetime, timedelta

faker = Faker("ru_RU")


class DriverData:
    @staticmethod
    def driver_surname():
        result = faker.last_name()
        if not isinstance(result, str):
            raise ValueError(f"driver_surname returned non-string value: {result}")
        return result

    @staticmethod
    def driver_name():
        result = faker.first_name()
        if not isinstance(result, str):
            raise ValueError(f"driver_name returned non-string value: {result}")
        return result

    @staticmethod
    def driver_patronymic():
        full_name = RussianNames(count=1, patronymic=True).get_batch()[0]
        parts = full_name.split()
        if len(parts) < 3:
            raise ValueError("Generated name does not contain a patronymic.")
        patronymic = parts[2]
        if not isinstance(patronymic, str):
            raise ValueError(f"driver_patronymic returned non-string value: {patronymic}")
        return patronymic

    @staticmethod
    def passport_number():
        result = str(faker.random_number(digits=10, fix_len=True))
        if not isinstance(result, str):
            raise ValueError(f"passport_number returned non-string value: {result}")
        return result

    @staticmethod
    def passport_issuer():
        passport_issuers = [
            "ОВД по району Центральный",
            "ГУ МВД России по городу Москве",
            "Отделение УФМС России по Санкт-Петербургу",
            "ОВД по району Ленинский",
            "УМВД России по Московской области",
            "МВД России по Ростовской области",
            "УФМС по Мурманской области",
            "УФМС по Воронежской области",
            "МИД России",
            "УФМС по Пензенской области",
            "УФМС по республике Карелия"
        ]
        result = random.choice(passport_issuers)
        if not isinstance(result, str):
            raise ValueError(f"passport_issuer returned non-string value: {result}")
        return result

    @staticmethod
    def passport_issue_date():
        start_date = datetime(2020, 1, 1)
        end_date = datetime(2024, 12, 31)
        delta_days = (end_date - start_date).days
        random_date = start_date + timedelta(days=random.randint(0, delta_days))
        random_time = timedelta(
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59),
            milliseconds=random.randint(0, 999)
        )
        full_datetime = random_date + random_time
        result = full_datetime.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
        if not isinstance(result, str):
            raise ValueError(f"passport_issue_date returned non-string value: {result}")
        return result

    @staticmethod
    def date_of_birth():
        start_date = datetime(1990, 1, 1)
        end_date = datetime(2000, 12, 31)
        delta_days = (end_date - start_date).days
        random_date = start_date + timedelta(days=random.randint(0, delta_days))
        random_time = timedelta(
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59),
            milliseconds=random.randint(0, 999)
        )
        full_datetime = random_date + random_time
        result = full_datetime.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
        if not isinstance(result, str):
            raise ValueError(f"date_of_birth returned non-string value: {result}")
        return result

    @staticmethod
    def department_code():
        first_part = random.randint(100, 999)
        second_part = random.randint(100, 999)
        result = f"{first_part}-{second_part}"
        if not isinstance(result, str):
            raise ValueError(f"department_code returned non-string value: {result}")
        return result

    @staticmethod
    def driver_license():
        result = str(faker.random_number(digits=10, fix_len=True))
        if not isinstance(result, str):
            raise ValueError(f"driver_license returned non-string value: {result}")
        return result

    @staticmethod
    def license_expires():
        start_date = datetime(2035, 1, 1)
        end_date = datetime(2045, 12, 31)
        delta_days = (end_date - start_date).days
        random_date = start_date + timedelta(days=random.randint(0, delta_days))
        random_time = timedelta(
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59),
            milliseconds=random.randint(0, 999)
        )
        full_datetime = random_date + random_time
        result = full_datetime.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
        if not isinstance(result, str):
            raise ValueError(f"license_expires returned non-string value: {result}")
        return result

    @staticmethod
    def driver_phone():
        area_code = random.randint(100, 999)
        first_part = random.randint(100, 999)
        second_part = random.randint(10, 99)
        third_part = random.randint(10, 99)
        result = f"({area_code}) {first_part}-{second_part}-{third_part}"
        if not isinstance(result, str):
            raise ValueError(f"driver_phone returned non-string value: {result}")
        return result

    @staticmethod
    def registration_address():
        result = str(faker.address())
        if not isinstance(result, str):
            raise ValueError(f"registration_address returned non-string value: {result}")
        return result


# class DriverData:
#     @staticmethod
#     def driver_surname():
#         return faker.last_name()
#
#     @staticmethod
#     def driver_name():
#         return faker.first_name()
#
#     @staticmethod
#     def driver_patronymic():
#         full_name = RussianNames(count=1, patronymic=True).get_batch()[0]
#         parts = full_name.split()
#         surname, name, patronymic = parts[0], parts[1], parts[2]
#         return patronymic
#
#     @staticmethod
#     def passport_number():
#         return str(faker.random_number(digits=10, fix_len=True))
#
#     @staticmethod
#     def passport_issuer():
#         passport_issuers = [
#             "ОВД по району Центральный",
#             "ГУ МВД России по городу Москве",
#             "Отделение УФМС России по Санкт-Петербургу",
#             "ОВД по району Ленинский",
#             "УМВД России по Московской области",
#             "МВД России по Ростовской области",
#             "УФМС по Мурманской области",
#             "УФМС по Воронежской области",
#             "МИД России",
#             "УФМС по Пензенской области",
#             "УФМС по республике Карелия"
#         ]
#         return random.choice(passport_issuers)
#
#     @staticmethod
#     def passport_issue_date():
#         # генерим случайную дату в диапазоне 2020-2024
#         start_date = datetime(2020, 1, 1)
#         end_date = datetime(2024, 12, 31)
#         delta_days = (end_date - start_date).days
#         random_date = start_date + timedelta(days=random.randint(0, delta_days))
#
#         # случайное время в пределах суток
#         random_time = timedelta(
#             hours=random.randint(0, 23),
#             minutes=random.randint(0, 59),
#             seconds=random.randint(0, 59),
#             milliseconds=random.randint(0, 999)
#         )
#
#         full_datetime = random_date + random_time
#
#         # конвертируем в нужный формат
#         return full_datetime.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
#
#     @staticmethod
#     def date_of_birth():
#         # генерим случайную дату в диапазоне 1990-2000
#         start_date = datetime(1990, 1, 1)
#         end_date = datetime(2000, 12, 31)
#         delta_days = (end_date - start_date).days
#         random_date = start_date + timedelta(days=random.randint(0, delta_days))
#
#         # случайное время в пределах суток
#         random_time = timedelta(
#             hours=random.randint(0, 23),
#             minutes=random.randint(0, 59),
#             seconds=random.randint(0, 59),
#             milliseconds=random.randint(0, 999)
#         )
#
#         full_datetime = random_date + random_time
#
#         # конвертируем в нужный формат
#         return full_datetime.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
#
#     @staticmethod
#     def department_code():
#         first_part = random.randint(100, 999)
#         second_part = random.randint(100, 999)
#         return f"{first_part}-{second_part}"
#
#     @staticmethod
#     def driver_license():
#         return str(faker.random_number(digits=10, fix_len=True))
#
#     @staticmethod
#     def license_expires():
#         # генерим случайную дату в диапазоне 2035-2045
#         start_date = datetime(2035, 1, 1)
#         end_date = datetime(2045, 12, 31)
#         delta_days = (end_date - start_date).days
#         random_date = start_date + timedelta(days=random.randint(0, delta_days))
#
#         # случайное время в пределах суток
#         random_time = timedelta(
#             hours=random.randint(0, 23),
#             minutes=random.randint(0, 59),
#             seconds=random.randint(0, 59),
#             milliseconds=random.randint(0, 999)
#         )
#
#         full_datetime = random_date + random_time
#
#         # конвертируем в нужный формат
#         return full_datetime.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
#
#     @staticmethod
#     def driver_phone():
#         area_code = random.randint(100, 999)
#         first_part = random.randint(100, 999)
#         second_part = random.randint(10, 99)
#         third_part = random.randint(10, 99)
#         return f"({area_code}) {first_part}-{second_part}-{third_part}"
#
#     @staticmethod
#     def registration_address():
#         return str(faker.address())











