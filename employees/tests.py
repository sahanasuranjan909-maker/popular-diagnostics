from django.test import TestCase
from django.urls import reverse

from .models import Employee


class AuthenticationFlowTests(TestCase):
    def test_registering_an_employee_opens_the_dashboard(self):
        response = self.client.post(
            reverse("employee-auth"),
            {
                "action": "register",
                "full_name": "Asha Patel",
                "phone": "9876543210",
                "email": "asha@example.com",
                "pin_code": "400001",
                "username": "asha",
                "password": "Pass1!",
            },
        )

        self.assertRedirects(response, reverse("employee-dashboard"))
        employee = Employee.objects.get(user__username="asha")
        self.assertFalse(employee.email_verified)
        self.assertFalse(employee.phone_verified)

    def test_verified_employee_login_opens_the_dashboard(self):
        self.client.post(
            reverse("employee-auth"),
            {
                "action": "register",
                "full_name": "Asha Patel",
                "phone": "9876543210",
                "email": "asha@example.com",
                "pin_code": "400001",
                "username": "asha",
                "password": "Pass1!",
            },
        )
        self.client.get(reverse("employee-logout"))

        response = self.client.post(
            reverse("employee-auth"),
            {"action": "login", "username": "asha", "password": "Pass1!"},
        )

        self.assertRedirects(response, reverse("employee-dashboard"))

    def test_existing_employee_login_opens_the_dashboard(self):
        self.client.post(
            reverse("employee-auth"),
            {
                "action": "register",
                "full_name": "Asha Patel",
                "phone": "9876543210",
                "email": "asha@example.com",
                "pin_code": "400001",
                "username": "asha",
                "password": "Pass1!",
            },
        )
        employee = Employee.objects.get(user__username="asha")
        employee.email_verified = False
        employee.phone_verified = False
        employee.save(update_fields=["email_verified", "phone_verified"])
        self.client.get(reverse("employee-logout"))

        response = self.client.post(
            reverse("employee-auth"),
            {"action": "login", "username": "asha", "password": "Pass1!"},
        )

        self.assertRedirects(response, reverse("employee-dashboard"))

    def test_official_login_opens_the_dashboard(self):
        response = self.client.post(
            reverse("official-login"), {"secret_code": "1936@lol"}
        )

        self.assertRedirects(response, reverse("official-dashboard"))
