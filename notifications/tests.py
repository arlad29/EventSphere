
from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from django.urls import reverse

from .models import Notification


User = get_user_model()


class NotificationAPITests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.user1 = User.objects.create_user(
            username='student1',
            password='TestPass123!',
            role='STUDENT'
        )

        self.user2 = User.objects.create_user(
            username='student2',
            password='TestPass123!',
            role='STUDENT'
        )

        self.notification = Notification.objects.create(
            user=self.user1,
            title='Registration Successful',
            message='You have registered successfully.',
            notification_type='REGISTRATION'
        )

    def test_authenticated_user_can_list_own_notifications(self):
        self.client.force_authenticate(user=self.user1)

        response = self.client.get(
            reverse('notification-list')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_user_cannot_access_another_users_notification(self):
        self.client.force_authenticate(user=self.user2)

        response = self.client.get(
            reverse(
                'notification-detail',
                kwargs={'pk': self.notification.pk}
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_user_can_mark_notification_as_read(self):
        self.client.force_authenticate(user=self.user1)

        response = self.client.post(
            reverse(
                'notification-mark-read',
                kwargs={'pk': self.notification.pk}
            )
        )

        self.assertEqual(response.status_code, 200)

        self.notification.refresh_from_db()
        self.assertTrue(self.notification.is_read)

    def test_user_can_delete_own_notification(self):
        self.client.force_authenticate(user=self.user1)

        response = self.client.delete(
            reverse(
                'notification-detail',
                kwargs={'pk': self.notification.pk}
            )
        )

        self.assertEqual(response.status_code, 204)

        self.assertFalse(
            Notification.objects.filter(
                pk=self.notification.pk
            ).exists()
        )

    def test_unauthenticated_user_cannot_list_notifications(self):
        response = self.client.get(
            reverse('notification-list')
        )

        self.assertIn(response.status_code, [401, 403])
