from datetime import timedelta

from django.test import TestCase
from django.utils import timezone
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status

from events.models import Event
from registrations.models import Registration
from attendance.models import Attendance

User = get_user_model()


class AttendanceServiceTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        # Create administrator
        self.admin = User.objects.create_user(
            username="admin_test",
            password="Test@12345",
            role="ADMIN"
        )

        # Create student
        self.student = User.objects.create_user(
            username="student_test",
            password="Test@12345",
            role="STUDENT"
        )

        # Create published event
        now = timezone.now()

        self.event = Event.objects.create(
            title="Test Workshop",
            description="Testing attendance service",
            venue="VJTI Mumbai",
            start_date=now + timedelta(days=2),
            end_date=now + timedelta(days=2, hours=2),
            registration_deadline=now + timedelta(days=1),
            capacity=50,
            organizer=self.admin,
            status="PUBLISHED"
        )

        # Create student registration
        self.registration = Registration.objects.create(
            student=self.student,
            event=self.event
        )

        self.url = "/api/attendance/"

    def test_student_cannot_access_attendance(self):
        self.client.force_authenticate(user=self.student)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_mark_attendance(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.post(
            self.url,
            {
                "registration": self.registration.id,
                "attendance_status": "PRESENT",
                "remarks": "Test attendance"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Attendance.objects.count(), 1)

    def test_duplicate_attendance_is_rejected(self):
        self.client.force_authenticate(user=self.admin)

        Attendance.objects.create(
            registration=self.registration,
            marked_by=self.admin,
            attendance_status="PRESENT"
        )

        response = self.client.post(
            self.url,
            {
                "registration": self.registration.id,
                "attendance_status": "PRESENT",
                "remarks": ""
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)