from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from rest_framework import status

from accounts.models import User
from patients.models import Patient
from doctors.models import Doctor
from mappings.models import PatientDoctorMapping


class MappingAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="owner@example.com",
            name="Owner",
            password="TestPassword123"
        )

        self.other_user = User.objects.create_user(
            email="other@example.com",
            name="Other User",
            password="TestPassword123"
        )

        self.patient = Patient.objects.create(
            name="Rahul Sharma",
            age=25,
            gender="Male",
            address="Bengaluru",
            created_by=self.user
        )

        self.other_patient = Patient.objects.create(
            name="Priya Sharma",
            age=30,
            gender="Female",
            address="Hyderabad",
            created_by=self.other_user
        )

        self.doctor = Doctor.objects.create(
            name="Dr. Ananya",
            specialization="Cardiology",
            email="ananya_test@example.com",
            phone="9876543210"
        )

        self.client.force_authenticate(user=self.user)

    def test_create_mapping(self):
        response = self.client.post(
            "/api/mappings/",
            {
                "patient": self.patient.id,
                "doctor": self.doctor.id
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_list_mappings(self):
        PatientDoctorMapping.objects.create(
            patient=self.patient,
            doctor=self.doctor
        )

        response = self.client.get("/api/mappings/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_patient_doctors(self):
        PatientDoctorMapping.objects.create(
            patient=self.patient,
            doctor=self.doctor
        )

        response = self.client.get(
            f"/api/mappings/patient/{self.patient.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_delete_mapping(self):
        mapping = PatientDoctorMapping.objects.create(
            patient=self.patient,
            doctor=self.doctor
        )

        response = self.client.delete(
            f"/api/mappings/{mapping.id}/"
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_cannot_map_another_users_patient(self):
        self.client.force_authenticate(user=self.other_user)

        response = self.client.post(
            "/api/mappings/",
            {
                "patient": self.patient.id,
                "doctor": self.doctor.id
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duplicate_mapping_not_allowed(self):
        PatientDoctorMapping.objects.create(
            patient=self.patient,
            doctor=self.doctor
        )

        response = self.client.post(
            "/api/mappings/",
            {
                "patient": self.patient.id,
                "doctor": self.doctor.id
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)