from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from accounts.models import User
from patients.models import Patient


class PatientAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="patienttest@example.com",
            name="Test User",
            password="TestPassword123"
        )

        self.client.force_authenticate(user=self.user)

        self.patient_data = {
            "name": "Rahul Sharma",
            "age": 25,
            "gender": "Male",
            "address": "Bengaluru"
        }

    def test_create_patient(self):
        response = self.client.post(
            "/api/patients/",
            self.patient_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_patients(self):
        Patient.objects.create(
            **self.patient_data,
            created_by=self.user
        )

        response = self.client.get("/api/patients/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_invalid_patient_age(self):
        data = self.patient_data.copy()
        data["age"] = 0

        response = self.client.post(
            "/api/patients/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_unauthenticated_access(self):
        self.client.force_authenticate(user=None)

        response = self.client.get("/api/patients/")

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )