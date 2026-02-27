from locust import HttpUser, between, task
from auth import AuthHelper
from utils.client_payload_builder import *
from utils.expeditor_payload_builder import *
from utils.contractor_payload_builder import *
import json


class ClientUser(HttpUser):
    # задаём базовый URL
    host = "https://api.vezubr.com"

    # интервал между задачами
    wait_time = between (1, 2)

    # авторизация перед началом сессии
    def on_start(self):
        token = AuthHelper.login_as("client")
        self.client.headers.update({
            "Authorization": token,
            "Accept": "application/json",
            "Content-Type": "application/json"
        })

    # первая задача
    @task
    def create_cargo_place(self):
        payload = CargoPlacePayloadBuilder.cargo_place_create()
        # print("Payload:", json.dumps(payload, indent=4, ensure_ascii=False))  # отладочный вывод
        self.client.post("/v1/api-ext/cargo-place/create-or-update-list", json=payload)


class ExpeditorUser(HttpUser):
    # задаём базовый URL
    host = "https://api.vezubr.com"

    # интервал между задачами
    wait_time = between(2, 3)

    # авторизация перед началом сессии
    def on_start(self):
        token = AuthHelper.login_as("expeditor")
        self.client.headers.update({
            "Authorization": token,
            "Accept": "application/json",
            "Content-Type": "application/json"
        })

    # первая задача
    @task
    def create_point(self):
        payload = PointPayloadBuilder.point_create()
        self.client.post("/v1/api-ext/contractor-point/update", json=payload)


class ContractorUser(HttpUser):
    # задаём базовый URL
    host = "https://api.vezubr.com"

    # интервал между задачами
    wait_time = between(1, 2)

    # авторизация перед началом сессии
    def on_start(self):
        token = AuthHelper.login_as("contractor")
        self.client.headers.update({
            "Authorization": token,
            "Accept": "application/json",
            "Content-Type": "application/json"
        })

    # первая задача
    @task
    def create_driver(self):
        payload = DriverPayloadBuilder.driver_create()
        self.client.post("/v1/api-ext/driver/create", json=payload)


