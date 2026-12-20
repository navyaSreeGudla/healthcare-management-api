from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Doctor
        fields = [
            'id',
            'name',
            'specialization',
            'email',
            'phone',
            'created_at'
        ]

        read_only_fields = ['id', 'created_at']

    def validate_phone(self, value):
        value = value.strip()

        if not value.replace('+', '').isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits and an optional +."
            )

        if len(value.replace('+', '')) < 7 or len(value.replace('+', '')) > 15:
            raise serializers.ValidationError(
                "Phone number must contain between 7 and 15 digits."
            )

        return value