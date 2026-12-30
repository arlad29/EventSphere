import uuid

from django.conf import settings
from django.db import models
from registrations.models import Registration


class Certificate(models.Model):

    registration = models.OneToOneField(
        Registration,
        on_delete=models.CASCADE,
        related_name="certificate"
    )

    certificate_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    issued_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="certificates_issued"
    )

    issued_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f"Certificate for {self.registration.student.username} "
            f"- {self.registration.event.title}"
        )