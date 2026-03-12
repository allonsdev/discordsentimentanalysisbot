# tasks.py
from celery import shared_task
from .views import start, telegram_webhook

@shared_task
def start_task(request):
    start(request)

@shared_task
def telegram_webhook_task(request):
    telegram_webhook(request)