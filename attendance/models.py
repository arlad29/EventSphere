from django.conf import settings
from django.db import models
from registrations.models import Registration


class Attendance(models.Model):

    class AttendanceStatus(models.TextChoices):
        PRESENT = 'PRESENT', 'Present'
        ABSENT = 'ABSENT', 'Absent'

    registration = models.OneToOneField(
        Registration,
        on_delete=models.CASCADE,
        related_name='attendance'
    )

    marked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='attendance_records_marked'
    )

    attendance_status = models.CharField(
        max_length=10,
        choices=AttendanceStatus.choices,
        default=AttendanceStatus.PRESENT
    )

    marked_at = models.DateTimeField(auto_now=True)

    remarks = models.TextField(blank=True)

    def __str__(self):
        return (
            f"{self.registration.student.username} - "
            f"{self.registration.event.title} - "
            f"{self.attendance_status}"
        )