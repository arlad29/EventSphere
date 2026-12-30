from django.conf import settings
from django.db import models


class Event(models.Model):

    class Status(models.TextChoices):
        DRAFT = 'DRAFT', 'Draft'
        PUBLISHED = 'PUBLISHED', 'Published'
        CANCELLED = 'CANCELLED', 'Cancelled'
        COMPLETED = 'COMPLETED', 'Completed'

    title = models.CharField(max_length=200)

    description = models.TextField()

    venue = models.CharField(max_length=200)

    start_date = models.DateTimeField()

    end_date = models.DateTimeField()

    registration_deadline = models.DateTimeField()

    capacity = models.PositiveIntegerField()

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title