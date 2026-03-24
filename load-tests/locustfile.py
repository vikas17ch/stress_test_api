from locust import HttpUser, task, between

class SREAttacker(HttpUser):
    # Short wait times to accelerate the memory consumption and observe the crash
    wait_time = between(0.1, 1.0)

    @task
    def attack_leak(self):
        self.client.get("/leak")