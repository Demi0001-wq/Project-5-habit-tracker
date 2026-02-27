from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from users.models import User

class UserTestCase(APITestCase):
    def test_user_registration(self):
        data = {
            "email": "register@test.com",
            "password": "strongpassword123",
            "telegram_id": "12345678"
        }
        response = self.client.post(reverse('users:register'), data=data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.get().email, "register@test.com")

    def test_token_obtain(self):
        User.objects.create_user(email='login@test.com', password='testpassword')
        data = {
            "email": "login@test.com",
            "password": "testpassword"
        }
        response = self.client.post(reverse('users:token_obtain_pair'), data=data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.json())
