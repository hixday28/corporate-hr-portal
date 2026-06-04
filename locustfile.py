import os

from locust import HttpUser, between, task


class HRPortalUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        response = self.client.get("/login/")
        token = response.text.split('name="csrfmiddlewaretoken" value="')[1].split('"')[0]
        self.client.post(
            "/login/",
            {
                "username": os.getenv("LOCUST_USERNAME", "student"),
                "password": os.getenv("LOCUST_PASSWORD", ""),
                "csrfmiddlewaretoken": token,
            },
            headers={"Referer": self.host + "/login/"},
        )

    @task(2)
    def news_page(self):
        self.client.get("/news/")

    @task(1)
    def news_feed(self):
        self.client.get("/news/api/feed/?page=1")

    @task(1)
    def login_page(self):
        self.client.get("/login/")
