from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()


class AuthenticationTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User',
            'password': 'TestPass@2027'
        }

    def test_user_registration(self):
        response = self.client.post(
            reverse('register'),
            self.user_data,
            format='json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertTrue(
            User.objects.filter(username='testuser').exists()
        )

    def test_successful_login(self):
        User.objects.create_user(
            username='testuser',
            password='TestPass@2027'
        )

        response = self.client.post(
            reverse('login'),
            {
                'username': 'testuser',
                'password': 'TestPass@2027'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 200)

    def test_invalid_login(self):
        response = self.client.post(
            reverse('login'),
            {
                'username': 'wronguser',
                'password': 'wrongpassword'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 401)

    def test_profile_requires_authentication(self):
        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 403)

    def test_authenticated_user_can_view_profile(self):
        user = User.objects.create_user(
            username='testuser',
            password='TestPass@2027'
        )

        self.client.force_authenticate(user=user)

        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['username'], 'testuser')
    def test_user_cannot_register_as_admin(self):
        registration_data = self.user_data.copy()
        registration_data['username'] = 'normaluser'
        registration_data['role'] = 'ADMIN'

        response = self.client.post(
            reverse('register'),
            registration_data,
            format='json'
        )

        self.assertEqual(response.status_code, 201)

        user = User.objects.get(username='normaluser')

        self.assertEqual(user.role, 'STUDENT')