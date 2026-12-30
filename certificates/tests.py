import uuid
from datetime import timedelta

from django.test import TestCase
from django.utils import timezone
from django.urls import reverse
from rest_framework.test import APIClient

from django.contrib.auth import get_user_model
from events.models import Event
from registrations.models import Registration
from attendance.models import Attendance
from certificates.models import Certificate

User = get_user_model()


class CertificateServiceTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.student = User.objects.create_user(
            username='certificate_student',
            password='Test@12345',
            role='STUDENT'
        )

        self.organizer = User.objects.create_user(
            username='certificate_organizer',
            password='Test@12345',
            role='ORGANIZER'
        )

        now = timezone.now()

        self.event = Event.objects.create(
            title='AI Workshop',
            description='Artificial Intelligence Workshop',
            venue='VJTI Mumbai',
            start_date=now + timedelta(days=2),
            end_date=now + timedelta(days=2, hours=2),
            registration_deadline=now + timedelta(days=1),
            capacity=50,
            organizer=self.organizer,
            status=Event.Status.PUBLISHED
        )

        self.registration = Registration.objects.create(
            student=self.student,
            event=self.event
        )

        self.certificate_url = '/api/certificates/'

        self.client.force_authenticate(user=self.organizer)

    def test_organizer_can_issue_certificate_to_present_student(self):

        Attendance.objects.create(
            registration=self.registration,
            marked_by=self.organizer,
            attendance_status='PRESENT'
        )

        response = self.client.post(
            self.certificate_url,
            {'registration': self.registration.id},
            format='json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Certificate.objects.count(), 1)

    def test_certificate_rejected_without_attendance(self):

        response = self.client.post(
            self.certificate_url,
            {'registration': self.registration.id},
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(Certificate.objects.count(), 0)

    def test_certificate_rejected_for_absent_student(self):

        Attendance.objects.create(
            registration=self.registration,
            marked_by=self.organizer,
            attendance_status='ABSENT'
        )

        response = self.client.post(
            self.certificate_url,
            {'registration': self.registration.id},
            format='json'
        )

        self.assertEqual(response.status_code, 400)

    def test_duplicate_certificate_is_rejected(self):

        Attendance.objects.create(
            registration=self.registration,
            marked_by=self.organizer,
            attendance_status='PRESENT'
        )

        Certificate.objects.create(
            registration=self.registration,
            issued_by=self.organizer
        )

        response = self.client.post(
            self.certificate_url,
            {'registration': self.registration.id},
            format='json'
        )

        self.assertEqual(response.status_code, 400)

    def test_public_verification_of_valid_certificate(self):

        certificate = Certificate.objects.create(
            registration=self.registration,
            issued_by=self.organizer
        )

        self.client.force_authenticate(user=None)

        url = reverse(
            'verify-certificate',
            kwargs={'certificate_id': certificate.certificate_id}
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data['valid'])

    def test_public_verification_of_invalid_certificate(self):

        self.client.force_authenticate(user=None)

        invalid_id = uuid.uuid4()

        url = reverse(
            'verify-certificate',
            kwargs={'certificate_id': invalid_id}
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)
        self.assertFalse(response.data['valid'])

    def test_organizer_cannot_issue_certificate_for_another_organizer_event(self):

        another_organizer = User.objects.create_user(
            username='another_organizer',
            password='Test@12345',
            role='ORGANIZER'
        )

        another_event = Event.objects.create(
            title='Other Workshop',
            description='Another event',
            venue='VJTI Mumbai',
            start_date=timezone.now() + timedelta(days=2),
            end_date=timezone.now() + timedelta(days=2, hours=2),
            registration_deadline=timezone.now() + timedelta(days=1),
            capacity=20,
            organizer=another_organizer,
            status=Event.Status.PUBLISHED
        )

        another_registration = Registration.objects.create(
            student=self.student,
            event=another_event
        )

        Attendance.objects.create(
            registration=another_registration,
            marked_by=another_organizer,
            attendance_status='PRESENT'
        )

        response = self.client.post(
            self.certificate_url,
            {'registration': another_registration.id},
            format='json'
        )

        self.assertEqual(response.status_code, 403)