from rest_framework.routers import DefaultRouter

from habits.views import HabitViewSet

router = DefaultRouter()
# Регистрируем ViewSet без префикса: общий префикс /api/habits/
# уже задан в config/urls.py, иначе путь задваивается (/api/habits/habits/)
router.register('', HabitViewSet, basename='habits')

urlpatterns = router.urls
