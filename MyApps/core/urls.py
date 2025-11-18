from django.urls import path
from MyApps.core.views import home

urlpatterns = [
    path('inicio/', home, name='home'),
]