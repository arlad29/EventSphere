from rest_framework import viewsets
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Event
from .serializers import EventSerializer


class IsOrganizerOrAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        user = request.user

        return (
            user.is_authenticated
            and (
                user.is_superuser
                or user.role in ['ORGANIZER', 'ADMIN']
            )
        )

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        user = request.user

        return (
            user.is_superuser
            or user.role == 'ADMIN'
            or (
                user.role == 'ORGANIZER'
                and obj.organizer_id == user.id
            )
        )


class EventViewSet(viewsets.ModelViewSet):

    serializer_class = EventSerializer
    permission_classes = [IsOrganizerOrAdminOrReadOnly]

    def get_queryset(self):
        user = self.request.user

        if (
            user.is_authenticated
            and (
                user.is_superuser
                or user.role in ['ORGANIZER', 'ADMIN']
            )
        ):
            return Event.objects.all()

        return Event.objects.filter(status=Event.Status.PUBLISHED)

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)