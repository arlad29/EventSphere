from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.ModelSerializer):

    organizer_name = serializers.CharField(
        source='organizer.username',
        read_only=True
    )

    class Meta:
        model = Event

        fields = [
            'id',
            'title',
            'description',
            'venue',
            'start_date',
            'end_date',
            'registration_deadline',
            'capacity',
            'organizer',
            'organizer_name',
            'status',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'organizer',
            'created_at',
            'updated_at',
        ]