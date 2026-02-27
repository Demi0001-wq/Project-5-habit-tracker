from django.urls import path
from rest_framework.routers import DefaultRouter
from habits.views import HabitViewSet, PublicHabitListAPIView
from habits.apps import HabitsConfig

app_name = HabitsConfig.name

router = DefaultRouter()
router.register(r'habits', HabitViewSet, basename='habits')

urlpatterns = [
    path('public/', PublicHabitListAPIView.as_view(), name='public-habits'),
] + router.urls
