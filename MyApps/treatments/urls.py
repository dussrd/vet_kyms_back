from django.urls import path
from MyApps.treatments.views import home

urlpatterns = [
    path('inicio/', home, name='home'),
]