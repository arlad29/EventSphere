from django.test import TestCase
from rest_framework.test import APIClient
from django.urls import reverse
from django.contrib.auth import get_user_model


User = get_user_model()


class EventAuthorizationTest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.student = User.objects.create_user(
            username='teststudent',
            password='TestStudent@2027',
            role='STUDENT'
        )

        self.client.force_authenticate(user=self.student)

    def test_student_cannot_create_event(self):

        response = self.client.post(
            reverse('event-list'),
            {
                'title': 'Unauthorized Event',
                'description': 'Student should not create this',
                'venue': 'VJTI Mumbai',
                'start_date': '2027-02-15T10:00:00Z',
                'end_date': '2027-02-15T16:00:00Z',
                'registration_deadline': '2027-02-14T10:00:00Z',
                'capacity': 50,
                'status': 'PUBLISHED'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 403)