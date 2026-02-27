from django.db import models
from django.conf import settings

class Habit(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='user', related_name='habits')
    place = models.CharField(max_length=255, verbose_name='place')
    time = models.TimeField(verbose_name='time')
    action = models.CharField(max_length=255, verbose_name='action')
    is_pleasant = models.BooleanField(default=False, verbose_name='pleasant habit')
    associated_habit = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, verbose_name='associated habit', related_name='linked_habits')
    periodicity = models.PositiveIntegerField(default=1, verbose_name='periodicity (days)')
    reward = models.CharField(max_length=255, null=True, blank=True, verbose_name='reward')
    time_to_complete = models.PositiveIntegerField(verbose_name='time to complete (seconds)')
    is_public = models.BooleanField(default=False, verbose_name='public habit')

    class Meta:
        verbose_name = 'Habit'
        verbose_name_plural = 'Habits'

    def __str__(self):
        return f"{self.action} at {self.time} in {self.place}"
