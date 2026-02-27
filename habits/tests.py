from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from users.models import User
from habits.models import Habit

class HabitTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email='test@test.com', password='testpassword')
        self.client.force_authenticate(user=self.user)
        
        self.pleasant_habit = Habit.objects.create(
            user=self.user,
            place='test place',
            time='12:00:00',
            action='pleasant action',
            is_pleasant=True,
            time_to_complete=60
        )

    def test_habit_create(self):
        data = {
            "place": "test place 2",
            "time": "13:00:00",
            "action": "test action 2",
            "time_to_complete": 100,
            "periodicity": 1
        }
        response = self.client.post(reverse('habits:habits-list'), data=data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Habit.objects.count(), 2)

    def test_habit_validator_time(self):
        data = {
            "place": "test place",
            "time": "13:00:00",
            "action": "test action",
            "time_to_complete": 130, # Over 120s
            "periodicity": 1
        }
        response = self.client.post(reverse('habits:habits-list'), data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_habit_validator_reward_and_linked(self):
        data = {
            "place": "test place",
            "time": "13:00:00",
            "action": "test action",
            "time_to_complete": 60,
            "reward": "test reward",
            "associated_habit": self.pleasant_habit.id
        }
        response = self.client.post(reverse('habits:habits-list'), data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_habit_list_owner(self):
        response = self.client.get(reverse('habits:habits-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()['results']), 1)
