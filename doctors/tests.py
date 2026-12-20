from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from rest_framework import status

from accounts.models import User
from doctors.models import Doctor


class DoctorAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="doctortest@example.com",
            name="Test User",
            password="TestPassword123"
        )

        self.client.force_authenticate(user=self.user)

        self.doctor_data = {
            "name": "Dr. Priya Sharma",
            "specialization": "Cardiologist",
            "email": "priya_test@example.com",
            "phone": "9876543210"
        }

    def test_create_doctor(self):
        response = self.client.post(
            "/api/doctors/",
            self.doctor_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_doctors(self):
        Doctor.objects.create(**self.doctor_data)

        response = self.client.get("/api/doctors/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_invalid_phone_number(self):
        data = self.doctor_data.copy()
        data["phone"] = "abc123"

        response = self.client.post(
            "/api/doctors/",
            data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_unauthenticated_access(self):
        self.client.force_authenticate(user=None)

        response = self.client.get("/api/doctors/")

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )