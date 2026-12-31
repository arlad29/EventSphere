from datetime import timedelta

from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from django.contrib.auth import get_user_model
from events.models import Event
from .models import Registration
from notifications.models import Notification

User = get_user_model()


class RegistrationServiceTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.student = User.objects.create_user(
            username='student_test',
            password='Test@12345',
            role='STUDENT'
        )

        self.other_student = User.objects.create_user(
            username='other_student',
            password='Test@12345',
            role='STUDENT'
        )

        self.organizer = User.objects.create_user(
            username='organizer_test',
            password='Test@12345',
            role='ORGANIZER'
        )

        now = timezone.now()

        self.event = Event.objects.create(
            title='Testing Workshop',
            description='Testing registration service',
            venue='VJTI Mumbai',
            start_date=now + timedelta(days=3),
            end_date=now + timedelta(days=3, hours=2),
            registration_deadline=now + timedelta(days=1),
            capacity=2,
            organizer=self.organizer,
            status=Event.Status.PUBLISHED
        )

        self.client.force_authenticate(user=self.student)
        self.registration_url = '/api/registrations/'

    def test_student_can_register_for_published_event(self):
        response = self.client.post(
            self.registration_url,
            {'event': self.event.id},
            format='json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Registration.objects.count(), 1)

    def test_student_cannot_register_twice(self):
        Registration.objects.create(
            student=self.student,
            event=self.event
        )

        response = self.client.post(
            self.registration_url,
            {'event': self.event.id},
            format='json'
        )

        self.assertEqual(response.status_code, 400)

    def test_student_cannot_register_for_draft_event(self):
        self.event.status = Event.Status.DRAFT
        self.event.save()

        response = self.client.post(
            self.registration_url,
            {'event': self.event.id},
            format='json'
        )

        self.assertEqual(response.status_code, 404)

    def test_student_cannot_register_after_deadline(self):
        self.event.registration_deadline = timezone.now() - timedelta(days=1)
        self.event.save()

        response = self.client.post(
            self.registration_url,
            {'event': self.event.id},
            format='json'
        )

        self.assertEqual(response.status_code, 400)

    def test_student_cannot_register_when_capacity_is_full(self):
        Registration.objects.create(
            student=self.other_student,
            event=self.event
        )

        Registration.objects.create(
            student=User.objects.create_user(
                username='third_student',
                password='Test@12345',
                role='STUDENT'
            ),
            event=self.event
        )

        response = self.client.post(
            self.registration_url,
            {'event': self.event.id},
            format='json'
        )

        self.assertEqual(response.status_code, 400)

    def test_student_can_view_only_own_registrations(self):
        Registration.objects.create(
            student=self.student,
            event=self.event
        )

        response = self.client.get(self.registration_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]['student'],
            self.student.id
        )
    def test_successful_registration_creates_notification(self):
        response = self.client.post(
            self.registration_url,
            {'event': self.event.id},
            format='json'
        )

        self.assertEqual(response.status_code, 201)

        notification = Notification.objects.filter(
            user=self.student,
            notification_type='REGISTRATION'
        ).first()

        self.assertIsNotNone(notification)
        self.assertEqual(
            notification.title,
            'Event Registration Successful'
        )
        self.assertEqual(notification.event, self.event)