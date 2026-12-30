from rest_framework import serializers
from .models import Certificate


class CertificateSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source='registration.student.username',
        read_only=True
    )

    event_title = serializers.CharField(
        source='registration.event.title',
        read_only=True
    )

    class Meta:
        model = Certificate
        fields = [
            'id',
            'certificate_id',
            'registration',
            'student_name',
            'event_title',
            'issued_by',
            'issued_at',
        ]

        read_only_fields = [
            'id',
            'certificate_id',
            'student_name',
            'event_title',
            'issued_by',
            'issued_at',
        ]