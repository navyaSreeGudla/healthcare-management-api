from rest_framework import serializers
from .models import PatientDoctorMapping


class PatientDoctorMappingSerializer(serializers.ModelSerializer):

    patient_name = serializers.CharField(
        source='patient.name',
        read_only=True
    )

    doctor_name = serializers.CharField(
        source='doctor.name',
        read_only=True
    )

    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id',
            'patient',
            'patient_name',
            'doctor',
            'doctor_name',
            'assigned_at'
        ]

        read_only_fields = [
            'id',
            'assigned_at',
            'patient_name',
            'doctor_name'
        ]

    def validate_patient(self, value):
        request = self.context.get('request')

        if request and value.created_by != request.user:
            raise serializers.ValidationError(
                "You can only assign doctors to your own patients."
            )

        return value