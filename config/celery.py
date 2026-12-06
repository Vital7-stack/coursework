import os

from celery import Celery

# указываем Django, какие настройки использовать
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

app = Celery('coursework')

# все настройки Celery ищем в settings.py с префиксом CELERY_
app.config_from_object('django.conf:settings', namespace='CELERY')

# автоматически находим задачи во всех приложениях (например, habits/tasks.py)
app.autodiscover_tasks()


@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
