from rest_framework import viewsets
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Attendance
from .serializers import AttendanceSerializer


class CanManageAttendance(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        return (
            user.is_authenticated
            and (
                user.is_superuser
                or user.role in ['ORGANIZER', 'ADMIN']
            )
        )

    def has_object_permission(self, request, view, obj):
        user = request.user

        return (
            user.is_superuser
            or user.role == 'ADMIN'
            or (
                user.role == 'ORGANIZER'
                and obj.registration.event.organizer_id == user.id
            )
        )


class AttendanceViewSet(viewsets.ModelViewSet):

    serializer_class = AttendanceSerializer
    permission_classes = [CanManageAttendance]

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser or user.role == 'ADMIN':
            return Attendance.objects.all()

        return Attendance.objects.filter(
            registration__event__organizer=user
        )

    def perform_create(self, serializer):
        serializer.save(marked_by=self.request.user)