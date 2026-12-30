from rest_framework import serializers
from .models import Registration


class RegistrationSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source='student.username',
        read_only=True
    )

    event_title = serializers.CharField(
        source='event.title',
        read_only=True
    )

    class Meta:
        model = Registration

        fields = [
            'id',
            'student',
            'student_name',
            'event',
            'event_title',
            'registration_date',
            'status',
        ]

        read_only_fields = [
            'id',
            'student',
            'registration_date',
        ]