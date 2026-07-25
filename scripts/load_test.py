import os
import random
import uuid
from locust import HttpUser, task, between

class SalesOSLoadTest(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        """
        Executed before any tasks start. Used to log in.
        """
        # For the load test, we could create a user or just use the login endpoint if seeded.
        # Since we might not have a seeded user across all environments, we'll try to register
        # a unique user for this specific locust runner.
        self.user_email = f"locust_{uuid.uuid4().hex[:8]}@example.com"
        self.password = "LoadTest123!"
        
        # Register user
        register_data = {
            "email": self.user_email,
            "password": self.password,
            "full_name": "Locust Tester",
            "company_name": "Load Test Inc"
        }
        with self.client.post("/api/v1/auth/register", json=register_data, catch_response=True) as res:
            if res.status_code not in (200, 201):
                # Might already exist or validation failed. Let's try to just log in instead.
                pass
        
        # Login to get token
        login_data = {
            "username": self.user_email,
            "password": self.password
        }
        res = self.client.post("/api/v1/auth/token", data=login_data)
        if res.status_code == 200:
            token = res.json().get("access_token")
            self.client.headers.update({"Authorization": f"Bearer {token}"})
        else:
            print(f"Failed to log in for load test: {res.text}")

    @task(3)
    def create_lead(self):
        """Simulate a rep adding a new lead"""
        lead_data = {
            "email": f"lead_{uuid.uuid4().hex[:6]}@prospect.com",
            "first_name": "Test",
            "last_name": "Prospect",
            "company": "Prospect Corp",
            "title": "Director of Operations"
        }
        self.client.post("/api/v1/leads", json=lead_data)

    @task(5)
    def view_dashboard(self):
        """Simulate an SDR looking at their dashboard metrics (polling)"""
        self.client.get("/api/v1/analytics/pipeline?days=30")
        self.client.get("/api/v1/analytics/conversion?days=30")
        self.client.get("/api/v1/analytics/reps?days=30")

    @task(2)
    def get_leads_list(self):
        """Simulate an SDR viewing their leads list"""
        self.client.get("/api/v1/leads?skip=0&limit=50")
