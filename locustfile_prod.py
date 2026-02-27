from locust import HttpUser, task, between

class ContractorUser(HttpUser):
    # интервал между задачами
    wait_time = between(0.1, 0.5)

    def on_start(self):
        """Авторизация перед началом каждой сессии"""
        payload = {
            "username": "auto@LKZ.com",
            "password": "auto@LKZ.com"
        }

        response = self.client.post("/v1/api/user/login", json=payload)
        assert response.status_code == 200, "Login failed"

        # Сохраняем токен
        token = response.json().get("token")
        assert token, "Token not found"

        # устанавливаем токен для всех запросов
        self.client.headers.update({
            "Authorization": token,
            "Accept": "application/json, text/plain, */*",
            "Content-Type": "application/json",
            "User-Agent": "LocustLoadTest/1.0"
        })

    @task
    def get_contractor_profile(self):
        self.client.get("/v1/api/contractor/profile")



# class MyUser(HttpUser):
#     wait_time = between(1, 3)
#
#     @task
#     def get_root(self):
#         self.client.get("/")
#
#     @task
#     def get_about(self):
#         self.client.get("/about")

