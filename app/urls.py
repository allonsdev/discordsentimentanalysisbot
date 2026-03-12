
from django.contrib import admin
from django.urls import include, path
from app import views
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('start_discord', views.start, name='start'),
    path('chart', views.dashboard, name='chart'),
    path('start_telegram', views.telegram_webhook, name='tele'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
