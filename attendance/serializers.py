from rest_framework import serializers
from .models import Attendance


class AttendanceSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source='registration.student.username',
        read_only=True
    )

    event_title = serializers.CharField(
        source='registration.event.title',
        read_only=True
    )

    class Meta:
        model = Attendance

        fields = [
            'id',
            'registration',
            'student_name',
            'event_title',
            'attendance_status',
            'marked_by',
            'marked_at',
            'remarks',
        ]

        read_only_fields = [
            'id',
            'student_name',
            'event_title',
            'marked_by',
            'marked_at',
        ]