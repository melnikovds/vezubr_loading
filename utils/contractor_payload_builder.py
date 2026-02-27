from utils.contractor_data_generator import *

class DriverPayloadBuilder:
    @staticmethod
    def driver_create():
        return {
                "dlRusResident": True,
                "name": DriverData.driver_name(),
                "surname": DriverData.driver_surname(),
                "patronymic": DriverData.driver_patronymic(),
                "dateOfBirth": DriverData.date_of_birth(),
                "passportRusResident": True,
                "passportId": DriverData.passport_number(),
                "passportIssuedBy": DriverData.passport_issuer(),
                "passportIssuedAtDate": DriverData.passport_issue_date(),
                "inn": "",
                "driverLicenseId": DriverData.driver_license(),
                "driverLicenseExpiresAtDate": DriverData.license_expires(),
                "registrationAddress": DriverData.registration_address(),
                "factAddress": "",
                "hasSanitaryBook": False,
                "canWorkAsLoader": False,
                "neverDelegate": False,
                "passportUnitCode": DriverData.department_code(),
                "applicationPhone": f"+7 {DriverData.driver_phone()}",
                "contactPhone": "",
                "driverLicenseDateOfBirth": DriverData.date_of_birth(),
                "driverLicenseName": DriverData.driver_name(),
                "driverLicenseSurname": DriverData.driver_surname(),
                "driverLicensePatronymic": DriverData.driver_patronymic(),
                "producer": None,
                "passportRegistrationFile": None,
                "passportPhotoFile": None,
                "driverLicenseFrontSideFile": None,
                "driverLicenseReverseSideFile": None,
                "photoFile": None
            }