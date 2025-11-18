from django.urls import path
from MyApps.billing.views import home

urlpatterns = [
    path('inicio/', home, name='home'),
]